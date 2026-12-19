# Usciti Vivi (@uscitivivi)
Storie vere di sopravvivenza. Per ogni storia: carosello 1-7.jpg (1080x1350), reel.mp4 (1080x1920), copertina.jpg, didascalie.txt.

Modelli: `modelli/font.py` crea i caratteri, `run.py r` disegna il Reel (p.mp4), `au.py` l'audio (a.wav), `car.py` il carosello. Servono cairocffi, opencv, scipy e ffmpeg.

Per le storie nuove usare `modelli/motore`: un file per storia (m33, a13, s16), poi `UV=<storia> python3 run.py still s.png` per il controllo, `run.py r` per il video, `car.py <storia>`, `au.py <storia>` e `pack.sh`.

## Regole per i testi
- Le persone si possono nominare: solo fatti, nessun giudizio su di loro.
- Niente accuse o dubbi sull'onestà di persone identificabili, nemmeno citando altri.
- Solo fatti pubblicati da più fonti; ciò che viene solo dal protagonista si scrive "racconterà di...".
- Niente domande del tipo "gli credi?". Domande solo su cosa farebbe chi guarda.
- Niente foto, volti riconoscibili, marchi, musica o testi altrui. Figure stilizzate e audio originale.
- Niente dettagli intimi o su salute mentale. Rispetto per vittime e familiari.
- Casi con processi aperti o colpevoli presunti: esclusi.

## Calendario
Un Reel al giorno alle 18:30, con il carosello della stessa storia alle 18:00. Il Reel racconta tutta la storia da solo e non rimanda al post: i caroselli quasi non raggiungono chi non segue il profilo. Finale: "Seguici e mandalo a un amico."

## Inizio dei Reel
I primi 3 secondi decidono tutto: con un paesaggio calmo il 57-65% salta il video. Ogni Reel parte con 1,7 secondi forti (addhook in lib.py): il momento più drammatico, ingrandito e in movimento, con 2-3 righe grandi già visibili dal primo fotogramma. La copertina è presa a 1,1 secondi.
