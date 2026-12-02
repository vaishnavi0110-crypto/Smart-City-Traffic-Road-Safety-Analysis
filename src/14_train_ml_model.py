import csv
import math
import pickle
import random
import os
from collections import Counter, defaultdict

# ============================================================
# SMART CITY - CRASH SEVERITY CLASSIFICATION
# Pure Python Naive Bayes Model
# ============================================================

INPUT_FILE = "data/processed/accidents_cleaned.csv"
MODEL_FILE = "models/crash_severity_model.pkl"
REPORT_FILE = "reports/ml_model_results.txt"
MATRIX_FILE = "reports/confusion_matrix.csv"

SAMPLE_SIZE = 120000
RANDOM_SEED = 42

NUMERIC_FEATURES = [
    "POSTED_SPEED_LIMIT",
    "CRASH_HOUR",
    "CRASH_DAY_OF_WEEK",
    "CRASH_MONTH"
]

CATEGORICAL_FEATURES = [
    "WEATHER_CONDITION",
    "LIGHTING_CONDITION",
    "FIRST_CRASH_TYPE",
    "TRAFFICWAY_TYPE",
    "ROADWAY_SURFACE_COND",
    "ROAD_DEFECT"
]

FEATURES = NUMERIC_FEATURES + CATEGORICAL_FEATURES

SEVERE_LABELS = {
    "FATAL",
    "INCAPACITATING INJURY"
}

NON_SEVERE_LABELS = {
    "NO INDICATION OF INJURY",
    "NONINCAPACITATING INJURY",
    "REPORTED, NOT EVIDENT"
}

CLASSES = ["NON-SEVERE", "SEVERE"]


def safe_number(value):
    try:
        return float(value)
    except (ValueError, TypeError):
        return 0.0


def extract_features(row):
    result = {}

    for feature in NUMERIC_FEATURES:
        result[feature] = safe_number(row.get(feature))

    for feature in CATEGORICAL_FEATURES:
        value = row.get(feature, "").strip().upper()
        result[feature] = value if value else "UNKNOWN"

    return result


# ------------------------------------------------------------
# 1. LOAD AND SAMPLE DATA
# ------------------------------------------------------------

print("=" * 65)
print("SMART CITY CRASH SEVERITY CLASSIFICATION")
print("=" * 65)

print("\nReading accident dataset...")
print("Sampling up to", SAMPLE_SIZE, "valid records...")

random.seed(RANDOM_SEED)
sample = []
eligible_count = 0

