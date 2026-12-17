from __future__ import annotations

from coasti_planner.extension.sdk import SQLFilter

amt = SQLFilter(
    id="amt",
    name="Amt",
    description="Filter by Amt",
    target_column="amt",
    sql="SELECT DISTINCT amt FROM dummy_table ORDER BY amt",
)
