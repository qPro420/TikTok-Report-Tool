# orchestrator.py
import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from catalog_client import DataplexMetadataClient
from lineage_agent import LineageAuditor
from security_agent import SecurityTaxonomyAuditor
from drift_agent import DriftAndQualityAuditor

app = FastAPI(title="Dataplex Autonomous Metadata Governance Engine")

PROJECT_ID = os.environ.get("GCP_PROJECT_ID", "your-gcp-project")
metadata_client = DataplexMetadataClient(project_id=PROJECT_ID)
lineage_auditor = LineageAuditor(project_id=PROJECT_ID)
security_auditor = SecurityTaxonomyAuditor()
drift_auditor = DriftAndQualityAuditor()

class AuditRequest(BaseModel):
    entry_name: str  # Format: projects/{p}/locations/{l}/entryGroups/{g}/entries/{e}

@app.post("/audit-entry")
async def run_metadata_audit(request: AuditRequest):
    meta = metadata_client.get_table_metadata(request.entry_name)
    if "error" in meta:
        raise HTTPException(status_code=404, detail=meta["error"])

    linked_resource = meta.get("linked_resource", "")

    # Execute audits across sub-agents
    lineage_results = lineage_auditor.audit_lineage(linked_resource)
    security_results = security_auditor.audit_security_and_pii(
        table_name=meta.get("display_name", ""),
        columns=meta.get("columns", []),
        existing_tags=meta.get("tags", []),
    )
    drift_results = drift_auditor.audit_documentation_and_drift(meta)

    # Calculate explainable score penalties
    penalties = 0
    if lineage_results.get("lineage_gaps"):
        penalties += 30

    unclassified_pii = security_results.get("unclassified_pii_columns") or []
    if unclassified_pii:
        penalties += 40

    if drift_results.get("missing_table_description"):
        penalties += 15
    if drift_results.get("missing_column_descriptions_count", 0) > 0:
        penalties += 15

    health_score = max(0, 100 - penalties)

    return {
        "entry": meta["display_name"],
        "catalog_health_score": health_score,
        "gaps_detected": {
            "lineage": lineage_results["lineage_gaps"],
            "security_and_taxonomy": security_results,
            "documentation_and_glossary": drift_results,
        },
        "remediation_action": {
            "apply_dataplex_aspect_tag": {
                "template": f"projects/{PROJECT_ID}/locations/us-central1/tagTemplates/governance_aspect",
                "fields": {
                    "audit_status": "FLAGGED_FOR_REMEDIATION",
                    "pii_risk_level": security_results.get("risk_level", "LOW"),
                    "suggested_description": drift_results.get(
                        "suggested_table_description", ""
                    ),
                },
            }
        },
    }