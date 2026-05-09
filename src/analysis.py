import pandas as pd
import matplotlib.pyplot as plt

# Load evaluation file
df = pd.read_csv("evaluation.csv")

# -----------------------------
# ENTITY ACCURACY
# -----------------------------

whisper_correct = (
    (df["whisper_entity_correct"] == "Yes").sum()
)

deepgram_correct = (
    (df["deepgram_entity_correct"] == "Yes").sum()
)

total = len(df)

whisper_accuracy = (whisper_correct / total) * 100
deepgram_accuracy = (deepgram_correct / total) * 100

print("\n========== ENTITY ACCURACY ==========\n")

print(f"Whisper Accuracy: {whisper_accuracy:.2f}%")
print(f"Deepgram Accuracy: {deepgram_accuracy:.2f}%")

# -----------------------------
# PARTIAL MATCHES
# -----------------------------

whisper_partial = (
    (df["whisper_entity_correct"] == "Partial").sum()
)

deepgram_partial = (
    (df["deepgram_entity_correct"] == "Partial").sum()
)

print("\n========== PARTIAL MATCHES ==========\n")

print(f"Whisper Partial Matches: {whisper_partial}")
print(f"Deepgram Partial Matches: {deepgram_partial}")

# -----------------------------
# FAILURES
# -----------------------------

whisper_failures = (
    (df["whisper_entity_correct"] == "No").sum()
)

deepgram_failures = (
    (df["deepgram_entity_correct"] == "No").sum()
)

print("\n========== FAILURES ==========\n")

print(f"Whisper Failures: {whisper_failures}")
print(f"Deepgram Failures: {deepgram_failures}")

# -----------------------------
# VISUALIZATION
# -----------------------------

models = ["Whisper", "Deepgram"]
accuracies = [whisper_accuracy, deepgram_accuracy]

plt.figure(figsize=(6, 5))

plt.bar(models, accuracies)

plt.ylabel("Entity Accuracy (%)")
plt.title("ASR Locality Recognition Accuracy")

plt.ylim(0, 100)

plt.savefig("outputs/entity_accuracy_comparison.png")

print("\nChart saved:")
print("outputs/entity_accuracy_comparison.png")