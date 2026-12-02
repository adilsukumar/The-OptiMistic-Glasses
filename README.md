<p><picture><source media="(max-width: 600px)" srcset="assets/readme/hero-mobile.svg"/><img src="assets/readme/hero.svg" width="100%" alt="The OptiMistic Glasses: animated lenses scan while the voice waveform pulses."/></picture></p>

<p align="center"><a href="#what-i-built">Overview</a> · <a href="#from-voice-and-sign-to-response">Workflow</a> · <a href="#current-and-roadmap">Capabilities</a> · <a href="#run-locally">Setup</a> · <a href="#privacy-and-scope">Privacy</a> · <a href="#explore-the-source">Source</a></p>

The OptiMistic Glasses is an open, modular wearable-computing project. This repository contains two independently runnable software tracks: a voice assistant for supported computer tasks, and an Indian Sign Language (ISL) camera interpreter with a searchable vocabulary, sentence drafting, and speech output. Raspberry Pi support and the birdbath display are part of the hardware direction; the repository does not yet combine these pieces into a finished glasses product.

<a id="what-i-built"></a>
## What I built

<img src="assets/readme/features.svg" width="100%" alt="Voice assistant, desktop controls and an Indian Sign Language camera interpreter with a searchable vocabulary."/>

- **Voice assistant:** Ask general questions through configured Grok/xAI, Gemini, Groq, OpenAI, or local Ollama providers; provider availability depends on credentials, network access, and local setup.
- **Voice-controlled computer tasks:** Open supported apps and websites, type dictated text, manage windows, switch apps, use common keyboard and scrolling actions, adjust volume, and search or control YouTube. Some actions require confirmation.
- **Speech and audio:** Run Vosk or faster-whisper speech recognition with voice-activity and duplicate-command filtering. Speech output supports available local engines such as Windows SAPI, Piper, pyttsx3, and eSpeak NG.
- **Listening and display modes:** Use wake-word or continuous listening, interrupt spoken output with stop phrases, and show status on a local desktop HUD or the voice assistant's web HUD.
- **Pi and Windows integration:** Run the assistant locally on a supported computer or configure a Raspberry Pi to send an allow-listed set of commands to a Windows companion authenticated with HMAC-SHA256 and timestamp checks.
- **ISL dictionary and interpreter:** Browse and search 541 vocabulary entries across 18 categories. The live camera recognizer uses a smaller implemented set of trained greetings and landmark-based signs; it does not recognize all 541 dictionary entries.
- **ISL conversation tools:** Track the foreground signer, draft connected English and Hindi phrases, provide counting mode, and optionally speak completed output.

<a id="from-voice-and-sign-to-response"></a>
## From voice and sign to response

The voice assistant listens through the selected microphone, classifies a request, and routes it to supported local computer actions, a configured language model, or the authenticated Windows companion. The ISL experience is a separate camera-to-hand-tracking-to-sign-to-sentence path; its dictionary is broader than its live recognition model.

```text
Microphone → Vosk / faster-whisper → intent and command routing → local action, LLM reply, or authenticated Windows companion
Camera     → hand and foreground tracking → trained / landmark sign recognition → sentence builder → English/Hindi speech
```

The sentence builder keeps a live draft and finalizes a sentence after an approximately 1.8-second pause. The interpreter also has a separate counting mode. Foreground-hand selection and the signing-area heuristics help focus the camera interaction, but lighting, camera angle, signing speed, and distance affect results.

| Sign sequence | Connected English | Hindi |
|---|---|---|
| `[I, HUNGRY, WANT, FOOD]` | “I am hungry and I want some food.” | मुझे भूख लगी है और खाना चाहिए। |
| `[WHERE, HOSPITAL]` | “Where is the nearest hospital?” | अस्पताल कहाँ है? |
| `[HELP, ME, PLEASE]` | “Please help me.” | कृपया मेरी मदद कीजिए। |
| `[DOCTOR, CALL, FAST]` | “Please call a doctor immediately!” | कृपया तुरंत डॉक्टर को बुलाएं! |
| `[WHAT, TIME, NOW]` | “What is the time right now?” | अभी क्या समय हुआ है? |

