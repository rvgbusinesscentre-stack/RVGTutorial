#!/usr/bin/env bash
# Export akhir: render video (suara+SFX) -> campur muzik dengan ducking -> loudnorm -14 LUFS.
set -euo pipefail
cd "$(dirname "$0")"
OUT=../../output; M=../../assets/muzik/ES_GlassPlastic_54s.wav
[ -f $OUT/nn_nomusic.mp4 ] || npx hyperframes render . --fps 30 --quality high --crf 16 --keyframe-interval 2 -o $OUT/nn_nomusic.mp4 --quiet 2>&1 | tail -1
FC="[0:a]aresample=48000,highpass=f=80,acompressor=threshold=-22dB:ratio=3.5:attack=5:release=90:makeup=4,volume=1.6,asplit=2[vox][key];[1:a]aresample=48000,volume=0.5,afade=t=in:st=0:d=0.4,afade=t=out:st=51.9:d=2.0[mus];[mus][key]sidechaincompress=threshold=0.02:ratio=8:attack=15:release=350:makeup=1[duck];[vox][duck]amix=inputs=2:duration=first:normalize=0[mix]"
ffmpeg -v error -y -i $OUT/nn_nomusic.mp4 -i $M -filter_complex "$FC" -map "[mix]" -ar 48000 -ac 2 -c:a pcm_s16le $OUT/mix_pre_nn.wav
J=$(ffmpeg -hide_banner -i $OUT/mix_pre_nn.wav -af loudnorm=I=-14:TP=-2:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
MI=$(echo "$J" | python3 -c "import json,sys;d=json.load(sys.stdin);print(f\"measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}:measured_thresh={d['input_thresh']}:offset={d['target_offset']}\")")
ffmpeg -v error -y -i $OUT/nn_nomusic.mp4 -i $OUT/mix_pre_nn.wav -map 0:v:0 -map 1:a:0 -c:v copy -af "loudnorm=I=-14:TP=-2:LRA=11:$MI:linear=true" -c:a aac -b:a 256k -ar 48000 -ac 2 -shortest -movflags +faststart $OUT/NAJAA_LG_Subscribe_Peti_Ais_Promo_LUXE.mp4
rm -f $OUT/mix_pre_nn.wav $OUT/nn_nomusic.mp4
