# Sludge Handling Infrastructure Inspection System

A small Python command-line application for documenting inspections of sludge handling infrastructure at water and wastewater treatment facilities.

## Requirements
- Python 3.9 or newer
- No third-party packages required

## Run
```bash
python main.py
```

## Workflow
1. Enter project, facility, asset ID/type, location, inspector, date, and operating condition.
2. Complete the inspection checklist using PASS, DEFICIENCY, or N/A.
3. Add observations with severity, equipment tag/location, recommended action, and optional photo path.
4. Save the record and generate inspection reports.

## Project files
- `main.py` — command-line interface
- `models.py` — inspection and observation data structures
- `checklist.py` — sludge infrastructure inspection checklist
- `validators.py` — required-field, date, and severity validation
- `storage.py` — JSON persistence
- `inspection_manager.py` — inspection workflow and record management
- `report_generator.py` — HTML, JSON, and CSV reports

## Generated output
- `data/sludge_inspection_<ID>.json` — saved inspection record
- `reports/sludge_inspection_<ID>.html` — printable inspection report
- `reports/sludge_inspection_<ID>.json` — report data copy
- `reports/sludge_observation_register.csv` — cumulative observation register

Open the HTML report in a browser and select **Print → Save as PDF** if a PDF copy is needed.

## Engineering and safety limitations
This tool is for inspection documentation and preliminary visual screening. It does not certify structural integrity, equipment condition, process performance, or regulatory compliance. Follow facility-specific lockout/tagout, confined-space, chemical, biological, and other safety procedures. Use approved drawings, specifications, operating procedures, and qualified engineering review for acceptance and repair decisions.