with open(INPUT_FILE, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        severity = row.get("MOST_SEVERE_INJURY", "").strip().upper()

        if severity in SEVERE_LABELS:
            label = "SEVERE"
        elif severity in NON_SEVERE_LABELS:
            label = "NON-SEVERE"
        else:
            continue

        record = {
            "features": extract_features(row),
            "label": label
        }

        eligible_count += 1

        if len(sample) < SAMPLE_SIZE:
            sample.append(record)
        else:
            position = random.randint(0, eligible_count - 1)

            if position < SAMPLE_SIZE:
                sample[position] = record

print("Eligible records:", eligible_count)
print("Sampled records:", len(sample))

if len(sample) < 100:
    raise ValueError("Not enough valid records to train the model.")


# ------------------------------------------------------------
# 2. CHECK CLASS DISTRIBUTION
# ------------------------------------------------------------

class_groups = defaultdict(list)

for record in sample:
    class_groups[record["label"]].append(record)

print("\nClass distribution:")

for label in CLASSES:
    print(label, ":", len(class_groups[label]))

if not class_groups["SEVERE"] or not class_groups["NON-SEVERE"]:
    raise ValueError("Both classes must contain records.")


# ------------------------------------------------------------
# 3. STRATIFIED TRAIN / TEST SPLIT
# ------------------------------------------------------------

train_records = []
test_records = []

for label in CLASSES:
    records = class_groups[label][:]
    random.shuffle(records)

    split_position = int(len(records) * 0.80)

    train_records.extend(records[:split_position])
    test_records.extend(records[split_position:])

random.shuffle(train_records)
random.shuffle(test_records)

print("\nTraining records:", len(train_records))
print("Testing records:", len(test_records))


# ------------------------------------------------------------
# 4. TRAIN NAIVE BAYES MODEL
# ------------------------------------------------------------

print("\nTraining Naive Bayes model...")

class_counts = Counter()
categorical_counts = {
    label: {feature: Counter() for feature in CATEGORICAL_FEATURES}
    for label in CLASSES
}

numeric_values = {
    label: {feature: [] for feature in NUMERIC_FEATURES}
    for label in CLASSES
}

vocabularies = {
    feature: set() for feature in CATEGORICAL_FEATURES
}

for record in train_records:
    label = record["label"]
    features = record["features"]

    class_counts[label] += 1

    for feature in NUMERIC_FEATURES:
        numeric_values[label][feature].append(features[feature])

    for feature in CATEGORICAL_FEATURES:
        value = features[feature]
        categorical_counts[label][feature][value] += 1
        vocabularies[feature].add(value)


# Calculate Gaussian mean and variance

gaussian_stats = {
    label: {} for label in CLASSES
}

for label in CLASSES:
    for feature in NUMERIC_FEATURES:
        values = numeric_values[label][feature]

        mean = sum(values) / len(values)

        variance = sum(
            (value - mean) ** 2 for value in values
        ) / len(values)

        gaussian_stats[label][feature] = {
            "mean": mean,
            "variance": max(variance, 1.0)
        }


# ------------------------------------------------------------
# 5. PREDICTION FUNCTION
# ------------------------------------------------------------

def predict(features):

    scores = {}

    total_records = sum(class_counts.values())

    for label in CLASSES:

        score = math.log(
            (class_counts[label] + 1) /
            (total_records + len(CLASSES))
        )

        # Gaussian probability for numeric features
        for feature in NUMERIC_FEATURES:

            value = features[feature]
            stats = gaussian_stats[label][feature]

            mean = stats["mean"]
            variance = stats["variance"]

            log_probability = -0.5 * math.log(
                2 * math.pi * variance
            ) - ((value - mean) ** 2) / (2 * variance)

            score += log_probability

        # Categorical probability with Laplace smoothing
        for feature in CATEGORICAL_FEATURES:

            value = features[feature]

            count = categorical_counts[label][feature][value]
            vocabulary_size = max(len(vocabularies[feature]), 1)

            probability = (
                count + 1
            ) / (
                class_counts[label] + vocabulary_size
            )

            score += math.log(probability)

        scores[label] = score

    return max(scores, key=scores.get)


# ------------------------------------------------------------
# 6. EVALUATE MODEL
# ------------------------------------------------------------

print("\nEvaluating test records...")

confusion = {
    "NON-SEVERE": {
        "NON-SEVERE": 0,
        "SEVERE": 0
    },
    "SEVERE": {
        "NON-SEVERE": 0,
        "SEVERE": 0
    }
}

correct = 0

for record in test_records:

    actual = record["label"]
    predicted = predict(record["features"])

    confusion[actual][predicted] += 1

    if actual == predicted:
        correct += 1

total_test = len(test_records)
accuracy = correct / total_test if total_test else 0


# ------------------------------------------------------------
# 7. CALCULATE PRECISION, RECALL AND F1
# ------------------------------------------------------------

def calculate_metrics(label):

    true_positive = confusion[label][label]

    false_positive = sum(
        confusion[other][label]
        for other in CLASSES if other != label
    )

    false_negative = sum(
        confusion[label][other]
        for other in CLASSES if other != label
    )

    precision = (
        true_positive / (true_positive + false_positive)
        if true_positive + false_positive else 0
    )

    recall = (
        true_positive / (true_positive + false_negative)
        if true_positive + false_negative else 0
    )

    f1 = (
        2 * precision * recall / (precision + recall)
        if precision + recall else 0
    )

    return precision, recall, f1


report_lines = []

for label in CLASSES:

    precision, recall, f1 = calculate_metrics(label)

    report_lines.append(
        f"{label:<15} "
        f"Precision: {precision:.4f}  "
        f"Recall: {recall:.4f}  "
        f"F1-score: {f1:.4f}"
    )


# ------------------------------------------------------------
# 8. DISPLAY RESULTS
# ------------------------------------------------------------

print("\n" + "=" * 65)
print("MODEL EVALUATION RESULTS")
print("=" * 65)

print(f"\nAccuracy: {accuracy:.4f}")

for line in report_lines:
    print(line)

print("\nConfusion Matrix:")
print("Rows = Actual | Columns = Predicted")
print("                 NON-SEVERE       SEVERE")

for actual in CLASSES:
    print(
        f"{actual:<15} "
        f"{confusion[actual]['NON-SEVERE']:<17} "
        f"{confusion[actual]['SEVERE']}"
    )


# ------------------------------------------------------------
# 9. SAVE TRAINED MODEL
# ------------------------------------------------------------

os.makedirs("models", exist_ok=True)
os.makedirs("reports", exist_ok=True)

model_data = {
    "algorithm": "Gaussian and Categorical Naive Bayes",
    "features": FEATURES,
    "numeric_features": NUMERIC_FEATURES,
    "categorical_features": CATEGORICAL_FEATURES,
    "classes": CLASSES,
    "class_counts": dict(class_counts),
    "categorical_counts": {
        label: {
            feature: dict(counts)
            for feature, counts in categorical_counts[label].items()
        }
        for label in CLASSES
    },
    "vocabularies": {
        feature: list(values)
        for feature, values in vocabularies.items()
    },
    "gaussian_stats": gaussian_stats
}

with open(MODEL_FILE, "wb") as file:
    pickle.dump(model_data, file)


# ------------------------------------------------------------
# 10. SAVE CONFUSION MATRIX
# ------------------------------------------------------------

with open(MATRIX_FILE, "w", encoding="utf-8", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Actual Class",
        "Predicted Non-Severe",
        "Predicted Severe"
    ])

    for label in CLASSES:
        writer.writerow([
            label,
            confusion[label]["NON-SEVERE"],
            confusion[label]["SEVERE"]
        ])


