# lineage_agent.py
from google.cloud import datacatalog_lineage_v1

class LineageAuditor:
    def __init__(self, project_id: str, location: str = "us-central1"):
        self.client = datacatalog_lineage_v1.LineageClient()
        self.location = location
        self.project_id = project_id

    def audit_lineage(self, linked_resource: str) -> dict:
        """Verifies if the table has registered upstream and downstream lineage links."""
        parent = f"projects/{self.project_id}/locations/{self.location}"
        request = datacatalog_lineage_v1.SearchLinksRequest(
            parent=parent,
            target=datacatalog_lineage_v1.EntityReference(
                fully_qualified_name=linked_resource
            ),
        )

        links = list(self.client.search_links(request=request))

        has_upstream = any(
            link.target.fully_qualified_name == linked_resource for link in links
        )
        has_downstream = any(
            link.source.fully_qualified_name == linked_resource for link in links
        )

        gaps = []
        if not links:
            gaps.append("CRITICAL_LINEAGE_GAP: No upstream or downstream lineage registered.")
        else:
            if not has_upstream:
                gaps.append(
                    "ORPHAN_SOURCE_GAP: Table has downstream consumers but no documented source pipeline."
                )
            if not has_downstream:
                gaps.append(
                    "TERMINAL_SINK_GAP: Table has upstream inputs but no registered downstream consumers."
                )

        return {
            "link_count": len(links),
            "lineage_gaps": gaps,
            "status": "PASS" if not gaps else "FAIL",
        }