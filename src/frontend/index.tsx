import type { ExtensionRuntimeContract } from "@coasti/planner-contract";

import { AgreementScreen } from "./agreementScreen";
import { ApplicationScreen } from "./applicationScreen";
import { HomePage } from "./homePage";
import { IngestionScreen } from "./ingestionScreen";
import { LandingPageCard } from "./landingPageCard";
import { OutletScreen } from "./outletScreen";
import { ScreenA } from "./screenA";

export function activate(context: ExtensionRuntimeContract): void {
  context.setHomeScreen(HomePage, {
    name: "Home",
    outletIds: ["current_stage"],
    actionIds: ["set_stage_draft", "set_stage_locked", "set_stage_done"],
  });
  context.setCard(LandingPageCard);
  context.setStickyFilters(["kreis", "amt"]);
  context.addScreen(ApplicationScreen, {
    id: "application",
    name: "Application",
  });
  context.addScreen(ScreenA, {
    id: "A",
    name: "Screen A",
    tableIds: ["dummy_table"],
    filterIds: ["kreis", "amt"],
    actionIds: ["dummy_notify_action"],
  });
  context.addScreen(AgreementScreen, {
    id: "agreement",
    name: "Agreement",
  });
  context.addScreen(IngestionScreen, {
    id: "ingestion",
    name: "Import CSV",
    tableIds: ["ingest_table"],
    actionIds: ["clear_ingest_table"],
  });
  context.addScreen(OutletScreen, {
    id: "outlets",
    name: "Outlets",
    outletIds: ["has_draft_rows", "amt_options"],
  });
}
