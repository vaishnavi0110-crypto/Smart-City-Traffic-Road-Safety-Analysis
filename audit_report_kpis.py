from docx import Document

file = "Smart_City_Traffic_Safety_Analysis_Final_Report.docx"
doc = Document(file)

terms = [
    "Total Vehicle",
    "Average Traffic",
    "Travel Time",
    "Congestion Index",
    "Accident Count",
    "Severity Distribution",
    "High-Risk",
    "Peak-Hour"
]

print("========== KPI DOCUMENTATION AUDIT ==========")

content = []

for i, p in enumerate(doc.paragraphs):
    if p.text.strip():
        content.append(("PARAGRAPH", i, p.text.strip()))

for ti, table in enumerate(doc.tables):
    for ri, row in enumerate(table.rows):
        text = " | ".join(cell.text.strip() for cell in row.cells)
        if text.strip():
            content.append((f"TABLE {ti+1}, ROW {ri+1}", ri, text))

for term in terms:
    matches = [item for item in content if term.lower() in item[2].lower()]
    print(f"\n--- {term} ---")
    if matches:
        for item in matches[:5]:
            print(item[0], ":", item[2])
    else:
        print("NOT FOUND")

print("\nTOTAL TABLES:", len(doc.tables))
