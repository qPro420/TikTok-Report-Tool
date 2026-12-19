# security_agent.py
import json
from google import genai
from google.genai import types

class SecurityTaxonomyAuditor:
    def __init__(self):
        self.client = genai.Client()

    def audit_security_and_pii(
        self,
        table_name: str,
        columns: list[dict],
        existing_tags: list[dict]
    ) -> dict:
        """Uses Gemini 3 Pro to detect unclassified PII, missing policy tags, and masking gaps."""
        schema_context = json.dumps(columns, indent=2)
        tags_context = json.dumps(existing_tags, indent=2)

        prompt = f"""
        You are a Cloud Data Governance and Compliance Expert inspecting Google Cloud Dataplex metadata.

        Table: {table_name}
        Columns:
        {schema_context}

        Existing Applied Tags:
        {tags_context}

        Tasks:
        1. Identify any columns containing PII, Financial Data, Secrets, or Credentials that LACK policy/taxonomy tags.
        2. Identify whether column-level masking policies appear missing for sensitive fields.
        3. Output strict JSON with the following structure:
        {{
            "unclassified_pii_columns": ["col1", "col2"],
            "missing_policy_tags": ["High_Security_PII", "Mask_Email"],
            "risk_level": "HIGH | MEDIUM | LOW",
            "justification": "Clear reasoning behind the risk classification"
        }}
        """

        response = self.client.models.generate_content(
            model="gemini-1.5-pro",
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json"
            ),
        )
        return json.loads(response.text)