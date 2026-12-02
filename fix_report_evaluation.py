from docx import Document
from pathlib import Path

source = Path("Smart_City_Traffic_Safety_Analysis_Final_Report.docx")
output = Path("Smart_City_Traffic_Safety_Analysis_Final_Report_CORRECTED.docx")

doc = Document(source)

table = doc.tables[9]

# Remove unsupported marks
for row in list(table.rows):
    table._tbl.remove(row._tr)

rows = [
    ["Evaluation item", "Details"],
    ["Total project evaluation", "50 marks"],
    ["Category-wise allocation", "To be assigned by the evaluator according to the official internship rubric."],
    ["Rubric reference", "The original assignment rubric was not available during report preparation."]
]

for row_data in rows:
    cells = table.add_row().cells
    for i, value in enumerate(row_data):
        cells[i].text = value

doc.save(output)

print("CORRECTED REPORT CREATED")
print("File:", output)
print("Size:", output.stat().st_size)