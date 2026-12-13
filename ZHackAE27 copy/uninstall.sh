#!/bin/bash

AGENT="$HOME/Library/LaunchAgents/com.voicebroadcast.listener.plist"

launchctl bootout "gui/$(id -u)" "$AGENT" 2>/dev/null || true

rm -f "$AGENT"

echo "Voice Broadcast disabled."
