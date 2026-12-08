from __future__ import annotations

from coasti_planner.extension.sdk import Column, DType, Ingestion, Table
from pydantic import BaseModel, Field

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
            description="Identifier from the imported CSV",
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

    id: str
    soll: float
    ist: float | None = None
    konto_nr: float | None = Field(default=None, alias="KontoNr")


read_csv = Ingestion(
    id="read_csv",
    name="Import CSV",
    description="Import rows from a CSV file into ingest_table.",
    input_schema=CsvRow,
    sink="ingest_table",
)
