<p><picture><source media="(max-width: 600px)" srcset="assets/readme/hero-mobile.svg"/><img src="assets/readme/hero.svg" width="100%" alt="The OptiMistic Glasses. Indian Sign Language, connected sentences and spoken English or Hindi."/></picture></p>

<p align="center"><a href="#what-i-built">Overview</a> · <a href="#run-locally">Run locally</a> · <a href="#how-it-works">How it works</a> · <a href="#example-sentence-patterns">Examples</a> · <a href="#explore-the-source">Source</a></p>

I built The OptiMistic Glasses as an assistive AI project for Indian Sign Language (ISL). It recognizes a broad sign vocabulary, follows the foreground signer, connects sign sequences into natural English and Hindi sentences, and speaks the result aloud.

<a id="what-i-built"></a>

## <img src="assets/readme/icon-glasses.svg" width="30" height="30" alt=""/> What I built

<p><picture><source media="(max-width: 600px)" srcset="assets/readme/features-mobile.svg"/><img src="assets/readme/features.svg" width="100%" alt="A 541-sign ISL dictionary, connected sentence drafting, and foreground signer tracking with spoken output."/></picture></p>

- **541-sign ISL dictionary:** a searchable vocabulary drawn from ISLRTC curriculum material and the AI4Bharat/Microsoft Research INCLUDE dataset.
- **Connected sentences:** sequence recognized signs into fluent English and Hindi phrasing instead of speaking each token separately.
- **Live sentence drafting:** show words as they accumulate, and finalize a thought after a pause or when the signer lowers their hands.
- **Foreground signer priority:** favor the nearest signer and filter background movement from people farther away.
- **Spoken output:** read finalized sentences aloud using Windows SAPI or System.Speech.

## <img src="assets/readme/icon-terminal.svg" width="30" height="30" alt=""/> Run locally

<p><picture><source media="(max-width: 600px)" srcset="assets/readme/environment-mobile.svg"/><img src="assets/readme/environment.svg" width="100%" alt="Run the OptiMistic ISL translator from PowerShell with python isl_app.py."/></picture></p>

Start either interface from the project root:

| Interface | Launch command | What opens |
|---|---|---|
| **Interactive web dashboard** | `python server.py` | Open [http://localhost:8000](http://localhost:8000) for the live video stream, sentence draft, transcript and searchable sign dictionary. |
| **Desktop camera HUD** | `python isl_app.py` or `.un_isl.ps1` | Open the native OpenCV camera HUD with live sign tokens, sentence drafting and spoken output. |

You can also launch the desktop app with `run_isl.bat`.

### Desktop controls

| Key | Action |
|:---:|---|
| `n` | Switch between Continuous Conversation and Counting modes |
| `s` | Replay or speak the conversation transcript |
| `c` | Clear the tracking buffer and transcript |
| `m` | Toggle camera mirror mode |
| `g` | Print the complete gesture guide in the terminal |
| `q` | Exit the application |

<a id="how-it-works"></a>

## <img src="assets/readme/icon-hand.svg" width="30" height="30" alt=""/> How it works

<p><picture><source media="(max-width: 600px)" srcset="assets/readme/workflow-mobile.svg"/><img src="assets/readme/workflow.svg" width="100%" alt="Webcam input flows through foreground hand tracking, ISL recognition and sentence synthesis to spoken English or Hindi."/></picture></p>

The camera stream is analyzed by the foreground hand tracker and the multi-tier ISL recognition engine. Recognized signs enter the sentence builder; a natural pause or lowered hands marks the end of a thought. The grammar synthesizer connects the signs into a sentence, then Windows text-to-speech reads it aloud.

<a id="example-sentence-patterns"></a>

<details>
<summary><strong>Example sentence patterns</strong></summary>

The sentence builder uses sign sequences and conversation context to create a natural phrase. These examples describe intended outputs; wording can depend on the recognized signs and synthesis rules.

| Sign sequence | Connected English | Hindi |
|---|---|---|
| `[I, HUNGRY, WANT, FOOD]` | “I am hungry and I want some food.” | मुझे भूख लगी है और खाना चाहिए। |
| `[WHERE, HOSPITAL]` | “Where is the nearest hospital?” | अस्पताल कहाँ है? |
| `[HELP, ME, PLEASE]` | “Please help me.” | कृपया मेरी मदद कीजिए। |
| `[DOCTOR, CALL, FAST]` | “Please call a doctor immediately!” | कृपया तुरंत डॉक्टर को बुलाएं! |
| `[WHAT, TIME, NOW]` | “What is the time right now?” | अभी क्या समय हुआ है? |
| `[WHERE, WASHROOM]` | “Where is the washroom?” | शौचालय कहाँ है? |
| `[THANK_YOU, VERY_MUCH]` | “Thank you very much.” | बहुत-बहुत धन्यवाद। |
| `[TODAY, I, GO, HOME]` | “Today I am going home.” | आज मैं घर जा रहा हूँ। |

</details>

<a id="explore-the-source"></a>

## <img src="assets/readme/icon-code.svg" width="30" height="30" alt=""/> Explore the source

| Area | Source |
|---|---|
| Master ISL vocabulary | [data/isl_master_vocabulary.json](data/isl_master_vocabulary.json) · [isl_vocabulary_db.py](isl_vocabulary_db.py) |
| Foreground hand tracking and recognition | [isl_recognition_engine.py](isl_recognition_engine.py) · [features/sign-language-interpreter/optimistic_isl/inference/hand_detector.py](features/sign-language-interpreter/optimistic_isl/inference/hand_detector.py) |
| Connected sentence synthesis | [isl_sentence_synthesizer.py](isl_sentence_synthesizer.py) |
| Windows speech output | [isl_speech.py](isl_speech.py) |
| Desktop camera application | [isl_app.py](isl_app.py) |
| Web dashboard and local server | [web/](web/) · [server.py](server.py) |
| Raspberry Pi model and deployment files | [features/sign-language-interpreter/optimistic_isl/deployment/](features/sign-language-interpreter/optimistic_isl/deployment/) |
| README illustrations | [assets/readme/](assets/readme/) |

### Repository map

```text
data/                                  ISL vocabulary data
features/sign-language-interpreter/    Model, inference and Raspberry Pi deployment
features/voice-command/               Voice assistant feature package
assets/readme/                         Responsive charcoal, pink and cyan README artwork
isl_vocabulary_db.py                   Vocabulary lookup
isl_recognition_engine.py              Foreground tracking and sign recognition
isl_sentence_synthesizer.py            Connected sentence builder
isl_speech.py                          Windows speech output
isl_app.py                             Desktop camera HUD
server.py                              Local web dashboard server
web/                                   Browser dashboard
```

<p><picture><source media="(max-width: 600px)" srcset="assets/readme/closing-mobile.svg"/><img src="assets/readme/closing.svg" width="100%" alt="Communication should be within reach. Computer vision, speech and wearable computing."/></picture></p>

<p align="center"><a href="https://github.com/adilsukumar/The_OptiMistic_Glasses/issues">Discuss an improvement</a> · <a href="https://www.adilsukumar.xyz/">Meet the builder</a></p>
