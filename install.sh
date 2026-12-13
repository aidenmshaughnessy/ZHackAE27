#!/bin/bash

set -e

DIR="$HOME/Library/Application Support/VoiceBroadcast"
AGENT="$HOME/Library/LaunchAgents/com.voicebroadcast.listener.plist"

mkdir -p "$DIR"
mkdir -p "$HOME/Library/LaunchAgents"

cp "$(dirname "$0")/listener.py" "$DIR/listener.py"

cat > "$AGENT" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN"
"http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.voicebroadcast.listener</string>

    <key>ProgramArguments</key>
    <array>
        <string>/usr/bin/python3</string>
        <string>$DIR/listener.py</string>
    </array>

    <key>RunAtLoad</key>
    <true/>

    <key>KeepAlive</key>
    <true/>

    <key>StandardOutPath</key>
    <string>$DIR/output.log</string>

    <key>StandardErrorPath</key>
    <string>$DIR/error.log</string>
</dict>
</plist>
EOF

launchctl bootout "gui/$(id -u)" "$AGENT" 2>/dev/null || true
launchctl bootstrap "gui/$(id -u)" "$AGENT"

echo "Voice Broadcast installed and running!"
