#!/data/data/com.termux/files/usr/bin/bash

# ReinikeAI Mobile - Automatic Installer
# This script sets up everything needed to run ReinikeAI Mobile on your Android device

set -e

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

print_header() {
    echo -e "${BLUE}"
    echo "============================================================"
    echo "         ReinikeAI Mobile - Automatic Installer"
    echo "============================================================"
    echo -e "${NC}"
}

print_step() { echo -e "${GREEN}[OK]${NC} $1"; }
print_warning() { echo -e "${YELLOW}[!]${NC} $1"; }
print_error() { echo -e "${RED}[X]${NC} $1"; }
print_info() { echo -e "${BLUE}[i]${NC} $1"; }

# Check if running in Termux
check_termux() {
    if [ -z "$TERMUX_VERSION" ]; then
        print_error "This script must be run inside Termux!"
        print_info "Install Termux from F-Droid: https://f-droid.org/packages/com.termux/"
        exit 1
    fi
    print_step "Running in Termux"
}

# Update packages
update_packages() {
    print_info "Updating packages..."
    pkg update -y && pkg upgrade -y
    print_step "Packages updated"
}

# Install dependencies
install_dependencies() {
    print_info "Installing dependencies..."
    pkg install -y python nodejs android-tools git wget curl
    pip install python-telegram-bot requests python-dotenv colorlog aiohttp
    print_step "Dependencies installed"
}

# Setup project structure
setup_structure() {
    print_info "Setting up project structure..."
    PROJECT_DIR="$HOME/reinikeai-mobile"
    mkdir -p "$PROJECT_DIR"/{config,skills,logs,archives,scripts}
    print_step "Project structure created at $PROJECT_DIR"
}

# Main installation
main() {
    print_header
    check_termux
    update_packages
    install_dependencies
    setup_structure
    
    # Download files from GitHub or copy local
    print_info "Downloading project files..."
    
    # Create config template
    cat > "$HOME/reinikeai-mobile/config/settings.json" << 'SETTINGS_EOF'
{
  "telegram": {
    "bot_token": "YOUR_TELEGRAM_BOT_TOKEN_HERE",
    "allowed_users": [],
    "admin_users": []
  },
  "opencode": {
    "api_key": "YOUR_OPENCODE_API_KEY_HERE",
    "url": "http://localhost:4097",
    "timeout": 60
  },
  "adb": {
    "device": "auto",
    "screenshot_path": "/sdcard/screenshot.png",
    "local_screenshot_path": "~/reinikeai-mobile/archives/screenshot.png"
  },
  "device": {
    "resolution": {"width": 1080, "height": 2640},
    "coordinates": {
      "search_bar": {"x": 540, "y": 200},
      "keyboard_center": {"x": 540, "y": 2200}
    }
  },
  "apps": {
    "chrome": "com.android.chrome",
    "gmail": "com.google.android.gm",
    "whatsapp": "com.whatsapp",
    "telegram": "org.telegram.messenger",
    "youtube": "com.google.android.youtube"
  }
}
SETTINGS_EOF
    
    print_step "Configuration template created"
    
    echo ""
    echo -e "${GREEN}============================================${NC}"
    echo -e "${GREEN}  Installation Complete!${NC}"
    echo -e "${GREEN}============================================${NC}"
    echo ""
    echo "Next steps:"
    echo "1. Edit config: nano ~/reinikeai-mobile/config/settings.json"
    echo "2. Add your Telegram bot token from @BotFather"
    echo "3. Add your OpenCode API key"
    echo "4. Run: ./start.sh"
    echo ""
}

main "$@"
