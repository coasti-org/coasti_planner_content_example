from __future__ import annotations

from pathlib import Path

from coasti_planner.extension.sdk import DType, Outlet

amt_options = Outlet(
    id="amt_options",
    name="Amts",
    description="Distinct amt values in the dummy table.",
    value_type=DType.STRING,
    sql=Path("./amt_options.sql"),
)
