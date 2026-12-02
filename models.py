from datetime import datetime
from uuid import uuid4

def create_inspection(project, facility, asset_id, asset_type, location,
                      inspector, date, operating_condition, checklist):
    return {
        "inspection_id": str(uuid4())[:8].upper(),
        "project": project,
        "facility": facility,
        "asset_id": asset_id,
        "asset_type": asset_type,
        "location": location,
        "inspector": inspector,
        "inspection_date": date,
        "operating_condition": operating_condition,
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "checklist": checklist,
        "observations": [],
        "general_notes": ""
    }

def create_observation(description, category, severity, area, action, photo=""):
    return {
        "observation_id": str(uuid4())[:8].upper(),
        "description": description,
        "category": category,
        "severity": severity,
        "area_or_equipment_tag": area,
        "recommended_action": action,
        "photo_path": photo,
        "status": "OPEN"
    }
