set -e
export EN_BRAND="Real Survivor Stories"
P=/home/claude/dossier-insolito/real-survivor-stories
declare -A S=([m33]=chile-miners-2010 [a13]=apollo-13-1970 [s16]=shackleton-1916 [an72]=andes-1972 [ok13]=harrison-okene-2013 [ada23]=ada-blackjack-1923 [th18]=thai-cave-2018 [pl42]=poon-lim-1942 [js85]=joe-simpson-1985)
declare -A NM=([m33]="Minatori Cile" [a13]="Apollo 13" [s16]="Shackleton" [an72]="Ande 1972" [ok13]="Harrison Okene" [ada23]="Ada Blackjack" [th18]="Grotta Thailandia" [pl42]="Poon Lim" [js85]="Joe Simpson")
rend(){ k=$1; UV=en_$k python3 run.py r >/dev/null 2>&1; }
true
for k in "${!S[@]}"; do d=$P/${S[$k]}; mkdir -p $d; n="EN ${NM[$k]}"
 I=$(ffmpeg -hide_banner -i en_$k.wav -af loudnorm=I=-15:TP=-1.5:print_format=json -f null - 2>&1 | python3 -c "import sys,json;s=sys.stdin.read();j=json.loads(s[s.rindex('{'):s.rindex('}')+1]);print(f\"measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}\")")
 ffmpeg -v error -y -i en_$k.mp4 -i en_$k.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-15:TP=-1.5:$I" -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart $d/reel.mp4
 ffmpeg -v error -y -ss 1.1 -i $d/reel.mp4 -frames:v 1 -q:v 2 $d/cover.jpg
 for i in 1 2 3 4 5 6 7; do cp "../consegna/Carosello $n/$n $i.jpg" $d/$i.jpg; done
 grep "^$k|" en_captions.txt | cut -d'|' -f2 > $d/caption.txt
 echo "$k $(ffprobe -v error -show_entries format=duration,size -of csv=p=0 $d/reel.mp4)"
done
echo ALLDONE
