set -e
P=/home/claude/dossier-insolito/usciti-vivi
go(){ k=$1; d=$P/$2; n="$3"; mkdir -p $d
I=$(ffmpeg -hide_banner -i $k.wav -af loudnorm=I=-15:TP=-1.5:print_format=json -f null - 2>&1 | python3 -c "import sys,json;s=sys.stdin.read();j=json.loads(s[s.rindex('{'):s.rindex('}')+1]);print(f\"measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}\")")
ffmpeg -v error -y -i $k.mp4 -i $k.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-15:TP=-1.5:$I" -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart $d/reel.mp4
ffmpeg -v error -y -ss 2.6 -i $d/reel.mp4 -frames:v 1 -q:v 2 $d/copertina.jpg
for i in 1 2 3 4 5 6 7; do cp "../consegna/Carosello $n/$n $i.jpg" $d/$i.jpg; done
ffprobe -v error -show_entries format=duration,size -of csv=p=0 $d/reel.mp4; }
cd /home/claude/dossier-insolito && git pull -q --ff-only; cd /home/claude/uv
go m33 minatori-cile-2010 "Minatori Cile"; go a13 apollo-13-1970 "Apollo 13"; go s16 shackleton-1916 "Shackleton"
