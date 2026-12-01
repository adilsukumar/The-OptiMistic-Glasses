<p><picture><source media="(max-width: 600px)" srcset="assets/readme/hero-mobile.svg"/><img src="assets/readme/hero.svg" width="100%" alt="The OptiMistic Glasses: voice assistance and accessible communication. Concept artwork, not a product photo."/></picture></p>

<p align="center"><a href="#what-i-built">Overview</a> · <a href="#from-voice-and-sign-to-response">Workflow</a> · <a href="#current-and-roadmap">Capabilities</a> · <a href="#run-locally">Setup</a> · <a href="#privacy-and-scope">Privacy</a> · <a href="#explore-the-source">Source</a></p>

I’m building The OptiMistic Glasses as an open, modular wearable-computing project. The repository brings together a voice assistant for supported computer tasks and a separate Indian Sign Language (ISL) recognition experience, with Raspberry Pi hardware as one direction for the glasses.

<a id="what-i-built"></a>
## What I built

<img src="assets/readme/features.svg" width="100%" alt="Voice assistant, Windows desktop control and a 541-sign Indian Sign Language interpreter."/>

- **Voice assistant:** Talk to supported online language models or a local Ollama model; hear responses aloud.
- **Desktop actions:** Open apps and websites, dictate text, manage windows, switch apps, use common keyboard actions, adjust volume and control YouTube playback.
- **Speech options:** Use Vosk or faster-whisper with voice activity detection and noise filtering, plus supported local speech output engines.
- **Hands-free listening:** Use continuous listening or the “Hey Optimistic” wake-word mode; interrupt speech with stop phrases.
- **Audio and companion modes:** Route audio to Bluetooth headsets or glasses sinks; run on Raspberry Pi or connect to Windows through an authenticated companion.
- **ISL interpreter:** Recognize 541 signs, prioritize the nearest signer, build connected English and Hindi sentences, and speak finalized phrases.

<a id="from-voice-and-sign-to-response"></a>
## From voice and sign to response

The voice assistant listens on the selected microphone, interprets a request, then sends supported actions to the local computer or authenticated Windows companion. The ISL interpreter uses its own camera-to-recognition-to-speech path.

```text
Microphone → speech recognition → assistant → supported computer action / spoken reply
Camera     → hand tracking → ISL recognition → sentence builder → English/Hindi speech
```

The ISL sentence builder drafts while signs are recognized. A pause of about 1.8 seconds or hands lowered below the signing area ends a thought; separate signed thoughts become separate sentences. Palm-depth geometry prioritizes the nearest signer (threshold at least 0.08) and the seated signing area is extended to `0.20 ≤ y ≤ 0.82`.

| Sign sequence | Connected English | Hindi |
|---|---|---|
| `[I, HUNGRY, WANT, FOOD]` | “I am hungry and I want some food.” | मुझे भूख लगी है और खाना चाहिए। |
| `[WHERE, HOSPITAL]` | “Where is the nearest hospital?” | अस्पताल कहाँ है? |
| `[HELP, ME, PLEASE]` | “Please help me.” | कृपया मेरी मदद कीजिए। |
| `[DOCTOR, CALL, FAST]` | “Please call a doctor immediately!” | कृपया तुरंत डॉक्टर को बुलाएं! |
| `[WHAT, TIME, NOW]` | “What is the time right now?” | अभी क्या समय हुआ है? |

The project targets approximately 50 ms response latency with no added buffering. Actual recognition and speech quality depend on the camera, framing, lighting, hardware and runtime environment.

<a id="current-and-roadmap"></a>
## Current capabilities and roadmap

The repository also explores the wider glasses experience. These ideas are **not all implemented** in the current codebase.

- **Hands-free computer companion:** Expand natural voice control for everyday laptop tasks, apps, media and contextual help.
- **Gesture-to-computer controls:** Explore gestures for common laptop actions. Desktop gesture control is not currently wired up; the existing hand-tracking work belongs to the ISL interpreter.
- **First-person camera tools:** Capture photos and video from the wearer’s point of view, with ways to review or share them.
- **Calls, messages and media:** Bring calling, messaging, notifications, music and playback controls into a hands-free interface.
- **Sharing and streaming:** Explore live video sharing and livestreaming from a first-person camera.
- **Visual assistance and language support:** Ask questions about camera scenes; explore captions, conversation translation and translation of visible text.
- **Everyday assistance:** Add navigation, reminders and other glance-free, voice-led tools.
- **Affordable modular hardware:** Keep the design open to replaceable components and an accessible build. A complete bill of materials and verified total build cost have not been published.

