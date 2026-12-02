# Schneidet Take A in Sätze und platziert sie einzeln (Stille = Spannung).
import json, subprocess
SRC = "build/take_a.mp3"
# id, text, seg_start, seg_end, platz_im_video, wort_start, wort_ende (Take-Zeit)
S = [("s1","Nicht schon wieder.",0.00,1.70,0.6,0.133,1.56),
     ("s2","Gleiche Uhrzeit. Gleiche Nachricht.",1.75,4.90,2.8,1.92,4.88),
     ("s3","Gleich klingelt es.",5.05,6.55,10.0,5.267,6.52),
     ("s4","Drei… zwei… eins.",6.70,9.50,11.6,6.867,9.44),
     ("s5","Letztes Mal hab ich sie aufgemacht.",9.60,11.60,17.8,9.76,11.52),
     ("s6","…Niemand da?",11.75,12.90,24.8,11.874,12.84),
     ("s7","…das ist neu.",13.15,14.40,33.8,13.326,14.32)]
inp, fil, mix = ["-i", SRC], [], []
for i,(id_,t,a,b,p,ws,we) in enumerate(S):
    d = b - a; ms = int(p*1000)
    fil.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={d-0.06:.3f}:d=0.06,adelay={ms}|{ms}[v{i}]")
    mix.append(f"[v{i}]")
fil.append("".join(mix)+f"amix=inputs={len(S)}:normalize=0,apad=whole_dur=40,loudnorm=I=-15:TP=-1.5:LRA=11[out]")
subprocess.run(["ffmpeg","-v","error","-y",*inp,"-filter_complex",";".join(fil),"-map","[out]","-ar","48000","-ac","2","assets/audio/voice.wav"],check=True)
sent = [{"id":id_,"text":t,"start":round(ws-a+p,3),"end":round(we-a+p,3)} for id_,t,a,b,p,ws,we in S]
json.dump({"lead":0.0,"sentences":sent}, open("build/sentences_story.json","w"), ensure_ascii=False, indent=1)
print(json.dumps(sent, ensure_ascii=False))
