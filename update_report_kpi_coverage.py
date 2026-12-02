from docx import Document
from docx.shared import Inches, Pt
from docx.oxml import OxmlElement
from docx.text.paragraph import Paragraph

source = "Smart_City_Traffic_Safety_Analysis_Final_Report.docx"
output = "Smart_City_Traffic_Safety_Analysis_Final_Report_KPI_UPDATED.docx"

doc = Document(source)

heading = next(
    p for p in doc.paragraphs
    if p.text.strip() == "8. METRICS AND KEY PERFORMANCE INDICATORS"
)

# Add an explanatory paragraph immediately after Section 8 heading
intro_xml = OxmlElement("w:p")
heading._p.addnext(intro_xml)
intro = Paragraph(intro_xml, heading._parent)
intro.add_run(
    "The following table maps all eight KPIs specified in the assignment "
    "to the available project data. Direct measurements, derived estimates "
    "and unavailable metrics are distinguished to avoid overstating the evidence."
)

# Create the KPI coverage table
table = doc.add_table(rows=1, cols=4)
table.style = "Table Grid"

headers = ["Assignment KPI", "Project result", "Availability", "Interpretation and limitation"]

for cell, text in zip(table.rows[0].cells, headers):
    cell.text = text

rows = [
    [
        "1. Total Vehicle Count",
        "8,713.37 average per segment record",
        "Qualified",
        "Traffic source contains rolling 30-day average segment counts. The sum of segment records is not a unique citywide vehicle total."
    ],
    [
        "2. Average Traffic Speed",
        "24.98 MPH",
        "Derived / estimated",
        "Mean estimated segment speed from 701,761 positive-speed congestion observations; not individual vehicle speed."
    ],
    [
        "3. Average Travel Time",
        "1.30 minutes",
        "Derived estimate",
        "Calculated from segment length and estimated segment speed. This is not directly observed journey or end-to-end travel time."
    ],
    [
        "4. Congestion Index",
        "Not calculated",
        "Unavailable",
        "Road-capacity data is absent. The assignment's volume-to-capacity formula cannot be applied reliably."
    ],
    [
        "5. Accident Count",
        "1,117,933 crashes",
        "Available",
        "Count of cleaned crash records in the full downloaded crash dataset."
    ],
    [
        "6. Accident Severity Distribution",
        "6 severity categories",
        "Available",
        "No indication: 952,628; non-incapacitating: 90,335; reported not evident: 53,381; unknown: 2,417; incapacitating: 18,011; fatal: 1,161."
    ],
    [
        "7. High-Risk Location Count",
        "169 streets",
        "Project-defined indicator",
        "169 of 1,681 streets exceed the project-defined 90th-percentile crash-count threshold. This is not an official or exposure-adjusted risk rating."
    ],
    [
        "8. Peak-Hour Traffic Share",
        "Not calculable",
        "Unavailable",
        "Traffic-count data is daily, without hourly vehicle counts. The 35.42% figure is peak-hour accident share, not vehicle traffic share."
    ]
]

for row_data in rows:
    cells = table.add_row().cells
    for cell, text in zip(cells, row_data):
        cell.text = text

# Move the table directly after the introductory paragraph
intro._p.addnext(table._tbl)

# Format table text
for row in table.rows:
    for cell in row.cells:
        for paragraph in cell.paragraphs:
            paragraph.paragraph_format.space_after = Pt(3)
            for run in paragraph.runs:
                run.font.size = Pt(8)

# Add an explanatory note after the table
note_xml = OxmlElement("w:p")
table._tbl.addnext(note_xml)
note = Paragraph(note_xml, heading._parent)
note.add_run(
    "Note: The peak-hour crash share (35.42%) is based on crashes recorded "
    "during 7–9 AM and 4–6 PM. It must not be interpreted as peak-hour vehicle "
    "traffic share. Missing or unavailable source fields were not imputed."
)

doc.save(output)

print("KPI COVERAGE REPORT CREATED")
print("File:", output)
print("KPI rows:", len(rows))
print("Total assignment KPIs addressed: 8")
