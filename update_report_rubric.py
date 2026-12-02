from docx import Document
from pathlib import Path

source = Path("Smart_City_Traffic_Safety_Analysis_Final_Report_CORRECTED.docx")
output = Path("Smart_City_Traffic_Safety_Analysis_Final_Report_FINAL.docx")

if not source.exists():
    raise FileNotFoundError(f"Source report not found: {source}")

doc = Document(source)

if len(doc.tables) < 10:
    raise ValueError("Expected evaluation table (table 10) was not found.")

table = doc.tables[9]

rows = [
    ["Criteria", "Marks"],
    ["Data Collection, Cleaning & Preparation", "10"],
    ["EDA, KPI Calculation & Interpretation", "10"],
    ["Dashboard Design & Interactivity (Power BI / Tableau)", "10"],
    ["ML Model Implementation, Evaluation & Insights", "15"],
    ["Documentation, Presentation & Demonstration", "5"],
    ["Total", "50"],
]

for row in list(table.rows):
    table._tbl.remove(row._tr)

for row_data in rows:
    cells = table.add_row().cells
    for i, value in enumerate(row_data):
        cells[i].text = value

doc.save(output)

print("CORRECTED REPORT CREATED")
print("File:", output.name)
print("Total tables:", len(doc.tables))
print("Official evaluation total: 50 marks")
