# ASR Shootout: Benchmarking Whisper vs Deepgram on Conversational Bengaluru Speech

## Overview

This project benchmarks Automatic Speech Recognition (ASR) systems on realistic multilingual conversational audio containing Bengaluru locality names.

The benchmark focuses on evaluating how well modern ASR systems handle:

* Hinglish conversational speech
* Bengaluru locality recognition
* Noisy phone-quality audio
* Code-switched multilingual speech
* Real-world conversational variability

The project compares:

1. Whisper (Open Source ASR)
2. Deepgram Nova-3 API

Instead of using artificially clean datasets, this project intentionally uses naturally recorded conversational speech samples to better simulate real-world telephony conditions.

---

# Problem Statement

Traditional ASR systems often perform well on:

* clean speech
* scripted datasets
* single-language recordings

However, real-world Indian conversational speech introduces several challenges:

* multilingual code-switching
* locality names
* transliterated speech
* phone-quality compression
* noisy environments
* informal pronunciation

This project evaluates how robust ASR systems remain under these realistic conditions.

---

# Objectives

The main objectives of this benchmark are:

* Compare Whisper and Deepgram on conversational Indian speech
* Evaluate locality recognition accuracy
* Analyze multilingual ASR robustness
* Study entity-level preservation
* Measure transcription failures and degradation
* Identify limitations of traditional WER evaluation

---

# Dataset

## Dataset Description

A custom conversational Bengaluru locality dataset was created consisting of 20 short audio clips.

Each clip contains:

* natural conversational speech
* Bengaluru locality mentions
* Hinglish communication patterns
* phone-quality recordings

Examples:

* "Main KR Puram se aa raha hoon"
* "Can we catch up in Silk Board"
* "Meri PG HSR Layout mein hai"

---

## Dataset Characteristics

| Property      | Description                 |
| ------------- | --------------------------- |
| Total Samples | 20                          |
| Audio Type    | Conversational Speech       |
| Language      | Hinglish                    |
| Audio Quality | Phone-quality               |
| Environment   | Real-world noisy conditions |
| Domain        | Bengaluru localities        |

---

# Project Structure

```text
Vahan/
│
├── data/
│   └── audio/
│
├── outputs/
│   ├── transcripts_whisper.csv
│   ├── deepgram_predictions.csv
│   ├── evaluation_results.csv
│   └── entity_accuracy_comparison.png
│
├── src/
│   ├── transcribe.py
│   ├── deepgram_transcribe.py
│   ├── evaluate.py
│   └── analysis.py
│
├── evaluation.csv
├── metadata.csv
└── README.md
```

---

# Technologies Used

| Technology     | Purpose                 |
| -------------- | ----------------------- |
| Python         | Core development        |
| Faster-Whisper | Whisper inference       |
| Deepgram API   | Cloud ASR benchmarking  |
| Pandas         | Data analysis           |
| JiWER          | WER/CER evaluation      |
| RapidFuzz      | Fuzzy locality matching |
| Matplotlib     | Visualization           |
| FFmpeg         | Audio processing        |

---

# ASR Systems Evaluated

## 1. Whisper

Model Used:

* Whisper Small
* CPU Inference
* Faster-Whisper backend

Configuration:

```python
model = WhisperModel(
    "small",
    device="cpu",
    compute_type="int8"
)
```

---

## 2. Deepgram

Model Used:

* Deepgram Nova-3

Configuration:

* Hindi language hint
* Smart formatting enabled
* REST API integration

---

# Evaluation Metrics

The benchmark evaluates models using multiple evaluation strategies.

---

## 1. Word Error Rate (WER)

Measures word-level transcription errors.

Limitations discovered:

* unreliable for multilingual transliteration
* weak for locality preservation evaluation

---

## 2. Character Error Rate (CER)

Measures character-level transcription differences.

Useful for:

* transliterated entities
* phonetic locality variations

---

## 3. Entity Recognition Accuracy

The most important metric in this project.

Evaluates whether the Bengaluru locality was preserved successfully.

Manual evaluation labels:

* Yes
* Partial
* No

---

# Key Findings

## Final Entity Accuracy

| Model    | Entity Accuracy |
| -------- | --------------- |
| Whisper  | 25%             |
| Deepgram | 55%             |

---

## Failure Analysis

### Whisper Observations

Whisper frequently:

* generated incorrect scripts
* failed multilingual decoding
* fragmented locality names
* struggled with noisy conversational speech

Examples:

| Ground Truth        | Whisper Output   |
| ------------------- | ---------------- |
| Koramangala         | Thai script      |
| Electronic City     | Arabic script    |
| KR Puram            | kyaar pura       |
| Rajarajeshwarinagar | fragmented badly |

---

### Deepgram Observations

Deepgram demonstrated:

* stronger conversational robustness
* better phonetic preservation
* improved locality recognition
* more stable multilingual decoding

Examples:

| Ground Truth | Deepgram Output |
| ------------ | --------------- |
| Whitefield   | Whitefield      |
| Koramangala  | कोरमंगला        |
| Yeshwanthpur | यशवंतपुर        |
| Indiranagar  | इंदिरा नगर      |

---

# Important Research Insight

This benchmark revealed that:

> Traditional text similarity metrics such as WER become insufficient for multilingual conversational ASR evaluation.

Entity-level semantic preservation provided significantly more meaningful evaluation than raw transcription similarity.

---

# Challenges Faced

* multilingual transliteration mismatch
* noisy conversational recordings
* ASR script instability
* entity fragmentation
* API response inconsistencies
* locality evaluation complexity

---

# Future Improvements

Potential future enhancements:

* Larger conversational dataset
* Additional ASR systems
* Kannada language evaluation
* Real-time streaming ASR
* Confidence-score benchmarking
* Speaker-wise analysis
* Noise-condition benchmarking

---

# How To Run The Project

## 1. Create Virtual Environment

```bash
py -3.11 -m venv venv
```

---

## 2. Activate Environment

### Windows

```bash
venv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
pip install faster-whisper pandas jiwer rapidfuzz matplotlib requests
```

---

## 4. Install FFmpeg

Download FFmpeg and add it to system PATH.

---

## 5. Run Whisper Benchmark

```bash
python src/transcribe.py
```

---

## 6. Run Deepgram Benchmark

```bash
python src/deepgram_transcribe.py
```

---

## 7. Run Evaluation

```bash
python src/evaluate.py
```

---

## 8. Run Analysis

```bash
python src/analysis.py
```

---

# Output Files

| File                           | Description                 |
| ------------------------------ | --------------------------- |
| transcripts_whisper.csv        | Whisper predictions         |
| deepgram_predictions.csv       | Deepgram predictions        |
| evaluation.csv                 | Combined benchmark dataset  |
| evaluation_results.csv         | Computed evaluation metrics |
| entity_accuracy_comparison.png | Final visualization         |

---

# Conclusion

This project demonstrates that:

* conversational multilingual ASR remains challenging
* locality recognition is significantly harder than generic transcription
* entity-level evaluation is critical for real-world Indian ASR systems
* Deepgram significantly outperformed Whisper on conversational Bengaluru locality recognition

The benchmark also highlights the importance of:

* realistic datasets
* conversational robustness
* multilingual evaluation strategies
* semantic entity preservation

---


