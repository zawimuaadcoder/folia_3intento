#!/bin/bash
# Si los cascos no suenan ni graban durante X minutos, los desconecta del Bluetooth.
export PATH="/opt/homebrew/bin:/usr/local/bin:$PATH"
NOMBRE="${CASCOS_NOMBRE:-CH720}"
DIR="$HOME/.cascos-autooff"
idle=0
while true; do
  MINUTOS=$(cat "$DIR/minutos" 2>/dev/null | tr -dc 0-9); MINUTOS=${MINUTOS:-15}
  estado=$("$DIR/audio_estado" "$NOMBRE")
  if [ "$estado" = "idle" ]; then idle=$((idle + 1)); else idle=0; fi
  if [ "$idle" -ge "$MINUTOS" ]; then
    mac=$(blueutil --connected | grep -i "$NOMBRE" | grep -oE 'address: [0-9a-fA-F:-]+' | awk '{print $2}' | head -1)
    if [ -n "$mac" ]; then
      blueutil --disconnect "$mac" && echo "$(date '+%F %T') desconectados ($mac) tras $MINUTOS min sin uso"
    fi
    idle=0
  fi
  sleep 60
done
