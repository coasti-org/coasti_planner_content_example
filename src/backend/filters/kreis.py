from __future__ import annotations

from coasti_planner.extension.sdk import SQLFilter

kreis = SQLFilter(
    id="kreis",
    name="Kreis",
    description="Filter by Kreis",
    target_column="kreis",
    sql="SELECT DISTINCT kreis FROM dummy_table ORDER BY kreis",
)
