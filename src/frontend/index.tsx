import type { ExtensionRuntimeContract } from "@coasti/planner-contract";

import { AgreementScreen } from "./agreementScreen";
import { ApplicationScreen } from "./applicationScreen";
import { HomePage } from "./homePage";
import { IngestionScreen } from "./ingestionScreen";
import { LandingPageCard } from "./landingPageCard";
import { OutletScreen } from "./outletScreen";
import { ScreenA } from "./screenA";

export function activate(context: ExtensionRuntimeContract): void {
  context.set_home_screen(HomePage, { name: "Home" });
  context.set_card(LandingPageCard);
  context.set_sticky_filters(["kreis", "amt"]);
  context.add_screen(ApplicationScreen, {
    id: "application",
    name: "Application",
  });
  context.add_screen(ScreenA, {
    id: "A",
    name: "Screen A",
    tableIds: ["dummy_table"],
    filterIds: ["kreis", "amt"],
    actionIds: ["dummy_notify_action"],
  });
  context.add_screen(AgreementScreen, {
    id: "agreement",
    name: "Agreement",
  });
  context.add_screen(IngestionScreen, {
    id: "ingestion",
    name: "Import CSV",
    tableIds: ["ingest_table"],
    actionIds: ["clear_ingest_table"],
  });
  context.add_screen(OutletScreen, {
    id: "outlets",
    name: "Outlets",
    outletIds: ["has_draft_rows", "amt_options"],
  });
}
