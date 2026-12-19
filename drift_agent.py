# drift_agent.py
import json
from google import genai
from google.genai import types

class DriftAndQualityAuditor:
    def __init__(self):
        self.client = genai.Client()

    def audit_documentation_and_drift(self, table_metadata: dict) -> dict:
        """Evaluates documentation completeness and generates glossary recommendations using Gemini 3.8 Flash."""
        columns = table_metadata.get("columns", [])
        empty_cols = [c["name"] for c in columns if not c.get("description")]
        table_desc = table_metadata.get("description", "")

        prompt = f"""
        Evaluate metadata completeness for database table: {table_metadata.get('display_name')}.
        Table Description: '{table_desc}'
        Columns with empty descriptions: {empty_cols}
        Total columns: {len(columns)}

        Produce recommended business descriptions for missing attributes and identify catalog gaps.
        Respond in strict JSON:
        {{
            "missing_table_description": {"true" if not table_desc else "false"},
            "missing_column_descriptions_count": {len(empty_cols)},
            "missing_column_list": {json.dumps(empty_cols)},
            "suggested_table_description": "Clear professional description if missing",
            "glossary_terms_needed": ["Term1", "Term2"]
        }}
        """

        response = self.client.models.generate_content(
            model="gemini-1.5-flash",
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json"
            ),
        )
        return json.loads(response.text)