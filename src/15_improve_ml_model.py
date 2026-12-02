import csv
import math
import pickle
import random
import os
from collections import Counter, defaultdict

INPUT_FILE = "data/processed/accidents_cleaned.csv"
MODEL_FILE = "models/crash_severity_model.pkl"
OUTPUT_MODEL = "models/crash_severity_model_balanced.pkl"
REPORT_FILE = "reports/ml_balanced_results.txt"

SAMPLE_SIZE = 120000
RANDOM_SEED = 42

SEVERE = {"FATAL", "INCAPACITATING INJURY"}
NON_SEVERE = {
    "NO INDICATION OF INJURY",
    "NONINCAPACITATING INJURY",
    "REPORTED, NOT EVIDENT"
}
CLASSES = ["NON-SEVERE", "SEVERE"]

print("=" * 60)
print("BALANCED CRASH SEVERITY MODEL")
print("=" * 60)

# Load original model
with open(MODEL_FILE, "rb") as f:
    model = pickle.load(f)

numeric = model["numeric_features"]
categorical = model["categorical_features"]
class_counts = model["class_counts"]
cat_counts = model["categorical_counts"]
vocab = model["vocabularies"]
gaussian = model["gaussian_stats"]

# Recreate exactly the same sample
random.seed(RANDOM_SEED)
sample = []
eligible = 0

print("\nLoading and sampling accident records...")

with open(INPUT_FILE, "r", encoding="utf-8-sig", newline="") as f:
    reader = csv.DictReader(f)

    for row in reader:
        severity = row.get("MOST_SEVERE_INJURY", "").strip().upper()

        if severity in SEVERE:
            label = "SEVERE"
        elif severity in NON_SEVERE:
            label = "NON-SEVERE"
        else:
            continue

        features = {}

        for feature in numeric:
            try:
                features[feature] = float(row.get(feature) or 0)
            except ValueError:
                features[feature] = 0.0

        for feature in categorical:
            value = row.get(feature, "").strip().upper()
            features[feature] = value if value else "UNKNOWN"

        eligible += 1
        record = {"features": features, "label": label}

        if len(sample) < SAMPLE_SIZE:
            sample.append(record)
        else:
            position = random.randint(0, eligible - 1)
            if position < SAMPLE_SIZE:
                sample[position] = record

# Same stratified train/test split
groups = defaultdict(list)

for record in sample:
    groups[record["label"]].append(record)

train = []
test = []

for label in CLASSES:
    records = groups[label][:]
    random.shuffle(records)

    split = int(len(records) * 0.80)
    train.extend(records[:split])
    test.extend(records[split:])

random.shuffle(train)
random.shuffle(test)

print("Training records:", len(train))
print("Testing records:", len(test))

# Equal class priors: 50% each
def predict(features):
    scores = {}

    for label in CLASSES:
        score = math.log(0.5)

        for feature in numeric:
            value = features[feature]
            stats = gaussian[label][feature]
            mean = stats["mean"]
            variance = stats["variance"]

            score += (
                -0.5 * math.log(2 * math.pi * variance)
                - ((value - mean) ** 2) / (2 * variance)
            )

        for feature in categorical:
            value = features[feature]
            count = cat_counts[label][feature].get(value, 0)
            vocab_size = max(len(vocab[feature]), 1)

            probability = (
                count + 1
            ) / (
                class_counts[label] + vocab_size
            )

            score += math.log(probability)

        scores[label] = score

    return max(scores, key=scores.get)

# Evaluate
confusion = {
    label: {pred: 0 for pred in CLASSES}
    for label in CLASSES
}

correct = 0

print("\nEvaluating balanced model...")

for record in test:
    actual = record["label"]
    predicted = predict(record["features"])

    confusion[actual][predicted] += 1

    if actual == predicted:
        correct += 1

accuracy = correct / len(test)

def metrics(label):
    tp = confusion[label][label]
    fp = sum(confusion[other][label] for other in CLASSES if other != label)
    fn = sum(confusion[label][other] for other in CLASSES if other != label)

    precision = tp / (tp + fp) if tp + fp else 0
    recall = tp / (tp + fn) if tp + fn else 0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0

    return precision, recall, f1

print("\n" + "=" * 60)
print("BALANCED MODEL RESULTS")
print("=" * 60)

print(f"\nAccuracy: {accuracy:.4f}")

for label in CLASSES:
    p, r, f = metrics(label)
    print(f"\n{label}")
    print(f"Precision: {p:.4f}")
    print(f"Recall:    {r:.4f}")
    print(f"F1-score:  {f:.4f}")

print("\nConfusion Matrix")
print("Rows = Actual | Columns = Predicted")
print("                 NON-SEVERE       SEVERE")

for actual in CLASSES:
    print(
        f"{actual:<15} "
        f"{confusion[actual]['NON-SEVERE']:<17} "
        f"{confusion[actual]['SEVERE']}"
    )

# Save improved model
balanced_model = dict(model)
balanced_model["class_prior"] = {
    "NON-SEVERE": 0.5,
    "SEVERE": 0.5
}
balanced_model["balancing_method"] = "Equal class priors"

with open(OUTPUT_MODEL, "wb") as f:
    pickle.dump(balanced_model, f)

# Save report
os.makedirs("reports", exist_ok=True)

with open(REPORT_FILE, "w", encoding="utf-8") as f:
    f.write("SMART CITY - BALANCED CRASH SEVERITY MODEL\n")
    f.write("=" * 55 + "\n")
    f.write("Method: Gaussian and Categorical Naive Bayes\n")
    f.write("Balancing: Equal class priors (50% each)\n")
    f.write(f"Sample size: {len(sample)}\n")
    f.write(f"Training records: {len(train)}\n")
    f.write(f"Testing records: {len(test)}\n")
    f.write(f"Accuracy: {accuracy:.4f}\n\n")

    for label in CLASSES:
        p, r, score = metrics(label)
        f.write(
            f"{label}: Precision={p:.4f}, "
            f"Recall={r:.4f}, F1={score:.4f}\n"
        )

    f.write("\nConfusion Matrix:\n")
    f.write(str(confusion))

print("\nSaved improved model:", OUTPUT_MODEL)
print("Saved improved report:", REPORT_FILE)
print("\nBALANCED MODEL EVALUATION COMPLETED")
