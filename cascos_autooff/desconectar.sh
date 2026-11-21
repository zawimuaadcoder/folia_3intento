#!/bin/bash
# Desconecta ya los cascos del Bluetooth (se usa al dormir el Mac)
export PATH="/opt/homebrew/bin:/usr/local/bin:$PATH"
NOMBRE="${CASCOS_NOMBRE:-CH720}"
mac=$(blueutil --connected | grep -i "$NOMBRE" | grep -oE 'address: [0-9a-fA-F:-]+' | awk '{print $2}' | head -1)
[ -n "$mac" ] && blueutil --disconnect "$mac" && echo "$(date '+%F %T') desconectados al dormir el Mac" >> "$HOME/.cascos-autooff/log.txt"
exit 0
