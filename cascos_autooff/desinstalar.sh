#!/bin/bash
PL="$HOME/Library/LaunchAgents/com.cascos.autooff.plist"
launchctl unload "$PL" 2>/dev/null; rm -f "$PL"; rm -rf "$HOME/.cascos-autooff"
[ -f "$HOME/.sleep" ] && sed -i "" "/cascos-autooff/d" "$HOME/.sleep"
rm -f /usr/local/bin/cascos-tiempo 2>/dev/null
echo "Desinstalado."