The checked-in evaluation reports 91.49% accuracy on an independent 47-sequence test split for the 15-class INCLUDE subset used in that experiment. This is a small offline dataset result, not a guarantee of live performance or evidence that the full 541-entry vocabulary is recognized. Runtime latency and speech quality depend on the camera, framing, hardware, and environment.

<a id="current-and-roadmap"></a>
## Current capabilities and roadmap

The repository also explores a wider glasses experience. The items below are **roadmap ideas**, not features to assume are already implemented:

- **Hands-free computer companion:** Expand natural voice control for everyday laptop tasks, apps, media and contextual help.
- **Gesture-to-computer controls:** Explore gestures for common laptop actions. Desktop gesture control is not currently wired up; current hand tracking belongs to the ISL interpreter.
- **First-person camera tools:** Capture photos and video from the wearer’s point of view, with ways to review or share them.
- **Calls, messages and media:** Bring calling, messaging, notifications, music and playback controls into a hands-free interface.
- **Sharing and streaming:** Explore live video sharing and livestreaming from a first-person camera.
- **Visual assistance and language support:** Ask questions about camera scenes; explore captions, conversation translation and translation of visible text.
- **Everyday assistance:** Add navigation, reminders and other glance-free, voice-led tools.
- **Affordable modular hardware:** Keep the design open to replaceable components and an accessible build. A complete bill of materials and verified total build cost have not been published.

The broader goal is a customizable wearable computer assistant. A verified total build cost and a complete glasses bill of materials are not yet available; cost and feature coverage will depend on the selected hardware and future software work.

The ISL package includes a lightweight Raspberry Pi 4 / Pi 5 deployment bundle for USB or CSI cameras, while the voice assistant has a separate Raspberry Pi setup and Windows-companion mode. `HARDWARE_AND_OPTICS.md` documents a Raspberry Pi 3 Model B V1.2 and a specific TFT/birdbath assembly, including wiring and checks still pending on the physical device. These documents describe distinct project work; the hardware notes do not imply that every software component is already integrated with that display. Microphone, camera, compute, power, and audio choices vary by build.

<a id="run-locally"></a>
## Run locally

### Voice assistant

See the [voice assistant setup guide](features/voice-command/optimistic_voice/README.md) for Windows and Raspberry Pi setup, supported speech and language-model providers, and the authenticated Pi-to-Windows configuration.

From `features/voice-command/optimistic_voice`, the documented Windows setup is:

```powershell
.\scripts\setup_windows.ps1
.\.venv\Scripts\python.exe main.py
```

For text-only testing:

```powershell
.\.venv\Scripts\python.exe main.py --text-only
```

### ISL interpreter

Install the workstation dependencies first (the requirements include model-training packages as well as inference dependencies), then run either interface from the repository root:

```powershell
python -m pip install -r features/sign-language-interpreter/optimistic_isl/requirements.txt
```

