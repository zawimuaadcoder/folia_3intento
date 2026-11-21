#!/bin/bash
set -e
SRC="$(cd "$(dirname "$0")" && pwd)"
DIR="$HOME/.cascos-autooff"
PL="$HOME/Library/LaunchAgents/com.cascos.autooff.plist"
export PATH="/opt/homebrew/bin:/usr/local/bin:$PATH"
command -v brew >/dev/null || { echo "Falta Homebrew. Instálalo desde https://brew.sh y vuelve a ejecutar esto."; exit 1; }
command -v blueutil >/dev/null || brew install blueutil
brew list sleepwatcher >/dev/null 2>&1 || brew install sleepwatcher
mkdir -p "$DIR" "$HOME/Library/LaunchAgents"
swiftc -O "$SRC/audio_estado.swift" -o "$DIR/audio_estado"
cp "$SRC/cascos_autooff.sh" "$SRC/desconectar.sh" "$DIR/" && chmod +x "$DIR"/*.sh
[ -f "$DIR/minutos" ] || echo 15 > "$DIR/minutos"
cp "$SRC/cambiar_tiempo.sh" /usr/local/bin/cascos-tiempo 2>/dev/null || sudo cp "$SRC/cambiar_tiempo.sh" /usr/local/bin/cascos-tiempo
# Al dormir el Mac: desconectar los cascos (sleepwatcher ejecuta ~/.sleep)
touch "$HOME/.sleep"; chmod +x "$HOME/.sleep"
grep -q cascos-autooff "$HOME/.sleep" || { [ -s "$HOME/.sleep" ] || echo '#!/bin/bash' > "$HOME/.sleep"; echo "\"$DIR/desconectar.sh\" # cascos-autooff" >> "$HOME/.sleep"; }
brew services restart sleepwatcher >/dev/null
cat > "$PL" <<PLIST
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>Label</key><string>com.cascos.autooff</string>
  <key>ProgramArguments</key><array><string>/bin/bash</string><string>$DIR/cascos_autooff.sh</string></array>
  <key>RunAtLoad</key><true/>
  <key>KeepAlive</key><true/>
  <key>StandardOutPath</key><string>$DIR/log.txt</string>
  <key>StandardErrorPath</key><string>$DIR/log.txt</string>
</dict></plist>
PLIST
launchctl unload "$PL" 2>/dev/null || true
launchctl load "$PL"
echo "Listo. Estado ahora mismo: $("$DIR/audio_estado" CH720)"
echo "Registro: $DIR/log.txt"
