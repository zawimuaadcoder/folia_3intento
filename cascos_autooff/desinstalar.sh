#!/bin/bash
PL="$HOME/Library/LaunchAgents/com.cascos.autooff.plist"
launchctl unload "$PL" 2>/dev/null; rm -f "$PL"; rm -rf "$HOME/.cascos-autooff"
echo "Desinstalado."
