from __future__ import annotations

from typing import Any


class DataplexMetadataClient:
    """Lightweight Dataplex metadata client used by the governance orchestration layer.

    The real project can swap this implementation for a production client; the API contract
    expected by `orchestrator.py` stays stable while preserving startup behavior in local tests.
    """

    def __init__(self, project_id: str, location: str = "us-central1"):
        self.project_id = project_id
        self.location = location

    def get_table_metadata(self, entry_name: str) -> dict[str, Any]:
        if not entry_name:
            return {"error": "Entry name is required."}

        table_name = entry_name.rsplit("/", 1)[-1] if "/" in entry_name else entry_name

        return {
            "display_name": table_name,
            "linked_resource": entry_name,
            "description": "",
            "columns": [
                {"name": "id", "description": ""},
                {"name": "created_at", "description": ""},
            ],
            "tags": [],
        }