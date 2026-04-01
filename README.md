# ReinikeAI Mobile

```text
  ██████  ███████  ██  ██    ██  ██  ██  ██  ███████      █████   ██       ██████  ███████ ███    ███ 
  ██   ██ ██       ██  ███   ██  ██  ██ ██   ██          ██   ██  ██       ██   ██ ██      ████  ████ 
  ██████  █████    ██  ██ ██ ██  ██  ████    █████       ███████  ██       ██████  █████   ██ ████ ██ 
  ██   ██ ██       ██  ██  ████  ██  ██ ██   ██          ██   ██  ██       ██   ██ ██      ██     ██  
  ██   ██ ███████  ██  ██   ███  ██  ██  ██  ███████     ██   ██  ███████ ██   ██ ███████ ██     ██  
                                                                                                    Mobile Edition
```

**Turn your Android phone into a fully autonomous AI agent controlled via Telegram.**

ReinikeAI Mobile is an open-source orchestrator that lets you control your Android device through Telegram, using OpenCode Web as the AI brain and Self-ADB for device control.

---

## Features

- 🤖 **Telegram Control** - Send commands from any device via Telegram
- 🧠 **OpenCode Web Integration** - AI-powered task planning and execution
- 📱 **Self-ADB** - Your phone controls itself (no PC required)
- 🔄 **Always On** - Run 24/7 on your Android device
- 🌐 **Web Automation** - Control Chrome, search, browse websites
- 📸 **Screenshots** - Capture and send screen state
- 📂 **File Sync** - Syncthing integration for file synchronization
- 🔧 **Extensible Skills** - Add your own ADB commands

---

## Quick Start

### Prerequisites

- Android phone (Android 11+ recommended)
- Termux installed from [F-Droid](https://f-droid.org/packages/com.termux/) (NOT Play Store)
- OpenCode API key (from [OpenCode](https://opencode.ai))
- Telegram Bot Token (from [@BotFather](https://t.me/botfather))

### Installation

1. **Install Termux** from F-Droid
2. **Download the installer**:
   ```bash
   pkg install git
   git clone https://github.com/YOUR_USERNAME/reinikeai-mobile.git
   cd reinikeai-mobile
   ```
3. **Run the installer**:
   ```bash
   chmod +x install.sh
   ./install.sh
   ```
4. **Configure your settings**:
   ```bash
   nano config/settings.json
   # Add your Telegram bot token and OpenCode API key
   ```
5. **Start the bot**:
   ```bash
   ./start.sh
   ```

---

## Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                        YOUR ANDROID PHONE                                │
│                                                                          │
│  ┌────────────────────────────────────────────────────────────────────┐ │
│  │                      ORCHESTRATOR (Python)                          │ │
│  │                                                                     │ │
│  │  ┌──────────────┐    ┌──────────────┐    ┌──────────────────────┐  │ │
│  │  │   Telegram   │    │   OpenCode   │    │      Self-ADB       │  │ │
│  │  │    Bot API   │◄──►│  Web Client  │◄──►│    (adb shell)      │  │ │
│  │  └──────────────┘    └──────────────┘    └──────────────────────┘  │ │
│  └────────────────────────────────────────────────────────────────────┘ │
│                                    │                                     │
│                                    ▼                                     │
│  ┌────────────────────────────────────────────────────────────────────┐ │
│  │                      SELF-CONTROLLED DEVICE                         │ │
│  │                                                                     │ │
│  │  • Chrome - Navigate, search, interact with pages                   │ │
│  │  • Gmail - Read and send emails                                    │ │
│  │  • WhatsApp - Send messages                                         │ │
│  │  • Any installed app                                                │ │
│  │  • Screenshots of current state                                     │ │
│  └────────────────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    │ Telegram Bot API (Internet)
                                    ▼
                    ┌───────────────────────────────────┐
                    │      YOUR OTHER DEVICE           │
                    │   (Phone, PC, Tablet, etc.)     │
                    │                                  │
                    │  Send: "Open Chrome and search X"│
                    │  Receive: Screenshot + result    │
                    └───────────────────────────────────┘
```

---

## How It Works

### Example: "Open Chrome and search for pasta recipes"

```
Step 1: User sends message via Telegram
         │
         ▼
Step 2: Orchestrator receives the message
         │
         ├─► Reads SYSTEM.md (operation rules)
         ├─► Reads MEMORY.md (personal data)
         │
         ▼
Step 3: Orchestrator analyzes the request
         │
         ├─► Simple task? → Execute ADB directly
         └─► Complex task? → Delegate to OpenCode
         │
         ▼
Step 4: OpenCode Web processes the request
         │
         ├─► Reads available skills
         ├─► Generates ADB command sequence
         │
         ▼
Step 5: Orchestrator executes ADB commands
         │
         ├─► adb shell am start -a android.intent.action.VIEW -d https://google.com
         ├─► adb shell input tap 540 200 (search bar)
         ├─► adb shell input text "pasta%srecipes"
         ├─► adb shell input keyevent 66 (Enter)
         ├─► adb shell screencap -p /sdcard/result.png
         │
         ▼
Step 6: Orchestrator sends result via Telegram
         │
         ├─► Screenshot of the result
         └─► Textual description
```

---

## Available Skills

### Web Navigation
- `open_chrome(url)` - Open Chrome with URL
- `search_google(query)` - Search on Google
- `tap_search_bar()` - Tap search bar
- `type_text(text)` - Type text
- `press_enter()` - Press Enter
- `scroll_down()` / `scroll_up()` - Scroll page

### General Control
- `tap(x, y)` - Tap specific coordinates
- `swipe(x1, y1, x2, y2)` - Swipe gesture
- `back()` - Back button
- `home()` - Home button
- `take_screenshot()` - Capture screen

### Apps
- `open_whatsapp()` - Open WhatsApp
- `open_gmail()` - Open Gmail
- `open_telegram()` - Open Telegram
- `open_youtube()` - Open YouTube

---

## Configuration Files

| File | Purpose |
|------|---------|
| `SYSTEM.md` | Operation rules for the orchestrator |
| `MEMORY.md` | Personal data and preferences |
| `config/settings.json` | Technical configuration (tokens, ports, paths) |

---

## Requirements

### On Your Android Phone
- Termux (from F-Droid)
- Android 11+ (for Wireless Debugging)
- Developer Options enabled
- Wireless Debugging enabled

### External Services
- OpenCode API key
- Telegram Bot Token

---

## Documentation

- [INSTALL.md](./INSTALL.md) - Detailed installation guide
- [SYSTEM.md](./SYSTEM.md) - Orchestrator operation rules
- [MEMORY.md](./MEMORY.md) - Personal configuration template
- [skills/SKILLS.md](./skills/SKILLS.md) - Available ADB skills

---

## Comparison with Windows Version

| Feature | ReinikeAI Bot (Windows) | ReinikeAI Mobile (Android) |
|---------|------------------------|---------------------------|
| Platform | Windows + PowerShell | Android + Python |
| Browser | Playwright (Chromium) | Chrome native via ADB |
| App Control | Browser only | Any app |
| Requires PC | Yes | No |
| Always Available | No (PC must be on) | Yes (phone always on) |
| UI Automation | Playwright | Self-ADB |
| Sync | Local | Syncthing |

---

## Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](./CONTRIBUTING.md) for details.

---

## License

MIT License - See [LICENSE](./LICENSE) for details.

---

## Acknowledgments

- OpenCode for the AI capabilities
- Termux for the Android Linux environment
- python-telegram-bot for the Telegram integration
