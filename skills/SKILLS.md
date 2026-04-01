# Skills Index

This file lists all available skills for OpenCode and the orchestrator.

---

## Web Navigation

### open_chrome(url)
Opens Chrome with a specific URL.
```bash
adb shell am start -a android.intent.action.VIEW -d "{url}"
```
**Parameters:** `url` (required)

**Example:** `open_chrome("https://google.com")`

---

### search_google(query)
Searches on Google directly.
```bash
adb shell am start -a android.intent.action.VIEW -d "https://www.google.com/search?q={query}"
```
**Parameters:** `query` (required)

**Example:** `search_google("pasta recipes")`

---

### tap_search_bar()
Taps Chrome search bar.
```bash
adb shell input tap 540 200
```

---

### type_text(text)
Types text in active field.
```bash
adb shell input text "{text}"
```
**Parameters:** `text` (required, spaces as %s)

**Example:** `type_text("hello%sworld")`

---

### press_enter()
Presses Enter key.
```bash
adb shell input keyevent 66
```

---

### scroll_down()
Scrolls screen down.
```bash
adb shell input swipe 540 2000 540 500
```

---

### scroll_up()
Scrolls screen up.
```bash
adb shell input swipe 540 500 540 2000
```

---

## General Control

### tap(x, y)
Taps specific coordinates.
```bash
adb shell input tap {x} {y}
```
**Parameters:** `x`, `y` (required)

**Example:** `tap(540, 1000)`

---

### swipe(x1, y1, x2, y2)
Swipes from one point to another.
```bash
adb shell input swipe {x1} {y1} {x2} {y2}
```
**Example:** `swipe(540, 2000, 540, 500)`

---

### back()
Presses Back button.
```bash
adb shell input keyevent 4
```

---

### home()
Presses Home button.
```bash
adb shell input keyevent 3
```

---

### recent()
Shows recent apps.
```bash
adb shell input keyevent 187
```

---

## Screenshots

### take_screenshot()
Captures current screen.
```bash
adb shell screencap -p /sdcard/screenshot.png
adb pull /sdcard/screenshot.png ~/reinikeai-mobile/archives/
```

---

## Specific Apps

### open_whatsapp()
```bash
adb shell am start -n com.whatsapp/.Main
```

### open_gmail()
```bash
adb shell am start -n com.google.android.gm/.ConversationListActivity
```

### open_telegram()
```bash
adb shell am start -n org.telegram.messenger/.DefaultLaunch
```

### open_youtube()
```bash
adb shell am start -n com.google.android.youtube/.HomeActivity
```

### open_settings()
```bash
adb shell am start -a android.settings.SETTINGS
```

### open_app(package)
Opens any app by package name.
```bash
adb shell monkey -p {package} -c android.intent.category.LAUNCHER 1
```
**Example:** `open_app("com.spotify.music")`

---

## KeyEvent Codes

| Code | Key |
|------|-----|
| 3 | Home |
| 4 | Back |
| 24 | Volume Up |
| 25 | Volume Down |
| 26 | Power |
| 66 | Enter |
| 67 | Backspace |
| 84 | Search |
| 187 | Recent Apps |
