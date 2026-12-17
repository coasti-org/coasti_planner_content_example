import { Button, Flex, Typography } from "antd";
import { Download } from "lucide-react";

import {
  ActionButton,
  DataTable,
  IngestionUploader,
  IngestionUploaderButton,
} from "@coasti/planner-ui/components";

const testCsvBytes = 2 * 1024 * 1024;

/** Build a 2 MB CSV in the browser for upload testing. */
function generateTestCsv(): string {
  const header = "soll,ist,KontoNr\n";
  const lines = [header];
  let size = header.length;
  for (let row = 1; size < testCsvBytes; row += 1) {
    const line = `${(1000 + row).toFixed(2)},${(900 + row).toFixed(2)},${
      427000 + row
    }\n`;
    lines.push(line);
    size += line.length;
  }
  return lines.join("");
}

function downloadTestCsv(): void {
  const blob = new Blob([generateTestCsv()], {
    type: "text/csv;charset=utf-8",
  });
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.download = "ingest_test.csv";
  link.href = url;
  link.style.display = "none";
  document.body.append(link);
  link.click();
  link.remove();
  setTimeout(() => {
    URL.revokeObjectURL(url);
  }, 0);
}

/** Upload CSV rows and show the resulting ingest table. */
export function IngestionScreen() {
  return (
    <Flex gap="large" vertical>
      <div>
        <Flex align="center" gap="middle" justify="space-between" wrap>
          <Typography.Title level={3} style={{ margin: 0 }}>
            Import CSV
          </Typography.Title>
          <Button
            icon={<Download size={14} />}
            onClick={downloadTestCsv}
            size="small"
          >
            Download test CSV
          </Button>
        </Flex>
        <Typography.Paragraph style={{ marginTop: 8 }} type="secondary">
          The file needs the columns soll, ist and KontoNr. The backend checks
          every row before writing it to ingest_table.
        </Typography.Paragraph>
      </div>

      <Flex gap="small" vertical>
        <Typography.Title level={4} style={{ margin: 0 }}>
          Inline form
        </Typography.Title>
        <Typography.Paragraph style={{ margin: 0 }} type="secondary">
          Drop a CSV and press Upload. The table below refreshes on its own once
          the backend accepted the rows.
        </Typography.Paragraph>
        <IngestionUploader ingestionId="read_csv" />
      </Flex>

      <Flex gap="small" vertical>
        <Typography.Title level={4} style={{ margin: 0 }}>
          Behind a button
        </Typography.Title>
        <Typography.Paragraph style={{ margin: 0 }} type="secondary">
          The same form in a dialog, for screens that cannot spare the space.
          Closing it cancels a running upload; Restart picks another file.
        </Typography.Paragraph>
        <div>
          <IngestionUploaderButton ingestionId="read_csv">
            Open upload dialog
          </IngestionUploaderButton>
        </div>
      </Flex>

      <Flex gap="small" vertical>
        <Flex align="center" justify="space-between">
          <Typography.Title level={4} style={{ margin: 0 }}>
            Imported rows
          </Typography.Title>
          <ActionButton actionId="clear_ingest_table" danger type="default">
            Clear table
          </ActionButton>
        </Flex>
        <Typography.Paragraph style={{ margin: 0 }} type="secondary">
          Rows from both forms land here.
        </Typography.Paragraph>
        <DataTable tableId="ingest_table" />
      </Flex>
    </Flex>
  );
}
