#!/bin/bash
# Uso: cascos-tiempo 5   -> se desconectan tras 5 min sin uso
n=$(echo "$1" | tr -dc 0-9)
if [ -z "$n" ] || [ "$n" -lt 1 ]; then echo "Actual: $(cat "$HOME/.cascos-autooff/minutos") min. Uso: cascos-tiempo 5"; exit 1; fi
echo "$n" > "$HOME/.cascos-autooff/minutos" && echo "Hecho: se desconectarán tras $n min sin uso."
