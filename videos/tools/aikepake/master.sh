#!/bin/bash
# Master suara: kompresor, loudnorm dua lintasan ke -15 LUFS, limiter. Pakai: master.sh masuk.wav keluar.wav [hening_akhir_detik]
set -e
IN=$1; OUT=$2; PAD=${3:-0.6}
C="highpass=f=70,acompressor=threshold=-30dB:ratio=4:attack=1:release=60:knee=4,apad=pad_dur=$PAD"
J=$(ffmpeg -hide_banner -i "$IN" -af "$C,loudnorm=I=-15:TP=-1:LRA=7:print_format=json" -f null - 2>&1 | sed -n '/^{/,/^}/p')
g(){ echo "$J" | grep "\"$1\"" | sed 's/.*: "\(.*\)".*/\1/'; }
ffmpeg -v error -y -i "$IN" -af "$C,loudnorm=I=-15:TP=-1:LRA=7:linear=true:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset),alimiter=limit=0.83:level=false,aresample=48000" -ar 48000 -ac 2 "$OUT"
ffmpeg -hide_banner -i "$OUT" -af ebur128=peak=true -f null - 2>&1 | grep -E '^ +(I|LRA|Peak):' | tr '\n' ' '; echo
