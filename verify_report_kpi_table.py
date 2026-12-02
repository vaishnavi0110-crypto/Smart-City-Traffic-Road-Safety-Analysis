from docx import Document

path = "Smart_City_Traffic_Safety_Analysis_Final_Report_KPI_UPDATED.docx"
doc = Document(path)

print("TOTAL TABLES:", len(doc.tables))

for i, table in enumerate(doc.tables):
    if any("Assignment KPI" in cell.text for row in table.rows for cell in row.cells):
        print("\nKPI TABLE FOUND")
        print("ROWS:", len(table.rows))
        for row in table.rows:
            print(" | ".join(cell.text.replace("\n", " ") for cell in row.cells))

print("\nSECTION 8 AND 9 ORDER:")
for i, p in enumerate(doc.paragraphs):
    if p.text.strip().startswith(("8. METRICS", "9. ANALYTICAL")):
        print(i, p.text)
