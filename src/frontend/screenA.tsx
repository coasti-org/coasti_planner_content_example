import { Flex } from "antd";

import {
  ActionButton,
  DataFilter,
  DataTable,
  PersistButton,
  ResetButton,
  SidebarLayout,
} from "@coasti/planner-ui/components";
import type {
  ColumnOverrides,
  ExtraColumns,
} from "@coasti/planner-ui/components";

const columnOverrides: ColumnOverrides = {
  konto: { width: 120 },
  betrag: { width: 120, align: "right" },
  datum: { width: 120 },
  is_active: { width: 60 },
  can_edit_roles: { hidden: true },
  status: { hidden: true },
};

const statusLabels: Record<string, string> = {
  draft: "Draft",
  locked: "Locked",
  done: "Done",
};

const extraColumns: ExtraColumns = {
  status_label: {
    title: "Status",
    label: (cell) => {
      const status = String(cell.row["status"] ?? "");
      return statusLabels[status] ?? status;
    },
    width: 120,
  },
};

export function ScreenA() {
  return (
    <SidebarLayout>
      <SidebarLayout.Sidebar>
        <section>
          <h3>Filters</h3>
          <Flex gap="middle" vertical>
            <Flex gap="small" vertical>
              <h4 style={{ margin: 0 }}>Kreis</h4>
              <DataFilter filterId="kreis" />
            </Flex>
            <Flex gap="small" vertical>
              <h4 style={{ margin: 0 }}>Amt</h4>
              <DataFilter filterId="amt" multiple />
            </Flex>
          </Flex>
        </section>
      </SidebarLayout.Sidebar>
      <SidebarLayout.Content>
        <h3>Extension screen</h3>
        <p>This screen uses Ant Design with the host theme.</p>
        <ActionButton actionId="dummy_notify_action">
          Notify the backend
        </ActionButton>
        <h4>SQLite Table</h4>
        <DataTable
          filterIds={["kreis", "amt"]}
          tableId="dummy_table"
          columnOverrides={columnOverrides}
          extraColumns={extraColumns}
        />
        <PersistButton tableId="dummy_table" />
        <ResetButton tableId="dummy_table" />
      </SidebarLayout.Content>
    </SidebarLayout>
  );
}
