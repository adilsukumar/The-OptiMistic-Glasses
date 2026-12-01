<p><picture><source media="(max-width: 600px)" srcset="assets/readme/hero-mobile.svg"/><img src="assets/readme/hero.svg" width="100%" alt="The OptiMistic Glasses: voice-first computer assistance and accessible Indian Sign Language. Concept artwork, not a product photo."/></picture></p>

<p align="center"><a href="#what-i-built">Overview</a> · <a href="#working-today">Working today</a> · <a href="#from-voice-and-sign-to-action">How it works</a> · <a href="#product-vision">Roadmap</a> · <a href="#get-started">Setup</a> · <a href="#explore-the-source">Source</a></p>

The OptiMistic Glasses is an open, modular smart-glasses project exploring a more natural way to interact with a computer. Its goal is to bring voice assistance, hands-free computer control, useful camera and audio tools, and accessible communication together in a wearable system—with Raspberry Pi and other hardware components in the mix.

The repository includes a voice assistant that understands spoken requests and controls supported parts of a Windows desktop, plus a separate Indian Sign Language (ISL) recognition experience. The broader glasses experience is still evolving; planned ideas are marked below so what works today stays clear.

<a id="what-i-built"></a>
## What I built

<picture><source media="(max-width: 600px)" srcset="assets/readme/features-mobile.svg"/><img src="assets/readme/features.svg" width="100%" alt="Voice-driven laptop control, a modular smart-glasses platform and an Indian Sign Language interpreter."/></picture>

<a id="working-today"></a>
### Working today

- **Voice-controlled desktop actions:** Open applications and websites, type dictated text, manage windows, switch apps, navigate common keyboard actions, adjust volume and control YouTube playback.
- **Conversational voice assistant:** Connect to supported online language models or run a local Ollama model; ask questions and have responses spoken aloud.
- **Offline-capable speech:** Use Vosk or faster-whisper for speech recognition, with VAD and noise filtering; choose from supported local speech output engines.
- **Hands-free listening:** Run continuously or enable the “Hey Optimistic” wake-word mode. Interrupt spoken responses with stop phrases.
- **Glasses and Bluetooth audio routing:** Detect and route audio to available Bluetooth headsets and glasses audio sinks.
- **Raspberry Pi and Windows modes:** Run the assistant locally on a Pi, or use an authenticated Pi-to-Windows companion connection for desktop actions.
- **ISL recognition experience:** Recognize a 541-sign vocabulary, track the nearest signer, draft connected English and Hindi sentences, and speak finalized sentences aloud.

<a id="from-voice-and-sign-to-action"></a>
## From voice and sign to action

<picture><source media="(max-width: 600px)" srcset="assets/readme/workflow-mobile.svg"/><img src="assets/readme/workflow.svg" width="100%" alt="Voice requests can drive the current assistant and supported desktop actions; an independent camera path powers ISL recognition; wearable capture and gestures are roadmap ideas."/></picture>

The voice assistant listens on the selected microphone, interprets a request, and sends supported actions to the local computer or to an authenticated Windows companion. The ISL application follows its own camera-to-recognition-to-speech path. Future wearable tools—such as first-person capture and gesture shortcuts—can build on glasses hardware as those features are developed.

<a id="product-vision"></a>
## Product vision and roadmap

These are directions for the wearable experience; they are not all implemented in the current codebase.

- **Hands-free computer companion:** Give the assistant a natural voice interface for everyday laptop tasks, app and media control, and contextual help.
- **Gesture-to-computer controls:** Explore hand gestures for common laptop actions. Gesture-based desktop control is not currently wired up; the existing hand-tracking work belongs to the ISL interpreter.
- **First-person camera tools:** Capture photos and video from the wearer’s point of view, with convenient ways to review or share them.
- **Calls, messages, and media:** Bring calling, messaging, notifications, music, and playback controls into a hands-free interface.
- **Sharing and streaming:** Explore live video sharing and livestreaming from a first-person camera.
- **Visual assistance:** Ask questions about what the camera sees, identify useful details, and get spoken answers.
- **Live language support:** Explore conversation translation, captions, and translation of visible text.
- **Everyday assistance:** Add navigation, reminders, and other glance-free, voice-led tools.
- **Affordable, modular hardware:** Keep the design open to practical, replaceable components and an accessible build. A complete bill of materials and verified total build cost have not been published yet.

The broader goal is a capable, customizable wearable computer assistant at a lower build cost. Actual cost and feature coverage depend on the hardware configuration and the software completed by the project.

