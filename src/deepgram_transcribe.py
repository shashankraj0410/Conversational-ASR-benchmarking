import requests
import pandas as pd
import os
import time

from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Securely load API key
DEEPGRAM_API_KEY = os.getenv("DEEPGRAM_API_KEY")

# Audio folder path
AUDIO_FOLDER = "data/audio"

# Store outputs
results = []

# Process each audio file
for file in os.listdir(AUDIO_FOLDER):

    if file.endswith(".mp4"):

        filepath = os.path.join(AUDIO_FOLDER, file)

        print(f"\nProcessing: {file}")

        # Read audio file
        with open(filepath, "rb") as audio:
            audio_data = audio.read()

        # Request headers
        headers = {
            "Authorization": f"Token {DEEPGRAM_API_KEY}",
            "Content-Type": "audio/mp4"
        }

        # Deepgram endpoint
        url = (
            "https://api.deepgram.com/v1/listen"
            "?model=nova-3"
            "&language=hi"
            "&smart_format=true"
        )

        # Measure latency
        start = time.time()

        response = requests.post(
            url,
            headers=headers,
            data=audio_data
        )

        latency = time.time() - start

        # Parse response
        result = response.json()

        # Handle successful transcription
        if "results" in result:

            transcript = (
                result["results"]["channels"][0]
                ["alternatives"][0]["transcript"]
            )

        # Handle API failures gracefully
        else:

            print(f"Error processing {file}")
            print(result)

            transcript = "ERROR"

        # Store results
        results.append({
            "filename": file,
            "deepgram_prediction": transcript,
            "latency_sec": round(latency, 2)
        })

        print(f"Done: {file}")

# Convert to DataFrame
df = pd.DataFrame(results)

# Create outputs folder if missing
os.makedirs("outputs", exist_ok=True)

# Save CSV
output_path = "outputs/deepgram_predictions.csv"

df.to_csv(output_path, index=False)

print("\n==============================")
print("Deepgram Benchmark Completed")
print("==============================")

print(f"\nSaved to: {output_path}")

print("\nSample Output:\n")
print(df.head())