The broader goal is a customizable wearable computer assistant at a lower build cost. Actual cost and feature coverage depend on the hardware configuration and software completed by the project.

The repository includes Raspberry Pi 4 and Raspberry Pi 5 deployment work for the ISL package, with USB or CSI camera support. The voice assistant also documents local Raspberry Pi operation, Bluetooth audio and a Windows companion mode. Microphone, camera, compute, power and audio choices vary by build; there is not yet one complete glasses hardware bill of materials.

<a id="run-locally"></a>
## Run locally

### Voice assistant

See the [voice assistant setup guide](features/voice-command/optimistic_voice/README.md) for Windows and Raspberry Pi setup, supported speech and language-model providers, and the authenticated Pi-to-Windows configuration.

From `features/voice-command/optimistic_voice`, the documented Windows setup is:

```powershell
.\scripts\setup_windows.ps1
..\.venv\Scripts\python.exe main.py
```

For text-only testing:

```powershell
..\.venv\Scripts\python.exe main.py --text-only
```

### ISL interpreter

Run either interface from the repository root:

| Interface | Command | What opens |
|---|---|---|
| Interactive web dashboard | `python server.py` | Open [http://localhost:8000](http://localhost:8000) for the video stream, sentence draft, transcript and searchable dictionary. |
| Desktop camera HUD | `python isl_app.py` or `.\run_isl.ps1` | Native camera HUD with sign tokens, sentence drafting and spoken output. |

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

The voice assistant can connect to online language-model providers when configured, or use a local Ollama model. Review the [voice assistant setup guide](features/voice-command/optimistic_voice/README.md) for provider and companion configuration. Do not commit API keys, passwords or private connection details.

The smart-glasses experience is a project direction, not a finished wearable product. Current repository code provides separate voice-assistant and ISL applications; some camera, calling, streaming, gesture-control and visual-assistance ideas remain roadmap items. Cost, hardware compatibility and recognition performance depend on the final build and usage conditions.

<a id="explore-the-source"></a>
## Explore the source

| Area | Source |
|---|---|
| Voice assistant guide | [features/voice-command/optimistic_voice/README.md](features/voice-command/optimistic_voice/README.md) |
| Assistant and voice commands | [assistant/](features/voice-command/optimistic_voice/assistant/) · [main.py](features/voice-command/optimistic_voice/main.py) |
| Desktop actions and Pi/Windows bridge | [automation/](features/voice-command/optimistic_voice/automation/) · [integration/](features/voice-command/optimistic_voice/integration/) |
| ISL vocabulary and recognition | [data/isl_master_vocabulary.json](data/isl_master_vocabulary.json) · [isl_recognition_engine.py](isl_recognition_engine.py) |
| Connected sentence synthesis | [isl_sentence_synthesizer.py](isl_sentence_synthesizer.py) |
| ISL speech and camera app | [isl_speech.py](isl_speech.py) · [isl_app.py](isl_app.py) |
| Web dashboard | [web/](web/) · [server.py](server.py) |
| Raspberry Pi ISL model and deployment | [deployment/](features/sign-language-interpreter/optimistic_isl/deployment/) |
| README artwork | [assets/readme/](assets/readme/) |

<details><summary><strong>Repository map</strong></summary>

```text
features/voice-command/               Voice assistant, audio, desktop actions and integrations
features/sign-language-interpreter/   ISL models, inference and Raspberry Pi deployment
automation/                            Desktop-control implementation
integration/                           Companion and service integrations
assets/readme/                         Responsive charcoal, pink and mint artwork
isl_app.py                             ISL desktop camera HUD
server.py                              ISL web dashboard server
```

</details>

<p><picture><source media="(max-width: 600px)" srcset="assets/readme/closing-mobile.svg"/><img src="assets/readme/closing.svg" width="100%" alt="The OptiMistic Glasses: Speak naturally. Connect clearly. Voice assistance and accessible communication."/></picture></p>

<p align="center"><a href="https://github.com/adilsukumar/The_OptiMistic_Glasses/issues">Discuss an improvement</a> · <a href="data/isl_master_vocabulary.json">Explore the ISL vocabulary</a> · <a href="https://www.adilsukumar.xyz/">Meet the builder</a></p>
