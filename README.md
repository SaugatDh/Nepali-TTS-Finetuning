# Nepali Text-to-Speech (TTS) Fine-tuning

## Overview
Fine-tuning Speech T5 and other TTS models for generating Nepali speech audio from text input.

## Contents

| File | Description |
|------|-------------|
| `tts_data_preparation.ipynb` | Data preparation for Nepali TTS training - processes audio and text pairs |
| `finetuning_Speech_T5.ipynb` | Fine-tuning Speech T5 model on Nepali datasets |
| `notebook_converter.py` | Utility to convert notebooks for training pipelines |

## Purpose

Generate natural-sounding Nepali speech from text for:
- Voice assistants
- Audiobooks
- Accessibility applications
- Language learning tools

## Data Format

TTS training requires:
- Audio files (wav format, 16kHz)
- Corresponding Nepali text transcriptions
- Metadata in CSV format (audio_path, transcription)

## Requirements

- transformers
- datasets
- soundfile
- pandas
- torchaudio

## Quick Start

```python
# Load Speech T5 for Nepali TTS
from transformers import SpeechT5ForTextToSpeech, SpeechT5Processor
processor = SpeechT5Processor.from_pretrained("microsoft/speecht5_tts")
model = SpeechT5ForTextToSpeech.from_pretrained("microsoft/speecht5_tts")
```
