import pandas as pd
import numpy as np
from pathlib import Path

# -------------------------------------------------
# 1. LOAD DATA
# -------------------------------------------------
input_file = Path("data/processed/road_risk_analysis.csv")
output_dir = Path("data/processed")
output_dir.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(input_file)

features = [
    "crash_count",
    "total_injuries",
    "total_fatalities"
]

X = df[features].apply(pd.to_numeric, errors="coerce")
X = X.fillna(X.median()).to_numpy(dtype=float)

# -------------------------------------------------
# 2. STANDARDIZE FEATURES
# -------------------------------------------------
mean = X.mean(axis=0)
std = X.std(axis=0)
std[std == 0] = 1

X_scaled = (X - mean) / std

# -------------------------------------------------
# 3. NUMPY K-MEANS IMPLEMENTATION
# -------------------------------------------------
def run_kmeans(data, k, seed=42, max_iter=300, n_init=10):

    best_inertia = np.inf
    best_labels = None
    best_centers = None

    for run in range(n_init):

        rng = np.random.default_rng(seed + run)

        # K-Means++ initialization
        centers = [data[rng.integers(len(data))]]

        for _ in range(1, k):
            distances = np.min(
                np.sum(
                    (data[:, None, :] - np.array(centers)[None, :, :]) ** 2,
                    axis=2
                ),
                axis=1
            )

            probabilities = distances / distances.sum()

            if not np.isfinite(probabilities).all() or probabilities.sum() == 0:
                index = rng.integers(len(data))
            else:
                index = rng.choice(len(data), p=probabilities)

            centers.append(data[index])

        centers = np.array(centers)

        # Iterative clustering
        for _ in range(max_iter):

            distances = np.sum(
                (data[:, None, :] - centers[None, :, :]) ** 2,
                axis=2
            )

            labels = np.argmin(distances, axis=1)

            new_centers = centers.copy()

            for cluster in range(k):
                members = data[labels == cluster]

                if len(members) > 0:
                    new_centers[cluster] = members.mean(axis=0)
                else:
                    new_centers[cluster] = data[rng.integers(len(data))]

            if np.allclose(centers, new_centers):
                centers = new_centers
                break

            centers = new_centers

        distances = np.sum(
            (data[:, None, :] - centers[None, :, :]) ** 2,
            axis=2
        )

        labels = np.argmin(distances, axis=1)
        inertia = np.sum((data - centers[labels]) ** 2)

        if inertia < best_inertia:
            best_inertia = inertia
            best_labels = labels.copy()
            best_centers = centers.copy()

    return best_labels, best_centers, best_inertia


# -------------------------------------------------
# 4. SILHOUETTE SCORE
# -------------------------------------------------
def calculate_silhouette(data, labels):

    unique_labels = np.unique(labels)
    n = len(data)

    if len(unique_labels) < 2 or len(unique_labels) >= n:
        return np.nan

    # Pairwise Euclidean distance matrix
    squared = np.sum(data ** 2, axis=1)
    distances = np.sqrt(
        np.maximum(
            squared[:, None] + squared[None, :]
            - 2 * data @ data.T,
            0
        )
    )

    scores = np.zeros(n)

    for i in range(n):

        own_cluster = labels[i]
        own_mask = labels == own_cluster

        if own_mask.sum() <= 1:
            scores[i] = 0
            continue

        a = distances[i, own_mask].sum() / (own_mask.sum() - 1)

        b = np.inf

        for other_cluster in unique_labels:
            if other_cluster == own_cluster:
                continue

            other_mask = labels == other_cluster
            average_distance = distances[i, other_mask].mean()

            b = min(b, average_distance)

        denominator = max(a, b)

        scores[i] = (
            (b - a) / denominator
            if denominator > 0 else 0
        )

    return float(scores.mean())


# -------------------------------------------------
# 5. EVALUATE CLUSTER COUNTS
# -------------------------------------------------
evaluation = []

for k in range(2, 7):

    labels, centers, inertia = run_kmeans(X_scaled, k)

    score = calculate_silhouette(X_scaled, labels)

    evaluation.append({
        "CLUSTER_COUNT": k,
        "SILHOUETTE_SCORE": score,
        "INERTIA": inertia
    })

evaluation_df = pd.DataFrame(evaluation)

evaluation_df.to_csv(
    output_dir / "kmeans_evaluation.csv",
    index=False
)

# Select best silhouette score
best_k = int(
    evaluation_df.loc[
        evaluation_df["SILHOUETTE_SCORE"].idxmax(),
        "CLUSTER_COUNT"
    ]
)

# -------------------------------------------------
# 6. FINAL K-MEANS MODEL
# -------------------------------------------------
final_labels, final_centers, final_inertia = run_kmeans(
    X_scaled,
    best_k
)

df["CLUSTER_ID"] = final_labels

# -------------------------------------------------
# 7. CLUSTER SUMMARY
# -------------------------------------------------
summary = (
    df.groupby("CLUSTER_ID")
    .agg(
        STREET_COUNT=("STREET_NAME", "count"),
        AVG_CRASH_COUNT=("crash_count", "mean"),
        AVG_INJURIES=("total_injuries", "mean"),
        AVG_FATALITIES=("total_fatalities", "mean")
    )
    .reset_index()
    .sort_values("AVG_CRASH_COUNT")
)

group_mapping = {
    cluster_id: f"Crash Burden Group {i+1}"
    for i, cluster_id in enumerate(summary["CLUSTER_ID"])
}

df["CRASH_BURDEN_GROUP"] = df["CLUSTER_ID"].map(group_mapping)
summary["CRASH_BURDEN_GROUP"] = summary["CLUSTER_ID"].map(group_mapping)

# -------------------------------------------------
# 8. SAVE RESULTS
# -------------------------------------------------
df.to_csv(
    output_dir / "street_kmeans_clusters.csv",
    index=False
)

summary.to_csv(
    output_dir / "kmeans_cluster_summary.csv",
    index=False
)

print("\nK-MEANS CLUSTERING COMPLETED")
print("Total streets:", len(df))
print("Selected cluster count:", best_k)

print("\nCLUSTER EVALUATION:")
print(evaluation_df.to_string(index=False))

print("\nCLUSTER SUMMARY:")
print(summary.to_string(index=False))

print("\nOUTPUT FILES:")
print("1. street_kmeans_clusters.csv")
print("2. kmeans_cluster_summary.csv")
print("3. kmeans_evaluation.csv")
