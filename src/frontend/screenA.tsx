import {
  ActionButton,
  DataFilter,
  DataTable,
  PersistButton,
  ResetButton,
  SidebarLayout,
} from "@coasti/planner-ui/components";

export function ScreenA() {
  return (
    <SidebarLayout>
      <SidebarLayout.Sidebar>
        <section>
          <h3>Filters</h3>
          <DataFilter sourceSqlId="dummy_filter" />
        </section>
      </SidebarLayout.Sidebar>
      <SidebarLayout.Content>
        <h3>Extension screen</h3>
        <p>This screen uses Ant Design with the host theme.</p>
        <ActionButton
          actionId="dummy_notify_with_params"
          params={{ message: "My Message", sender: "Developer" }}
        >
          Notify the backend
        </ActionButton>
        <h4>SQLite Table</h4>
        <DataTable filterIds={["dummy_filter"]} sourceSqlId="dummy_table" />
        <PersistButton tableId="dummy_table" />
        <ResetButton tableId="dummy_table" />
      </SidebarLayout.Content>
    </SidebarLayout>
  );
}
