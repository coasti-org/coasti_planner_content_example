from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING

from coasti_planner.extension.sdk import (
    Column,
    ColumnStyle,
    DType,
    Table,
    WriteBack,
)

if TYPE_CHECKING:
    from coasti_planner.extension.sdk import User


def can_view(
    *,
    user: User,
    column: str,
    row: dict[str, object],
) -> bool:
    """Return whether a user may see one cell of the table."""
    return True


def can_write(
    *,
    user: User,
    column: str,
    row: dict[str, object],
) -> bool:
    """Return whether a user may change one cell of the table.

    A row lists the roles allowed to edit it in ``can_edit_roles``. Only the
    amount and the active flag are editable, and only while the row is a draft.
    """
    allowed_roles = str(row.get("can_edit_roles", "")).split(",")
    return (
        any(role in allowed_roles for role in user.roles)
        and column in {"betrag", "is_active"}
        and row.get("status") == "draft"
    )


dummy_table = Table(
    id="dummy_table",
    name="My Awesome Filter",
    description="My Awesome Filter Description",
    sql=Path("./dummy_table.sql"),
    can_view=can_view,
    write_back=WriteBack(can_write=can_write),
    columns=[
        Column(
            id="row_id",
            name="Row ID",
            data_type=DType.INTEGER,
            description="Stabile ID des Datensatzes",
            is_key=True,
        ),
        Column(
            id="kreis",
            name="Kreis",
            data_type=DType.STRING,
            description="Kreis, dem die Buchung zugeordnet ist",
        ),
        Column(
            id="amt",
            name="Amt",
            data_type=DType.STRING,
            description="Zuständiges Amt",
        ),
        Column(
            id="haushaltstelle",
            name="Haushaltstelle",
            data_type=DType.STRING,
            description="Haushaltsstelle der Buchung",
        ),
        Column(
            id="konto",
            name="Konto",
            data_type=DType.STRING,
            description="Sachkonto der Buchung",
            style=ColumnStyle(width=120),
        ),
        Column(
            id="betrag",
            name="Betrag",
            data_type=DType.FLOAT,
            description="Betrag der Buchung in Euro",
            style=ColumnStyle(width=120),
        ),
        Column(
            id="datum",
            name="Datum",
            data_type=DType.DATE,
            description="Datum der Buchung im ISO-Format",
            style=ColumnStyle(width=120),
        ),
        Column(
            id="is_active",
            name="On?",
            data_type=DType.BOOLEAN,
            description="Gibt an, ob der Datensatz aktiv ist",
            style=ColumnStyle(width=60),
        ),
        Column(
            id="can_edit_roles",
            name="Bearbeitungsrollen",
            data_type=DType.STRING,
            description=(
                "Kommagetrennte Liste der Rollen, die den Datensatz bearbeiten dürfen"
            ),
        ),
        Column(
            id="status",
            name="Status",
            data_type=DType.STRING,
            description="Status des Datensatzes: draft, locked oder done",
        ),
    ],
)
