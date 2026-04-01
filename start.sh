#!/data/data/com.termux/files/usr/bin/bash

# ReinikeAI Mobile - Start Script

PROJECT_DIR="$HOME/reinikeai-mobile"
ADB_PATH="/data/data/com.termux/files/usr/bin/adb"

echo "🦊 Starting ReinikeAI Mobile..."

# Create tmp directory for ADB
mkdir -p "$HOME/tmp"
export TMPDIR="$HOME/tmp"

# Check if ADB server is running
echo "Checking ADB server..."
if ! pgrep -f "adb" > /dev/null; then
    echo "Starting ADB server..."
    $ADB_PATH start-server
fi

# Check ADB connection
echo "Checking ADB connection..."
DEVICES=$($ADB_PATH devices 2>&1)
if echo "$DEVICES" | grep -q "device$"; then
    echo "✅ ADB connected"
else
    echo "⚠️ No ADB device connected"
    echo "Run: adb pair <IP:PORT> <CODE> && adb connect <IP:PORT>"
fi

# Start the orchestrator
cd "$PROJECT_DIR"

if [ -f "orchestrator.py" ]; then
    echo "Starting orchestrator..."
    export TMPDIR="$HOME/tmp"
    python3 orchestrator.py
else
    echo "❌ Error: orchestrator.py not found"
    echo "Please run ./install.sh first"
    exit 1
fi
