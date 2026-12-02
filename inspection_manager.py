from checklist import build_checklist
from models import create_inspection, create_observation
from validators import required, validate_date, validate_severity
from storage import save_inspection, load_inspections

class InspectionManager:
    def create_inspection(self, project, facility, asset_id, asset_type,
                          location, inspector, date, operating_condition):
        project = required(project, "Project")
        facility = required(facility, "Facility")
        asset_id = required(asset_id, "Asset ID")
        inspector = required(inspector, "Inspector")
        date = validate_date(date)
        return create_inspection(
            project, facility, asset_id, asset_type.strip(), location.strip(),
            inspector, date, operating_condition.strip(), build_checklist()
        )

    def add_observation(self, record, description, category, severity,
                        area, action, photo=""):
        description = required(description, "Observation description")
        severity = validate_severity(severity)
        record["observations"].append(
            create_observation(description, category, severity, area, action, photo)
        )

    def save(self, record):
        return save_inspection(record)

    def history(self):
        return load_inspections()
