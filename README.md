# Humanoid Selfie Taker

## 🤖 Abstract

This repository implements a socially adaptive behavior architecture for the Pepper humanoid robot. The robot autonomously explores its environment, approaches people, and invites them to take a selfie. Crucially, the robot adapts its gestures and interaction style based on a configurable personality profile, either introvert or extrovert, modulating its expressiveness, movement amplitude, and social engagement throughout the routine. The system integrates face detection, speech recognition, sonar-based obstacle avoidance, and GoPro-based framing calibration to orchestrate a complete human-robot interaction.

This work was developed as part of the [socSMCs](https://socsmcs.eu/) EU-funded project and contributed to the publication:

Vouloutsi, V., Chesson, A., Blancas, M., Guerrero, O., & Verschure, P. F. (2020, July). **The use of social sensorimotor contingencies in humanoid robots**. In Conference on Biomimetic and Biohybrid Systems (pp. 378-389). [https://link.springer.com/chapter/10.1007/978-3-030-64313-3_36](https://link.springer.com/chapter/10.1007/978-3-030-64313-3_36)

---

## 🧠 Architecture

The system is built around an event-driven loop running on Pepper's NAOqi framework. The robot reacts to engagement zone triggers, face detection events, and speech recognition callbacks to progress through the interaction routine. All behavior parameters including personality mode, sensor thresholds, and voice messages are configurable via `config.ini`.

### 🧩 Components

- **`selfie.py`**
  Main entry point. Implements the full interaction architecture including engagement zone monitoring, face detection callbacks, speech recognition, GoPro framing calibration, sonar obstacle avoidance, and personality-driven behavior switching.

- **`Gestures.py`**
  Library of motor sequences exported from Choreographe. Each function drives Pepper's joints through timed angle interpolation to produce expressive gestures. Key gestures implement introvert and extrovert variants: the extrovert personality produces wider, more energetic movements while the introvert personality produces subtler, more contained ones.

- **`config.ini`**
  Configuration file controlling all runtime parameters: robot IP, personality mode, sensor thresholds, GoPro framing limits, and all voice messages.

### 🔄 Interaction Flow

```
Robot explores environment autonomously
          ↓
Person enters engagement zone
          ↓
Face detected → Introduction gesture (personality-dependent)
          ↓
"Would you like to take a selfie with me?"
          ↓
Speech recognition: Yes / No / Ready
          ↓
Yes → Gather people (personality-dependent) → Sonar check
    → GoPro framing calibration → Countdown → Picture taken
No  → Rejection message → Turn around → Resume exploration
          ↓
Thank you bow (personality-dependent) → Reset
```

---

## ⚙️ Installation

> ⚠️ This code requires **Python 2.7** and **NAOqi SDK 2.5**. It is not compatible with NAOqi 2.9 or newer, and the SDK cannot be installed via pip.

### ✅ Requirements

- Python 2.7
- NAOqi Python SDK 2.5 — download from [SoftBank Robotics](https://www.softbankrobotics.com/emea/en/support/pepper-naoqi-2-9/downloads-softwares)
- `pyliblo` — OSC communication library for GoPro integration
- Pepper humanoid robot running NAOqi 2.5

### 🐧 Linux

1. Download the NAOqi Python SDK 2.5 and add it to your Python path:

```bash
    export PYTHONPATH=${PYTHONPATH}:~/pynaoqi/lib/python2.7/site-packages
```

2. Install `pyliblo`:

```bash
    pip2 install pyliblo
```

3. Clone the repository:

```bash
    git clone https://github.com/oscarguerrerorosado/HumanoidSelfieTaker.git
    cd HumanoidSelfieTaker
```

---

## ⚙️ Configuration

Edit `config.ini` before running. Key parameters:

| Section | Parameter | Description |
|---|---|---|
| `Settings` | `ip` | Pepper's IP address (press chest button to obtain it) |
| `Settings` | `port` | NAOqi port (default: 9559) |
| `Settings` | `volume` | Speech volume (0 to 100) |
| `Settings` | `explorator` | Exploration movement amplitude multiplier |
| `Personality` | `gest_intro` | `Yes` for introvert personality, `No` for extrovert |
| `Gopro Settings` | `minpix` | Minimum pixel threshold for GoPro face framing |
| `Gopro Settings` | `maxpix` | Maximum pixel threshold for GoPro face framing |
| `Sensors` | `backsonardist` | Back sonar distance threshold for obstacle detection |
| `Sensors` | `yesconfi` | Speech recognition confidence threshold for "Yes" |
| `Sensors` | `noconfi` | Speech recognition confidence threshold for "No" |
| `Sensors` | `readyconfi` | Speech recognition confidence threshold for "Ready" |
| `Voice_Message` | `approach` | Spoken message when approaching a person |
| `Voice_Message` | `askforselfie` | Selfie invitation message |
| `Voice_Message` | `selfie_rejected` | Response when person says No |
| `Voice_Message` | `selfie_thanks` | Closing message after picture |

All voice messages are fully customizable without touching the code.

---

## 🚀 Running

Update `config.ini` with your Pepper's IP address, then run:

```bash
python2 selfie.py
```

Alternatively, pass the IP and port as arguments:

```bash
python2 selfie.py --ip <PEPPER_IP> --port 9559
```

Press the robot's chest button to hear its IP address. The default NAOqi port is 9559.

Interrupt with `Ctrl+C` to shut down gracefully.

---

## 📬 Contact

For questions or issues, contact Oscar Guerrero Rosado at guerrerorosado.o@gmail.com