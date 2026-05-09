from faster_whisper import WhisperModel
import pandas as pd
import os
import time

AUDIO_FOLDER = "data/audio"

print("Loading Whisper model...")

# CPU-friendly setup
model = WhisperModel(
    "small",
    device="cpu",
    compute_type="int8"
)

print("Model loaded.\n")

results = []

for file in os.listdir(AUDIO_FOLDER):

    if file.endswith(".mp4"):

        filepath = os.path.join(AUDIO_FOLDER, file)

        print(f"Processing: {file}")

        start = time.time()

        segments, info = model.transcribe(
           filepath,
           language="hi",
           beam_size=5, 
            
        )

        transcript = " ".join([seg.text for seg in segments])

        latency = time.time() - start

        results.append({
            "filename": file,
            "whisper_transcript": transcript.strip(),
            "latency_sec": round(latency, 2)
        })

        print(f"Done: {file}\n")

# Save outputs
df = pd.DataFrame(results)

os.makedirs("outputs", exist_ok=True)

output_path = "outputs/transcripts.csv"

df.to_csv(output_path, index=False)

print("Transcription completed.")
print(f"Saved to: {output_path}")

print("\nSample Output:")
print(df.head())