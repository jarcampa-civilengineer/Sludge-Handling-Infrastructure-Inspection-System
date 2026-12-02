CHECKLIST_ITEMS = [
    ("Concrete tanks and basins", "Inspect accessible walls, slabs, supports, and surfaces for cracking, spalling, exposed reinforcement, or deterioration.", "Civil / Structural"),
    ("Sludge channels and launders", "Check visible lining, concrete condition, joint integrity, deposits, blockages, and leakage evidence.", "Civil / Structural"),
    ("Thickeners and clarifiers", "Record visible condition of tank walls, walkways, bridges, supports, and accessible mechanisms.", "Process Structures"),
    ("Sludge hoppers and chutes", "Look for abrasion, corrosion, buildup, leakage, damaged liners, and discharge obstructions.", "Process Equipment"),
    ("Pumps and motors", "Record visible leakage, corrosion, unusual vibration/noise reported by operators, damaged guards, and equipment condition.", "Mechanical"),
    ("Piping, valves, and fittings", "Inspect accessible sludge piping, supports, joints, flanges, valves, and signs of leakage or corrosion.", "Piping"),
    ("Equipment foundations and anchors", "Review visible concrete deterioration, grout condition, anchor bolts, and signs of movement.", "Foundations"),
    ("Coatings and corrosion protection", "Look for coating breakdown, blistering, peeling, corrosion staining, or exposed substrate.", "Protective Systems"),
    ("Electrical and instrumentation interfaces", "Note visible enclosure damage, conduit/support issues, cable exposure, and instrument mounting concerns.", "Electrical / I&C"),
    ("Access platforms, ladders, and handrails", "Record visible corrosion, loose connections, damaged grating, and access hazards.", "Safety / Access"),
    ("Drainage and washdown systems", "Check accessible drains, sumps, washdown lines, and signs of ponding or blockage.", "Drainage"),
    ("Housekeeping and process area", "Record sludge accumulation, spills, debris, odors, and access restrictions.", "Operations"),
    ("Safety and isolation conditions", "Document observed hazards and confirm inspection limitations; do not operate or isolate equipment through this tool.", "Safety"),
]

def build_checklist():
    return [
        {"item": item, "guidance": guidance, "category": category,
         "status": "NOT REVIEWED", "notes": ""}
        for item, guidance, category in CHECKLIST_ITEMS
    ]
