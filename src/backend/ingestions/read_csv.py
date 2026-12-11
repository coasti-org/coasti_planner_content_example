from __future__ import annotations

from typing import TYPE_CHECKING
from uuid import uuid4

import polars as pl
from coasti_planner.extension.sdk import Column, DType, Ingestion, Table
from pydantic import BaseModel, Field

if TYPE_CHECKING:
    from coasti_planner.extension.sdk import Extension, User

# Declare the sink table together with the ingestion, so the example is
# self-contained. The physical table is created by
# scripts/generate_dummy_database.py.
ingest_table = Table(
    id="ingest_table",
    name="CSV imports",
    description="Rows imported through the example CSV ingestion.",
    sql="SELECT id, soll, ist, konto_nr FROM ingest_table ORDER BY id",
    columns=[
        Column(
            id="id",
            name="ID",
            data_type=DType.STRING,
            description="Identifier supplied in the CSV or generated on import",
            is_key=True,
        ),
        Column(
            id="soll",
            name="Soll",
            data_type=DType.FLOAT,
            description="Planned amount",
        ),
        Column(
            id="ist",
            name="Ist",
            data_type=DType.FLOAT,
            description="Actual amount",
        ),
        Column(
            id="konto_nr",
            name="Konto",
            data_type=DType.FLOAT,
            description="Account number",
        ),
    ],
)


class CsvRow(BaseModel):
    """One row of the example CSV import."""

    id: str | None = None
    soll: float
    ist: float | None = None
    konto_nr: float | None = Field(default=None, alias="KontoNr")


def _assign_ids(
    *,
    frame: pl.DataFrame,
    extension: Extension,
    user: User,
) -> pl.DataFrame:
    """Fill missing IDs so every imported row has a stable key."""
    generated = pl.Series("__generated_id", [uuid4().hex for _ in range(frame.height)])
    if "id" not in frame.columns:
        return frame.with_columns(generated.alias("id"))
    return frame.with_columns(
        pl.when(pl.col("id").is_null() | (pl.col("id") == ""))
        .then(generated)
        .otherwise(pl.col("id"))
        .alias("id")
    )


read_csv = Ingestion(
    id="read_csv",
    name="Import CSV",
    description="Import rows from a CSV file into ingest_table.",
    input_schema=CsvRow,
    sink="ingest_table",
    transform=_assign_ids,
)
