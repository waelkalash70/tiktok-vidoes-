# Schneidet Take A (23:47 Teil 2) in Sätze und platziert sie einzeln (Stille = Spannung).
import json, subprocess
SRC = "build/take_a.mp3"
# id, text, seg_start, seg_end, platz_im_video, wort_start, wort_ende (Take-Zeit)
S = [("s1","Tag acht.",0.00,1.30,0.5,0.08,1.16),
     ("s2","Diesmal bin ich vorbereitet.",1.40,3.35,2.4,1.52,3.2),
     ("s3","Gestern stand jemand in dieser Ecke.",3.42,5.50,6.8,3.52,5.4),
     ("s4","Also halte ich die Kamera drauf.",5.58,7.62,10.4,5.68,7.48),
     ("s5","…Auf dem Display steht sie da.",7.70,9.70,17.0,7.752,9.56),
     ("s6","…Und jetzt ist sie weg.",9.74,11.40,24.4,9.83,11.24),
     ("s7","…sie ist hinter mir.",11.45,12.64,32.0,11.52,12.6)]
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
