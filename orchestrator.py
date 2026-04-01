#!/usr/bin/env python3
"""
ReinikeAI Mobile - Main Orchestrator

Coordinates:
- Telegram Bot
- OpenCode Web (AI brain)
- Self-ADB (device control)
"""

import os
import json
import subprocess
import requests
from pathlib import Path
import logging

# Set TMPDIR for Termux (ADB needs writable temp directory)
os.environ["TMPDIR"] = os.path.expanduser("~/tmp")
os.makedirs(os.environ["TMPDIR"], exist_ok=True)

# ADB path for Termux
ADB_PATH = "/data/data/com.termux/files/usr/bin/adb"

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class ReinikeAIMobile:
    def __init__(self):
        self.project_dir = Path(__file__).parent
        self.config = self.load_config()
        self.system_prompt = self.load_file(self.project_dir / "SYSTEM.md")
        self.skills_prompt = self.load_file(self.project_dir / "SKILLS.md")
        self.memory_context = self.load_file(self.project_dir / "MEMORY.md")
        self.agents_prompt = self.load_file(self.project_dir / "AGENTS.md")
        self.adb_device = self.config.get("adb", {}).get("device", "auto")
        self.adb_path = self.config.get("adb", {}).get("path", ADB_PATH)
        self.opencode_url = self.config.get("opencode", {}).get("url", "http://localhost:4097")
        self.opencode_api_key = self.config.get("opencode", {}).get("api_key", "")
        self.opencode_model = self.config.get("opencode", {}).get("model", "glm-5")
        self.vision_model = "mimo-v2-omni-free"
        self.conversation_history = []
        self.current_session_id = None
        
    def load_config(self):
        config_path = self.project_dir / "config" / "settings.json"
        if config_path.exists():
            with open(config_path, 'r') as f:
                return json.load(f)
        return {}
    
    def load_file(self, path):
        expanded_path = Path(str(path).replace("~", str(Path.home())))
        if expanded_path.exists():
            with open(expanded_path, 'r', encoding='utf-8') as f:
                return f.read()
        return ""
    
    # ==================== ADB Commands ====================
    
    def adb_command(self, cmd):
        """Execute an ADB command with proper Termux configuration."""
        device = self.adb_device if self.adb_device != "auto" else ""
        device_arg = f"-s {device}" if device else ""
        full_cmd = f"{self.adb_path} {device_arg} {cmd}"
        
        # Set environment for subprocess
        env = os.environ.copy()
        env["TMPDIR"] = os.path.expanduser("~/tmp")
        
        result = subprocess.run(full_cmd, shell=True, capture_output=True, text=True, env=env)
        logger.debug(f"ADB: {full_cmd} -> {result.returncode}")
        return result.stdout, result.stderr, result.returncode
    
    def ensure_adb_connection(self):
        """Ensure ADB is connected to the device."""
        stdout, stderr, code = self.adb_command("devices")
        if self.adb_device != "auto" and self.adb_device not in stdout:
            logger.info(f"Reconnecting to {self.adb_device}...")
            self.adb_command(f"connect {self.adb_device}")
            stdout, stderr, code = self.adb_command("devices")
        return self.adb_device in stdout or "device" in stdout
    
    def tap(self, x, y):
        return self.adb_command(f"shell input tap {x} {y}")
    
    def swipe(self, x1, y1, x2, y2):
        return self.adb_command(f"shell input swipe {x1} {y1} {x2} {y2}")
    
    def type_text(self, text):
        text_escaped = text.replace(" ", "%s")
        return self.adb_command(f"shell input text {text_escaped}")
    
    def press_key(self, keycode):
        return self.adb_command(f"shell input keyevent {keycode}")
    
    def wake_screen(self):
        """Wake up the screen and unlock if no password is set."""
        import time
        
        # Wake the screen with power button
        self.adb_command("shell input keyevent 26")
        time.sleep(1.0)
        
        # Swipe up to unlock - longer swipe and duration
        self.adb_command("shell input swipe 540 2400 540 1000 800")
        time.sleep(0.5)
        
        # Double check - try swiping again in case first didn't work
        self.adb_command("shell input swipe 540 2400 540 1000 800")
        time.sleep(0.3)
        
        logger.info("Screen woken and unlock attempted")
    
    def open_app(self, package):
        return self.adb_command(f"shell monkey -p {package} -c android.intent.category.LAUNCHER 1")
    
    def open_url(self, url):
        return self.adb_command(f"shell am start -a android.intent.action.VIEW -d {url}")
    
    def take_screenshot(self, wake=True):
        """Take a screenshot, optionally waking the screen first."""
        if wake:
            self.wake_screen()
        
        remote_path = self.config.get("adb", {}).get("screenshot_path", "/sdcard/screenshot.png")
        local_path = self.config.get("adb", {}).get("local_screenshot_path", "~/reinikeai-mobile/archives/screenshot.png")
        local_path = Path(str(local_path).replace("~", str(Path.home())))
        local_path.parent.mkdir(parents=True, exist_ok=True)
        self.adb_command(f"shell screencap -p {remote_path}")
        self.adb_command(f"pull {remote_path} {local_path}")
        return str(local_path)
    
    # ==================== Skills ====================
    
    def execute_skill(self, skill_name, **params):
        skills = {
            "open_chrome": lambda url: self.open_url(url),
            "search_google": lambda query: self.open_url(f"https://www.google.com/search?q={query}"),
            "tap_search_bar": lambda: self.tap(400, 200),  # Adjusted left to avoid microphone button
            "type_text": lambda text: self.type_text(text),
            "press_enter": lambda: self.press_key(66),
            "scroll_down": lambda: self.swipe(540, 2000, 540, 500),
            "scroll_up": lambda: self.swipe(540, 500, 540, 2000),
            "back": lambda: self.press_key(4),
            "home": lambda: self.press_key(3),
            "recent": lambda: self.press_key(187),  # Recent apps
            "wake_screen": lambda: self.wake_screen(),
            "screenshot": lambda: self.take_screenshot(),
            "open_whatsapp": lambda: self.open_app("com.whatsapp"),
            "open_gmail": lambda: self.open_app("com.google.android.gm"),
            "open_telegram": lambda: self.open_app("org.telegram.messenger"),
            "open_youtube": lambda: self.open_app("com.google.android.youtube"),
            "open_chrome_app": lambda: self.open_app("com.android.chrome"),
        }
        
        if skill_name in skills:
            return skills[skill_name](**params)
        return None, f"Skill '{skill_name}' not found", 1
    
    # ==================== OpenCode Web API ====================
    
    def create_session(self) -> str:
        """Create a new OpenCode session."""
        try:
            response = requests.post(
                f"{self.opencode_url}/session",
                headers={
                    "Authorization": f"Bearer {self.opencode_api_key}",
                    "Content-Type": "application/json"
                },
                json={},
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                self.current_session_id = data.get("id")
                logger.info(f"Created new session: {self.current_session_id}")
                return self.current_session_id
            return None
        except Exception as e:
            logger.error(f"Session creation error: {e}")
            return None
    
    def call_opencode(self, user_message: str, image_path: str = None) -> str:
        """Send a message to OpenCode Server and get a response."""
        if not self.opencode_api_key:
            return "❌ OpenCode API key not configured"
        
        # Create session if needed
        if not self.current_session_id:
            if not self.create_session():
                return "❌ Cannot create session"
        
        try:
            # Build system prompt - include skills for reference
            system_content = f"{self.system_prompt}\n\n{self.skills_prompt}\n\n{self.agents_prompt}\n\n{self.memory_context}"
            
            # Build parts
            parts = [{"type": "text", "text": user_message}]
            
            # Add image if provided
            if image_path and Path(image_path).exists():
                import base64
                with open(image_path, 'rb') as f:
                    image_data = base64.b64encode(f.read()).decode('utf-8')
                parts.append({
                    "type": "image",
                    "source": {
                        "type": "base64",
                        "media_type": "image/png",
                        "data": image_data
                    }
                })
            
            # Send message to the session
            message_response = requests.post(
                f"{self.opencode_url}/session/{self.current_session_id}/message",
                headers={
                    "Authorization": f"Bearer {self.opencode_api_key}",
                    "Content-Type": "application/json"
                },
                json={
                    "parts": parts,
                    "system": system_content,
                    "model": {
                        "providerID": "opencode",
                        "modelID": self.opencode_model
                    }
                },
                timeout=120
            )
            
            if message_response.status_code == 200:
                data = message_response.json()
                response_parts = data.get("parts", [])
                
                # Extract text from parts
                response_text = ""
                for part in response_parts:
                    if part.get("type") == "text":
                        response_text += part.get("text", "")
                
                return response_text if response_text else "No response from AI"
            else:
                logger.error(f"Message error: {message_response.status_code} - {message_response.text}")
                return f"❌ Message error: {message_response.status_code}"
                
        except requests.exceptions.ConnectionError:
            return "❌ Cannot connect to OpenCode Server. Is it running on port 4097?"
        except requests.exceptions.Timeout:
            return "❌ OpenCode request timed out"
        except Exception as e:
            logger.error(f"OpenCode exception: {e}")
            return f"❌ Error: {str(e)}"
    
    def execute_adb_from_response(self, response: str) -> str:
        """Parse and execute ADB commands from AI response."""
        import re
        
        # Look for ADB commands in the response
        # Format: [ADB: command] or ```adb\ncmd\n```
        adb_pattern = r'\[ADB:\s*([^\]]+)\]|\`\`\`adb\s*\n?([^\`]+)\n?\`\`\`'
        matches = re.findall(adb_pattern, response, re.IGNORECASE)
        
        results = []
        for match in matches:
            cmd = match[0] or match[1]
            cmd = cmd.strip()
            if cmd:
                stdout, stderr, code = self.adb_command(f"shell {cmd}")
                if code == 0:
                    results.append(f"✅ Executed: {cmd}")
                else:
                    results.append(f"❌ Failed: {cmd} - {stderr}")
        
        return "\n".join(results) if results else ""
    
    # ==================== Telegram Bot ====================
    
    def start_telegram_bot(self):
        """Start the Telegram bot using python-telegram-bot v22.x API."""
        try:
            from telegram import Update
            from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
        except ImportError:
            logger.error("python-telegram-bot not installed")
            logger.error("Run: pip install python-telegram-bot")
            return
        
        token = self.config.get("telegram", {}).get("bot_token", "")
        if not token or token == "YOUR_TELEGRAM_BOT_TOKEN_HERE":
            logger.error("Please configure your bot token in config/settings.json")
            return
        
        # Create application
        application = Application.builder().token(token).build()
        
        # Set bot commands for Telegram autocomplete
        async def set_commands():
            from telegram import BotCommand
            commands = [
                BotCommand("start", "Show help message"),
                BotCommand("new", "Start new session"),
                BotCommand("status", "System status"),
                BotCommand("screenshot", "Take screenshot"),
                BotCommand("open", "Open an app"),
                BotCommand("search", "Search Google"),
            ]
            await application.bot.set_my_commands(commands)
        
        # Set commands on startup
        import asyncio
        asyncio.get_event_loop().run_until_complete(set_commands())
        
        async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
            await update.message.reply_text(
                "🦊 ReinikeAI Mobile\n\n"
                "Control your Android device from Telegram.\n\n"
                "Commands:\n"
                "/start - Show this message\n"
                "/new - Start new session\n"
                "/status - System status\n"
                "/screenshot - Take screenshot\n"
                "/open <app> - Open an app\n"
                "/search <query> - Search Google\n\n"
                "You can also send images for analysis!"
            )
        
        async def new_session(update: Update, context: ContextTypes.DEFAULT_TYPE):
            """Start a new conversation session."""
            self.current_session_id = None
            self.conversation_history = []
            session_id = self.create_session()
            if session_id:
                await update.message.reply_text("🆕 New session started!")
            else:
                await update.message.reply_text("❌ Error creating new session")
        
        async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
            stdout, stderr, code = self.adb_command("devices")
            adb_status = "✅ Connected" if code == 0 and "device" in stdout else "❌ Disconnected"
            await update.message.reply_text(
                f"📊 System Status\n\n"
                f"ADB: {adb_status}\n"
                f"Device: {self.adb_device}"
            )
        
        async def screenshot(update: Update, context: ContextTypes.DEFAULT_TYPE):
            await update.message.reply_text("📸 Taking screenshot...")
            path = self.take_screenshot()
            if Path(path).exists():
                with open(path, 'rb') as photo:
                    await update.message.reply_photo(photo)
            else:
                await update.message.reply_text("❌ Error taking screenshot")
        
        async def open_app(update: Update, context: ContextTypes.DEFAULT_TYPE):
            if not context.args:
                await update.message.reply_text("Usage: /open <app>\nApps: chrome, gmail, whatsapp, telegram, youtube")
                return
            
            app_name = context.args[0].lower()
            apps = self.config.get("apps", {})
            
            if app_name in apps:
                self.open_app(apps[app_name])
                await update.message.reply_text(f"✅ Opening {app_name}")
            else:
                await update.message.reply_text(f"❌ App '{app_name}' not recognized")
        
        async def search(update: Update, context: ContextTypes.DEFAULT_TYPE):
            if not context.args:
                await update.message.reply_text("Usage: /search <query>")
                return
            
            query = " ".join(context.args)
            self.open_url(f"https://www.google.com/search?q={query}")
            await update.message.reply_text(f"🔍 Searching: {query}")
        
        async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
            """Handle text messages by sending to OpenCode."""
            import asyncio
            
            message = update.message.text
            user_name = update.effective_user.first_name or "User"
            
            logger.info(f"Message from {user_name}: {message}")
            
            # Keep sending typing status while waiting
            async def keep_typing():
                while True:
                    try:
                        await context.bot.send_chat_action(
                            chat_id=update.effective_chat.id,
                            action="typing"
                        )
                        await asyncio.sleep(5)
                    except asyncio.CancelledError:
                        break
            
            # Start typing task
            typing_task = asyncio.create_task(keep_typing())
            
            try:
                # Get AI response (this is synchronous, runs in thread pool)
                loop = asyncio.get_event_loop()
                ai_response = await loop.run_in_executor(None, self.call_opencode, message)
                
                # Execute any ADB commands in the response
                adb_results = self.execute_adb_from_response(ai_response)
                
                # Send AI response
                if len(ai_response) > 4000:
                    # Split long messages
                    for i in range(0, len(ai_response), 4000):
                        await update.message.reply_text(ai_response[i:i+4000])
                else:
                    await update.message.reply_text(ai_response)
                
                # Send ADB execution results if any
                if adb_results:
                    await update.message.reply_text(f"🔧 Actions:\n{adb_results}")
            finally:
                # Stop typing task
                typing_task.cancel()
                try:
                    await typing_task
                except asyncio.CancelledError:
                    pass
        
        async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
            """Handle photo messages by analyzing with vision model."""
            import asyncio
            
            # Get the largest photo
            photo = update.message.photo[-1]
            file = await context.bot.get_file(photo.file_id)
            
            # Download photo
            import tempfile
            with tempfile.NamedTemporaryFile(suffix='.jpg', delete=False) as f:
                await file.download_to_drive(f.name)
                photo_path = f.name
            
            logger.info(f"Received photo: {photo_path}")
            
            # Keep sending typing status while waiting
            async def keep_typing():
                while True:
                    try:
                        await context.bot.send_chat_action(
                            chat_id=update.effective_chat.id,
                            action="typing"
                        )
                        await asyncio.sleep(5)
                    except asyncio.CancelledError:
                        break
            
            typing_task = asyncio.create_task(keep_typing())
            
            try:
                # Analyze image with vision model
                loop = asyncio.get_event_loop()
                ai_response = await loop.run_in_executor(
                    None, 
                    lambda: self.call_opencode("Analiza esta imagen y describe lo que ves.", photo_path)
                )
                
                await update.message.reply_text(ai_response)
            finally:
                typing_task.cancel()
                try:
                    await typing_task
                except asyncio.CancelledError:
                    pass
                # Clean up temp file
                import os
                if os.path.exists(photo_path):
                    os.remove(photo_path)
        
        # Register handlers
        application.add_handler(CommandHandler("start", start))
        application.add_handler(CommandHandler("new", new_session))
        application.add_handler(CommandHandler("status", status))
        application.add_handler(CommandHandler("screenshot", screenshot))
        application.add_handler(CommandHandler("open", open_app))
        application.add_handler(CommandHandler("search", search))
        application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
        application.add_handler(MessageHandler(filters.PHOTO, handle_photo))
        
        logger.info("🦊 ReinikeAI Mobile started")
        application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    bot = ReinikeAIMobile()
    bot.start_telegram_bot()
