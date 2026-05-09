import pandas as pd
from jiwer import wer, cer
from rapidfuzz import fuzz

# Load evaluation dataset
df = pd.read_csv("evaluation.csv")

results = []

for _, row in df.iterrows():

    ground_truth = str(row["ground_truth"])
    locality = str(row["locality"])

    whisper_pred = str(row["whisper_prediction"])
    deepgram_pred = str(row["deepgram_prediction"])

    # -----------------------------
    # Whisper Metrics
    # -----------------------------
    whisper_wer = wer(ground_truth, whisper_pred)
    whisper_cer = cer(ground_truth, whisper_pred)

    whisper_locality_score = fuzz.partial_ratio(
        locality.lower(),
        whisper_pred.lower()
    )

    whisper_locality_correct = (
        whisper_locality_score >= 70
    )

    # -----------------------------
    # Deepgram Metrics
    # -----------------------------
    deepgram_wer = wer(ground_truth, deepgram_pred)
    deepgram_cer = cer(ground_truth, deepgram_pred)

    deepgram_locality_score = fuzz.partial_ratio(
        locality.lower(),
        deepgram_pred.lower()
    )

    deepgram_locality_correct = (
        deepgram_locality_score >= 70
    )

    results.append({

        "filename": row["filename"],

        # Whisper
        "whisper_wer": round(whisper_wer, 2),
        "whisper_cer": round(whisper_cer, 2),
        "whisper_locality_score": whisper_locality_score,
        "whisper_locality_correct": whisper_locality_correct,

        # Deepgram
        "deepgram_wer": round(deepgram_wer, 2),
        "deepgram_cer": round(deepgram_cer, 2),
        "deepgram_locality_score": deepgram_locality_score,
        "deepgram_locality_correct": deepgram_locality_correct
    })

results_df = pd.DataFrame(results)

results_df.to_csv("outputs/evaluation_results.csv", index=False)

print(results_df.head())

print("\n========== SUMMARY ==========\n")

print("Whisper Avg WER:",
      round(results_df["whisper_wer"].mean(), 2))

print("Deepgram Avg WER:",
      round(results_df["deepgram_wer"].mean(), 2))

print()

print("Whisper Locality Accuracy:",
      round(
          results_df["whisper_locality_correct"].mean() * 100,
          2
      ),
      "%")

print("Deepgram Locality Accuracy:",
      round(
          results_df["deepgram_locality_correct"].mean() * 100,
          2
      ),
      "%")