| Interface | Command | What opens |
|---|---|---|
| Interactive web dashboard | `python server.py` | Open [http://localhost:8000](http://localhost:8000) for camera controls, recognition status, sentence drafts, transcript and searchable vocabulary. |
| Desktop camera app | `python isl_app.py` or `.\run_isl.ps1` | Local camera window with recognition modes, sign guide, sentence drafting and optional spoken output. |

You can also launch the desktop app with `run_isl.bat`.

<details><summary><strong>ISL desktop controls</strong></summary>

| Key | Action |
|:---:|---|
| `n` | Switch between Continuous Conversation and Counting modes |
| `s` | Replay or speak the conversation transcript |
| `c` | Clear the tracking buffer and transcript |
| `m` | Toggle camera mirror mode |
| `g` | Print the gesture guide in the terminal |
| `q` | Exit the application |

</details>

<a id="privacy-and-scope"></a>
## Privacy and scope

The voice assistant can send prompts to an online language-model provider when configured, or use a local Ollama model. Audio, camera frames, and commands are handled by the selected local app; online provider requests leave the device when you choose and configure such a provider. Review the [voice assistant setup guide](features/voice-command/optimistic_voice/README.md) for provider and companion configuration. Keep API keys, passwords, and shared authentication tokens out of source control.

The smart-glasses experience is a project direction, not a finished wearable product. Current code provides separate voice-assistant and ISL applications; camera capture for ISL is implemented, while first-person photo/video tools, calls, streaming, desktop gesture control, and visual scene assistance remain roadmap ideas. The 541-entry vocabulary is a reference/search database, not a promise of 541 live-recognized signs. Hardware compatibility and recognition performance depend on the final build and usage conditions.

<a id="explore-the-source"></a>
## Explore the source

| Area | Source |
|---|---|
| Voice assistant guide | [features/voice-command/optimistic_voice/README.md](features/voice-command/optimistic_voice/README.md) |
| Assistant and voice commands | [assistant/](features/voice-command/optimistic_voice/assistant/) · [main.py](features/voice-command/optimistic_voice/main.py) |
| Desktop actions and Pi/Windows bridge | [automation/](features/voice-command/optimistic_voice/automation/) · [integration/](features/voice-command/optimistic_voice/integration/) |
| ISL vocabulary (541 entries) and lookup | [data/isl_master_vocabulary.json](data/isl_master_vocabulary.json) · [isl_vocabulary_db.py](isl_vocabulary_db.py) |
| Live ISL recognition and foreground selection | [isl_recognition_engine.py](isl_recognition_engine.py) · [ISL inference package](features/sign-language-interpreter/optimistic_isl/inference/) |
| Connected English/Hindi sentence synthesis | [isl_sentence_synthesizer.py](isl_sentence_synthesizer.py) |
| ISL speech and camera app | [isl_speech.py](isl_speech.py) · [isl_app.py](isl_app.py) |
| Web dashboard | [web/](web/) · [server.py](server.py) |
| Dataset preparation, model training and evaluation | [ISL dataset tools](features/sign-language-interpreter/optimistic_isl/dataset/) · [models](features/sign-language-interpreter/optimistic_isl/models/) · [evaluation results](features/sign-language-interpreter/optimistic_isl/evaluation/) |
| Raspberry Pi ISL model and deployment | [deployment/](features/sign-language-interpreter/optimistic_isl/deployment/) · [hardware and optics notes](HARDWARE_AND_OPTICS.md) |
| README artwork | [assets/readme/](assets/readme/) |

<details><summary><strong>Repository map</strong></summary>

```text
features/voice-command/               Voice assistant, audio, command routing and computer actions
features/sign-language-interpreter/   ISL data pipeline, models, inference and Pi deployment
data/                                  Searchable 541-entry ISL vocabulary
web/                                   ISL camera control panel and browser dictionary
assets/readme/                         Responsive README illustrations and animations
isl_app.py                             ISL desktop camera application
server.py                              Local ISL camera and dictionary web server
HARDWARE_AND_OPTICS.md                 Pi 3 wiring, TFT display and birdbath optics reference
```

</details>

<p><picture><source media="(max-width: 600px)" srcset="assets/readme/closing-mobile.svg"/><img src="assets/readme/closing.svg" width="100%" alt="The OptiMistic Glasses: connected sign markers flow into a speech bubble and animated audio waveform."/></picture></p>

<p align="center"><a href="https://github.com/adilsukumar/The_OptiMistic_Glasses/issues">Discuss an improvement</a> · <a href="data/isl_master_vocabulary.json">Explore the ISL vocabulary</a> · <a href="https://www.adilsukumar.xyz/">Meet the builder</a></p>