## Hardware direction

The repository includes deployment work for **Raspberry Pi 4 and Raspberry Pi 5** in the ISL package, with support for a USB or CSI camera. The voice assistant also documents local Raspberry Pi operation, Bluetooth audio and a Windows companion mode. Microphone, camera, compute, power and audio choices can vary by build; this repository does not yet define one complete glasses hardware bill of materials.

<a id="get-started"></a>
## Get started

### Voice assistant

See the [voice assistant setup guide](features/voice-command/optimistic_voice/README.md) for Windows and Raspberry Pi setup, supported speech and language-model providers, and the authenticated Pi-to-Windows configuration.

From the `features/voice-command/optimistic_voice` directory, the documented Windows setup is:

```powershell
.\scripts\setup_windows.ps1
..\.venv\Scripts\python.exe main.py
```

For text-only testing:

```powershell
..\.venv\Scripts\python.exe main.py --text-only
```

### ISL interpreter

Run either interface from the project root:

| Interface | Launch command | What opens |
|---|---|---|
| **Interactive web dashboard** | `python server.py` | Open [http://localhost:8000](http://localhost:8000) for the video stream, sentence draft, transcript and searchable sign dictionary. |
| **Desktop camera HUD** | `python isl_app.py` or `.\run_isl.ps1` | Native camera HUD with sign tokens, sentence drafting and spoken output. |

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

<a id="isl-sentence-examples"></a>
## ISL sentence examples

The sentence builder uses sign sequences and conversation context to create a natural phrase. Wording can depend on recognized signs and synthesis rules.

| Sign sequence | Connected English | Hindi |
|---|---|---|
| `[I, HUNGRY, WANT, FOOD]` | “I am hungry and I want some food.” | मुझे भूख लगी है और खाना चाहिए। |
| `[WHERE, HOSPITAL]` | “Where is the nearest hospital?” | अस्पताल कहाँ है? |
| `[HELP, ME, PLEASE]` | “Please help me.” | कृपया मेरी मदद कीजिए। |
| `[DOCTOR, CALL, FAST]` | “Please call a doctor immediately!” | कृपया तुरंत डॉक्टर को बुलाएं! |
| `[WHAT, TIME, NOW]` | “What is the time right now?” | अभी क्या समय हुआ है? |

<a id="explore-the-source"></a>
## Explore the source

| Area | Source |
|---|---|
| Voice assistant guide | [features/voice-command/optimistic_voice/README.md](features/voice-command/optimistic_voice/README.md) |
| Voice commands and assistant | [assistant/](features/voice-command/optimistic_voice/assistant/) · [main.py](features/voice-command/optimistic_voice/main.py) |
| Desktop actions and Pi/Windows bridge | [automation/](features/voice-command/optimistic_voice/automation/) · [integration/](features/voice-command/optimistic_voice/integration/) |
| ISL vocabulary and recognition | [data/isl_master_vocabulary.json](data/isl_master_vocabulary.json) · [isl_recognition_engine.py](isl_recognition_engine.py) |
| Connected sentence synthesis | [isl_sentence_synthesizer.py](isl_sentence_synthesizer.py) |
| ISL speech and camera app | [isl_speech.py](isl_speech.py) · [isl_app.py](isl_app.py) |
| Web dashboard | [web/](web/) · [server.py](server.py) |
| Raspberry Pi ISL model and deployment | [deployment/](features/sign-language-interpreter/optimistic_isl/deployment/) |
| Responsive README artwork | [assets/readme/](assets/readme/) |

<details><summary><strong>Repository map</strong></summary>

```text
features/voice-command/               Voice assistant, audio, desktop actions and integrations
features/sign-language-interpreter/   ISL models, inference and Raspberry Pi deployment
automation/                            Desktop-control implementation
integration/                           Companion and service integrations
assets/readme/                         Responsive charcoal, pink and cyan illustrations
isl_app.py                             ISL desktop camera HUD
server.py                              ISL web dashboard server
```

</details>

<picture><source media="(max-width: 600px)" srcset="assets/readme/closing-mobile.svg"/><img src="assets/readme/closing.svg" width="100%" alt="A wearable assistant exploring voice, computer control, hardware and accessible communication."/></picture>

<p align="center"><a href="https://github.com/adilsukumar/The_OptiMistic_Glasses/issues">Discuss an improvement</a> · <a href="https://www.adilsukumar.xyz/">Meet the builder</a></p>
