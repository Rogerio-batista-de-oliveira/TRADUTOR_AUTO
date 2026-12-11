# AI Voice Translator | Applied Generative AI

**Python · Flask · OpenAI Whisper · Google Gemini · FFmpeg · gTTS**

A browser-based voice translation application demonstrating an end-to-end speech processing pipeline, local speech recognition and cloud AI integration.

[Verified offline CI run — 5 tests passed](https://github.com/Rogerio-batista-de-oliveira/TRADUTOR_AUTO/actions/runs/48883824239)

> Portfolio improvements are currently proposed in a separate branch. Live model integration and browser playback still require validation.

## Features

- Browser microphone capture using MediaRecorder and asynchronous Fetch requests.
- Local Whisper Small speech recognition with automatic language detection.
- Gemini translation into Spanish, English, French or German.
- Speech synthesis using gTTS.
- Per-request temporary audio directories and in-memory MP3 responses.
- Request validation, conversion timeout and sanitized error responses.

## Architecture

```mermaid
flowchart TD
    A[Browser microphone] --> B[Flask POST /traduzir]
    B --> C[Validate input]
    C --> D[FFmpeg normalization]
    D --> E[Local Whisper ASR]
    E --> F[Google Gemini translation]
    F --> G[gTTS speech synthesis]
    G --> H[JSON text and audio data URI]
    H --> I[Browser playback]
```

## Getting started

Prerequisites: Python 3.12 (offline CI environment), FFmpeg available on PATH, internet access for model downloads and external services, and a Gemini API key. Full dependency installation has not yet been verified on this Python version.

```bash
git clone https://github.com/Rogerio-batista-de-oliveira/TRADUTOR_AUTO.git
cd TRADUTOR_AUTO
git checkout portfolio/translator-improvements
python -m venv .venv
# Activate the virtual environment for your operating system
python -m pip install -r requirements.txt
```

Set GEMINI_API_KEY in your shell; optionally configure GEMINI_MODEL. See .env.example (not automatically loaded). Never commit API keys.

```bash
python app.py
```

Open http://127.0.0.1:5000, allow microphone access, select a target language and record a short sentence.

## Testing

```bash
python -m pip install Flask==3.1.3
python -m unittest discover -s tests -v
```

Five offline tests validate request handling and a mocked translation pipeline. They do not download Whisper or call Gemini or gTTS. GitHub Actions runs them on pushes and pull requests.

## API contract

POST /traduzir accepts JSON with audio (Base64 audio data URI) and idioma (Espanhol, Inglês, Francês or Alemão). Successful responses contain original, traduzido and audio_url (an audio data URI or null for silence). Invalid requests return a JSON error.

## Privacy and limitations

Local recordings are processed in isolated temporary directories and removed after transcription. Text is sent to Gemini and gTTS, so the application is not fully local. Avoid sensitive speech. Authentication, quotas, resource controls and end-to-end testing are required before public deployment. The conversion stage limits output to 120 seconds; this is not a complete resource-control strategy.

## Demo script

1. Open the local interface and choose English.
2. Record a non-sensitive sentence in Portuguese or Spanish.
3. Inspect the original transcript and translated text.
4. Play the generated audio.
5. Review the automated test results.

This is a proposed manual demonstration, not a recorded or verified live demo.

## Resumen en castellano

Aplicación web de traducción de voz que integra reconocimiento de habla mediante Whisper, traducción con modelos de lenguaje Gemini y síntesis de voz con gTTS. El backend Flask normaliza audio mediante FFmpeg, valida solicitudes y devuelve texto y audio al navegador. Incluye cinco pruebas automatizadas sin llamadas externas, verificadas mediante GitHub Actions.

## Resumo em português

Tradutor de voz com interface web inspirada no Android, reconhecimento de fala local, tradução por Gemini e síntese de voz. O projeto demonstra integração de IA, processamento de áudio e desenvolvimento backend em Python.

**Portfolio:** [Rogerio Batista de Oliveira](https://github.com/Rogerio-batista-de-oliveira)
