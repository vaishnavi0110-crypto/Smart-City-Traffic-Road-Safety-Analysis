from docx import Document

doc = Document("Smart_City_Traffic_Safety_Analysis_Final_Report.docx")

print("========== SECTION 8 CONTENT ==========")

active = False

for i, p in enumerate(doc.paragraphs):
    text = p.text.strip()

    if "8. METRICS AND KEY PERFORMANCE INDICATORS" in text:
        active = True

    if active:
        print(f"{i}: [{p.style.name}] {text}")

    if active and "9. ANALYTICAL APPROACH" in text:
        break
