import json

path = "Smart_City_Traffic_Safety_Analysis.ipynb"

with open(path, "r", encoding="utf-8") as f:
    nb = json.load(f)

for i, cell in enumerate(nb["cells"]):
    for out in cell.get("outputs", []):
        if out.get("output_type") == "error":
            print("\n" + "=" * 65)
            print("CELL INDEX:", i)
            print("EXECUTION COUNT:", cell.get("execution_count"))
            print("\nCELL CODE:")
            print("".join(cell.get("source", []))[:1500])
            print("\nERROR:")
            print(out.get("ename"), "-", out.get("evalue"))
            print("\nTRACEBACK:")
            print("\n".join(out.get("traceback", [])))

print("\n========== UNEXECUTED CODE CELLS ==========")
for i, cell in enumerate(nb["cells"]):
    if cell.get("cell_type") == "code" and cell.get("execution_count") is None:
        print("\nCELL INDEX:", i)
        print("".join(cell.get("source", []))[:1000])
