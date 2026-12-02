import json

path = "Smart_City_Traffic_Safety_Analysis.ipynb"

with open(path, "r", encoding="utf-8") as f:
    nb = json.load(f)

terms = [
    "Total Vehicle Count",
    "Average Traffic Speed",
    "Average Travel Time",
    "Congestion Index",
    "Accident Count",
    "Accident Severity Distribution",
    "High-Risk Location Count",
    "Peak-Hour Traffic Share"
]

text = "\n".join(
    "".join(cell.get("source", []))
    for cell in nb.get("cells", [])
)

print("NOTEBOOK CELLS:", len(nb["cells"]))
print("\n========== KPI COVERAGE ==========")

for term in terms:
    found = term.lower() in text.lower()
    print(f"{term}: {'FOUND' if found else 'NOT FOUND'}")

print("\n========== NOTEBOOK EXECUTION ==========")
code_cells = [c for c in nb["cells"] if c.get("cell_type") == "code"]
executed = sum(c.get("execution_count") is not None for c in code_cells)
errors = [
    out for c in code_cells for out in c.get("outputs", [])
    if out.get("output_type") == "error"
]

print("Code cells:", len(code_cells))
print("Executed cells:", executed)
print("Stored errors:", len(errors))