# ------------------------------------------------------------
# 11. SAVE METRICS REPORT
# ------------------------------------------------------------

with open(REPORT_FILE, "w", encoding="utf-8") as file:

    file.write("SMART CITY CRASH SEVERITY CLASSIFICATION\n")
    file.write("=" * 55 + "\n\n")

    file.write("Algorithm: Gaussian and Categorical Naive Bayes\n")
    file.write(f"Eligible records: {eligible_count}\n")
    file.write(f"Sampled records: {len(sample)}\n")
    file.write(f"Training records: {len(train_records)}\n")
    file.write(f"Testing records: {len(test_records)}\n\n")

    file.write("Target: Severe vs Non-Severe\n")
    file.write("Severe = Fatal or Incapacitating Injury\n")
    file.write("Non-Severe = No Indication, Nonincapacitating,\n")
    file.write("              or Reported, Not Evident\n\n")

    file.write(f"Accuracy: {accuracy:.4f}\n\n")

    file.write("CLASSIFICATION METRICS\n")
    file.write("\n".join(report_lines))

    file.write("\n\nCONFUSION MATRIX\n")
    file.write("Rows = Actual | Columns = Predicted\n")
    file.write(str(confusion))

    file.write(
        "\n\nLIMITATION:\n"
        "This is retrospective crash severity classification.\n"
        "It is not a live pre-crash prediction system.\n"
        "FIRST_CRASH_TYPE is event-related information.\n"
        "Results are based on a reproducible sample of records.\n"
    )


# ------------------------------------------------------------
# 12. COMPLETION
# ------------------------------------------------------------

print("\nSaved model:", MODEL_FILE)
print("Saved report:", REPORT_FILE)
print("Saved confusion matrix:", MATRIX_FILE)

print("\nMODEL TRAINING COMPLETED")
