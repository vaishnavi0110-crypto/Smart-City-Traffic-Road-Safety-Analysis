import pandas as pd

files = [
    "kmeans_cluster_summary.csv",
    "kmeans_evaluation.csv",
    "street_kmeans_clusters.csv",
    "traffic_safety_kpis.csv"
]

for file in files:
    path = "data/processed/" + file
    df = pd.read_csv(path)

    print("\n" + "=" * 60)
    print("FILE:", file)
    print("ROWS:", len(df))
    print("COLUMNS:", df.columns.tolist())
    print("\nSAMPLE:")
    print(df.head(5).to_string(index=False))
