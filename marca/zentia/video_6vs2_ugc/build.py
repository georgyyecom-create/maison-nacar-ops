import json,subprocess,os
C="/home/user/maison-nacar-ops/marca/zentia/clips_ia/"
END="/home/user/maison-nacar-ops/marca/zentia/video_comentarios/endcard.png"
vo=json.load(open("vo.json"))
vis=[("vid","c_u1_0.mp4"),("vid","c_u2_0.mp4"),("vid","c_u3_0.mp4"),("vid",C+"clip_3_manos.mp4"),("vid",C+"clip_4_sofa.mp4"),("end",END)]
maps={0:{"dos":"2","seis":"6"},1:{"dos":"2"},2:{"seis":"6","dos":"2"},3:{"quince":"15","uno":"1"},4:{"Quince":"15"}}
def words(i):
    al=vo[i]["al"];W=[];cur="";s=None
    for c,a,b in zip(al["characters"],al["character_start_times_seconds"],al["character_end_times_seconds"]):
        if c==" ":
            if cur: W.append([cur,s,e]);cur=""
            continue
        if not cur: s=a
        cur+=c;e=b
    if cur: W.append([cur,s,e])
    for w in W:
        k=w[0].strip(".,:;!?…")
        if k in maps.get(i,{}): w[0]=w[0].replace(k,maps[i][k])
    if i==5:
        t=[w[0] for w in W]; j=t.index("sesenta"); W[j:j+5]=[["69,90 €.",W[j][1],W[j+4][2]]]
    return W
SC="scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,fps=30,setsar=1"
def run(a): subprocess.run(a,check=True)
os.makedirs("seg",exist_ok=True);ass=[];t0=0;parts=[];auds=[]
for i,(typ,src) in enumerate(vis):
    dur=round(vo[i]["al"]["character_end_times_seconds"][-1]+0.35,2);out=f"seg/s{i}.mp4"
    if typ=="vid":
        f=min(1.4,max(1.0,dur/4.0))
        run(["ffmpeg","-v","error","-y","-i",src,"-vf",f"setpts={f}*PTS,"+SC+",tpad=stop_mode=clone:stop_duration=5","-t",str(dur),"-an","-c:v","libx264","-pix_fmt","yuv420p",out])
    else:
        n=int(dur*30)
        run(["ffmpeg","-v","error","-y","-loop","1","-i",src,"-vf",f"scale=1440:2560,zoompan=z='1+0.04*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=720x1280:fps=30,setsar=1","-frames:v",str(n),"-c:v","libx264","-pix_fmt","yuv420p",out])
    parts.append(out)
    run(["ffmpeg","-v","error","-y","-i",f"vo{i}.mp3","-af",f"apad,atrim=0:{dur}","-ar","44100","-ac","2",f"seg/a{i}.wav"]);auds.append(f"seg/a{i}.wav")
    if i!=5:
        W=words(i);ch=[];cur=[]
        for w in W:
            cur.append(w)
            if sum(len(x[0])+1 for x in cur)>=17 or w[0][-1] in ".,:…": ch.append(cur);cur=[]
        if cur: ch.append(cur)
        for c in ch:
            for k,w in enumerate(c):
                a=t0+w[1]; b=t0+(c[k+1][1] if k+1<len(c) else w[2]+0.12)
                ass.append((a,b,"{\\an5\\pos(360,860)\\q2}"+" ".join(("{\\c&H00E1FF&}"+x[0]+"{\\c&HFFFFFF&}") if x is w else x[0] for x in c)))
    t0+=dur
def ts(x): return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
hdr=open("../clay/final2.py").read().split('hdr="""')[1].split('"""')[0]
ass.sort(key=lambda e:e[0]);ass=[(a,min(b,ass[k+1][0]) if k+1<len(ass) else b,t) for k,(a,b,t) in enumerate(ass)]
open("subs.ass","w").write(hdr+"".join(f"Dialogue: 0,{ts(a)},{ts(b)},D,,0,0,0,,{t}\n" for a,b,t in ass))
open("l.txt","w").write("".join(f"file '{p}'\n" for p in parts))
run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i","l.txt","-c","copy","v.mp4"])
run(["ffmpeg","-v","error","-y"]+sum([["-i",a] for a in auds],[])+["-filter_complex","".join(f"[{k}:a]" for k in range(len(auds)))+f"concat=n={len(auds)}:v=0:a=1,loudnorm=I=-14[a]","-map","[a]","a.wav"])
run(["ffmpeg","-v","error","-y","-i","v.mp4","-i","a.wav","-vf","ass=subs.ass","-c:v","libx264","-crf","20","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-shortest","ZN_6vs2_ugc_v1.mp4"])
print("ok",t0)
