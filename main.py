from inspection_manager import InspectionManager
from report_generator import ReportGenerator

def ask(prompt, default=""):
    suffix = f" [{default}]" if default else ""
    value = input(f"{prompt}{suffix}: ").strip()
    return value or default

def main():
    manager = InspectionManager()
    print("\n=== SLUDGE HANDLING INFRASTRUCTURE INSPECTION SYSTEM ===")
    project = ask("Project name")
    facility = ask("Facility / plant name")
    asset_id = ask("Asset ID (tank, thickener, channel, pump, etc.)")
    asset_type = ask("Asset type", "Sludge tank")
    location = ask("Location / process area")
    inspector = ask("Inspector")
    date = ask("Inspection date (YYYY-MM-DD)")
    operating = ask("Operating condition (online / offline / isolated / unknown)", "unknown")

    record = manager.create_inspection(
        project, facility, asset_id, asset_type, location, inspector, date, operating
    )

    print("\n--- Infrastructure inspection checklist ---")
    for index, item in enumerate(record["checklist"]):
        print(f"\n{index + 1}. {item['item']} [{item['category']}]")
        print(f"   Guidance: {item['guidance']}")
        status = ask("   Result: PASS / DEFICIENCY / N/A", "N/A").upper()
        while status not in {"PASS", "DEFICIENCY", "N/A"}:
            status = ask("   Enter PASS, DEFICIENCY, or N/A").upper()
        record["checklist"][index]["status"] = status
        record["checklist"][index]["notes"] = ask("   Field notes / readings")

    print("\n--- Add observations / deficiencies (blank description to finish) ---")
    while True:
        description = ask("Observation description")
        if not description:
            break
        category = ask("Category", "Civil / Structural")
        severity = ask("Severity: LOW / MEDIUM / HIGH / CRITICAL", "MEDIUM").upper()
        while severity not in {"LOW", "MEDIUM", "HIGH", "CRITICAL"}:
            severity = ask("Enter LOW, MEDIUM, HIGH, or CRITICAL").upper()
        area = ask("Specific location / equipment tag / grid")
        action = ask("Recommended follow-up / corrective action")
        photo = ask("Photo file path (optional)")
        manager.add_observation(record, description, category, severity, area, action, photo)

    record["general_notes"] = ask("General inspection notes")
    json_path = manager.save(record)
    html_path = ReportGenerator().generate(record)

    print("\nInspection saved.")
    print(f"JSON record: {json_path}")
    print(f"HTML report: {html_path}")
    print("Open the HTML report in a browser and use Print > Save as PDF if required.")

if __name__ == "__main__":
    main()
