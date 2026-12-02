import csv
import html
import json
from pathlib import Path

class ReportGenerator:
    def generate(self, record):
        report_dir = Path("reports")
        report_dir.mkdir(parents=True, exist_ok=True)
        record_id = record["inspection_id"]

        json_path = report_dir / f"sludge_inspection_{record_id}.json"
        json_path.write_text(json.dumps(record, indent=2), encoding="utf-8")

        checklist_rows = "".join(
            "<tr><td>{}</td><td>{}</td><td>{}</td><td>{}</td></tr>".format(
                html.escape(row["item"]), html.escape(row["category"]),
                html.escape(row["status"]), html.escape(row["notes"])
            )
            for row in record["checklist"]
        )
        observation_rows = "".join(
            "<tr><td>{}</td><td>{}</td><td>{}</td><td>{}</td><td>{}</td><td>{}</td></tr>".format(
                html.escape(row["observation_id"]), html.escape(row["severity"]),
                html.escape(row["category"]), html.escape(row["area_or_equipment_tag"]),
                html.escape(row["description"]), html.escape(row["recommended_action"])
            )
            for row in record["observations"]
        ) or '<tr><td colspan="6">No observations recorded.</td></tr>'

        failed = sum(row["status"] == "DEFICIENCY" for row in record["checklist"])
        high = sum(row["severity"] in {"HIGH", "CRITICAL"} for row in record["observations"])
        summary = "FOLLOW-UP REQUIRED" if failed or high else "DOCUMENTED - REVIEW REQUIRED"

        page = f"""<!doctype html><html><head><meta charset="utf-8">
<title>Sludge Handling Inspection {record_id}</title>
<style>
body {{ font:14px Arial,sans-serif; margin:32px; color:#222; }}
h1,h2 {{ color:#23445c; }}
table {{ border-collapse:collapse; width:100%; margin:12px 0 26px; }}
th,td {{ border:1px solid #bbb; padding:8px; text-align:left; vertical-align:top; }}
th {{ background:#eaf0f4; }}
.meta {{ line-height:1.8; }}
@media print {{ body {{ margin:15mm; }} }}
</style></head><body>
<h1>Sludge Handling Infrastructure Inspection Report</h1>
<div class="meta">
<b>Project:</b> {html.escape(record['project'])}<br>
<b>Facility:</b> {html.escape(record['facility'])}<br>
<b>Asset ID:</b> {html.escape(record['asset_id'])}<br>
<b>Asset type:</b> {html.escape(record['asset_type'])}<br>
<b>Location:</b> {html.escape(record['location'])}<br>
<b>Inspector:</b> {html.escape(record['inspector'])}<br>
<b>Inspection date:</b> {html.escape(record['inspection_date'])}<br>
<b>Operating condition:</b> {html.escape(record['operating_condition'])}<br>
<b>Inspection ID:</b> {record_id}<br>
<b>Screening summary:</b> {summary}
</div>
<h2>Inspection Checklist</h2>
<table><tr><th>Item</th><th>Category</th><th>Result</th><th>Notes / readings</th></tr>
{checklist_rows}</table>
<h2>Observations / Deficiencies</h2>
<table><tr><th>ID</th><th>Severity</th><th>Category</th><th>Location / Tag</th>
<th>Description</th><th>Recommended action</th></tr>
{observation_rows}</table>
<h2>General Notes</h2>
<p>{html.escape(record.get('general_notes', '')) or 'None recorded.'}</p>
<h2>Limitations and Safety</h2>
<p>This report documents observations entered by the inspector. It is not an equipment
condition certification, process-performance assessment, confined-space permit, or
determination of regulatory compliance. Follow facility lockout/tagout, confined-space,
chemical, biological, and other applicable safety procedures. Acceptance and repair
decisions require approved documents and qualified review.</p>
</body></html>"""

        html_path = report_dir / f"sludge_inspection_{record_id}.html"
        html_path.write_text(page, encoding="utf-8")

        csv_path = report_dir / "sludge_observation_register.csv"
        write_header = not csv_path.exists()
        with csv_path.open("a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            if write_header:
                writer.writerow([
                    "Inspection ID", "Project", "Facility", "Asset ID", "Asset Type",
                    "Date", "Observation ID", "Severity", "Category", "Location / Tag",
                    "Description", "Recommended Action", "Status"
                ])
            for row in record["observations"]:
                writer.writerow([
                    record_id, record["project"], record["facility"], record["asset_id"],
                    record["asset_type"], record["inspection_date"], row["observation_id"],
                    row["severity"], row["category"], row["area_or_equipment_tag"],
                    row["description"], row["recommended_action"], row["status"]
                ])

        return str(html_path)
