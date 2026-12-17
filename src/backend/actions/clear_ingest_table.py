from __future__ import annotations

from coasti_planner.extension.sdk import SqlAction

clear_ingest_table = SqlAction(
    id="clear_ingest_table",
    name="Clear ingest table",
    description="Delete every row imported through the CSV ingestion.",
    sql="DELETE FROM ingest_table",
)
