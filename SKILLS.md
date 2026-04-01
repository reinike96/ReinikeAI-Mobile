# SKILLS.md - Phone Control Skills

This file documents all available skills for controlling the Android phone.

---

## Screen Control

### wake_screen()
**MANDATORY FIRST STEP for any phone interaction.**

What it does:
1. Presses power button to turn on screen
2. Waits 1 second
3. Swipes up from bottom (2400) to middle (1000) to unlock
4. Swipes again to ensure unlock

**Usage:** Always call this before:
- Taking screenshots
- Opening apps
- Tapping the screen
- Any phone interaction

### home()
Go to home screen.
```
Key event: 3
```

### back()
Go back.
```
Key event: 4
```

### recent()
Show recent apps.
```
Key event: 187
```

---

## App Control

### open_chrome(url)
Open a URL in Chrome.
```
Example: open_chrome("https://google.com")
```

### search_google(query)
Search Google directly.
```
Example: search_google("pelotas de fútbol")
```

### open_app(package)
Open an app by package name.

| App | Package |
|-----|---------|
| Chrome | com.android.chrome |
| Gmail | com.google.android.gm |
| WhatsApp | com.whatsapp |
| Telegram | org.telegram.messenger |
| YouTube | com.google.android.youtube |

**Convenience skills:**
- `open_whatsapp()`
- `open_gmail()`
- `open_telegram()`
- `open_youtube()`
- `open_chrome_app()`

---

## Input Control

### tap(x, y)
Tap at specific coordinates.

### tap_search_bar()
Tap the Chrome search bar.
```
Coordinates: (400, 200)
Note: Adjusted left to avoid microphone button
```

### type_text(text)
Type text on screen.
```
Note: Spaces are converted to %s automatically
Example: type_text("hello world") -> types "hello%sworld"
```

### press_enter()
Press Enter key.
```
Key event: 66
```

### swipe(x1, y1, x2, y2)
Swipe gesture.

### scroll_down()
Scroll down the page.
```
Swipe: (540, 2000) -> (540, 500)
```

### scroll_up()
Scroll up the page.
```
Swipe: (540, 500) -> (540, 2000)
```

---

## Screenshot

### take_screenshot()
Capture the current screen.

**Important:**
1. Call `wake_screen()` first
2. Screenshot is saved to `/sdcard/screenshot.png`
3. You must send it to the user via Telegram

---

## Screen Coordinates

Device: Samsung Galaxy Z Flip 5
Resolution: 1080 x 2640

| Element | Coordinates |
|---------|-------------|
| Chrome search bar | (400, 200) |
| Keyboard center | (540, 2200) |
| Content area | (540, 1000) |
| Bottom of screen | (540, 2400) |

---

## Common Workflows

### Search on Google
```
1. wake_screen()
2. search_google("query")
3. Wait for page to load
4. take_screenshot()
5. Send screenshot to user
```

### Open and use an app
```
1. wake_screen()
2. open_app("com.package.name")
3. Wait for app to open
4. tap() or type_text() as needed
5. take_screenshot() if requested
```

### Navigate websites
```
1. wake_screen()
2. open_chrome("url")
3. Wait for page to load
4. tap_search_bar() to search
5. type_text("search query")
6. press_enter()
7. take_screenshot()
```
