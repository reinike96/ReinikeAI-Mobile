# Installation Guide

Complete guide to install and configure ReinikeAI Mobile on your Android device.

---

## Prerequisites

### Required
- Android phone (Android 11+ recommended)
- Termux installed from [F-Droid](https://f-droid.org/packages/com.termux/) (NOT Play Store)
- Telegram Bot Token (from [@BotFather](https://t.me/botfather))
- OpenCode API key (from [OpenCode](https://opencode.ai))

### Optional
- Termux:API (for additional phone features)
- Syncthing (for file synchronization)

---

## Step 1: Install Termux

1. Download Termux from [F-Droid](https://f-droid.org/packages/com.termux/)
2. **Do NOT install from Play Store** (outdated version)
3. Open Termux and grant storage permissions

---

## Step 2: Download and Run Installer

```bash
# Update Termux
pkg update && pkg upgrade

# Install git
pkg install git

# Clone the repository
git clone https://github.com/YOUR_USERNAME/reinikeai-mobile.git
cd reinikeai-mobile

# Run the installer
chmod +x install.sh
./install.sh
```

---

## Step 3: Enable Wireless Debugging

1. Go to **Settings → About Phone**
2. Tap **Build Number** 7 times
3. Go to **Settings → Developer Options**
4. Enable **Wireless debugging**

---

## Step 4: Configure Your Bot

Edit the configuration file:

```bash
nano ~/reinikeai-mobile/config/settings.json
```

### Required Configuration

```json
{
  "telegram": {
    "bot_token": "YOUR_BOT_TOKEN_HERE"
  },
  "opencode": {
    "api_key": "YOUR_OPENCODE_API_KEY_HERE"
  }
}
```

### Get Telegram Bot Token

1. Open Telegram
2. Search for @BotFather
3. Send `/newbot`
4. Follow the instructions
5. Copy the token to settings.json

### Get OpenCode API Key

1. Go to [OpenCode](https://opencode.ai)
2. Create an account
3. Get your API key
4. Copy to settings.json

---

## Step 5: Start the Bot

```bash
cd ~/reinikeai-mobile
./start.sh
```

---

## Step 6: Test Your Bot

1. Open Telegram on any device
2. Find your bot
3. Send `/start`
4. Try: "Take a screenshot"

---

## Auto-Start on Boot (Optional)

Install Termux:Boot from F-Droid, then:

```bash
mkdir -p ~/.termux/boot
cat > ~/.termux/boot/reinikeai.sh << 'EOF'
#!/data/data/com.termux/files/usr/bin/bash
sleep 30
cd ~/reinikeai-mobile && ./start.sh
EOF
chmod +x ~/.termux/boot/reinikeai.sh
```

---

## Troubleshooting

### ADB not connecting
```bash
adb kill-server
adb start-server
adb devices
```

### Bot not responding
- Check your bot token is correct
- Check internet connection
- Check logs: `cat ~/reinikeai-mobile/logs/bot.log`

### Permission denied
```bash
chmod +x ~/reinikeai-mobile/*.sh
```

---

## Updating

```bash
cd ~/reinikeai-mobile
git pull
pip install -r requirements.txt --upgrade
```

---

## Uninstalling

```bash
rm -rf ~/reinikeai-mobile
rm ~/.termux/boot/reinikeai.sh
```
