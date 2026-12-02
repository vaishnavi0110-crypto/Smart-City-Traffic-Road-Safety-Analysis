from docx import Document

doc = Document("Smart_City_Traffic_Safety_Analysis_Final_Report.docx")

print("========== REPORT HEADINGS ==========")

for i, p in enumerate(doc.paragraphs):
    if p.style.name.startswith("Heading") or any(
        word in p.text.lower()
        for word in ["kpi", "congestion", "traffic speed", "travel time", "peak hour"]
    ):
        if p.text.strip():
            print(f"Paragraph {i} [{p.style.name}]: {p.text.strip()}")

print("\n========== EXISTING TABLE CONTENTS ==========")

for i, table in enumerate(doc.tables):
    print(f"\nTABLE {i+1}")
    for row in table.rows[:5]:
        print(" | ".join(cell.text.strip() for cell in row.cells))
