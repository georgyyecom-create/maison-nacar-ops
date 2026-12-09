import json,subprocess,os
U="/root/.claude/uploads/81ed3657-12e7-5ead-8d0c-690a2d629555/"
C="/home/user/maison-nacar-ops/marca/zentia/clips_ia/"
F="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FORM=[f for f in os.listdir("vid2")][0]
vo=json.load(open("vo.json"))
# (tipo, fuente, inicio)
vis=[("rec",U+"4dadbac6-IMG_8847.mov",0.5),("rec",U+"4dadbac6-IMG_8847.mov",5.0),("vid",C+"clip_1_cajon.mp4",0),("still","/tmp/claude-0/s/187613835411/scratchpad/clips/c2_producto_0.png",0),
     ("vid",C+"clip_3_manos.mp4",0),("vid",C+"clip_4_sofa.mp4",0),("mix",None,0),("vid",C+"clip_5_regalo.mp4",0),("end",None,0)]
cap={0:"«ESTAFA, no funcionan»",1:"«Cuidado con los calambrazos»"}
maps={3:{"seis":"6"},4:{"quince":"15","uno":"1"},5:{"Quince":"15"},6:{"treinta":"30"},7:{"Dos":"2"}}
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
    if i==7:
        t=[w[0] for w in W]; j=t.index("sesenta"); W[j:j+5]=[["69,90 €:",W[j][1],W[j+4][2]]]
    return W
SC="scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,fps=30,setsar=1"
def run(a): subprocess.run(a,check=True)
os.makedirs("seg",exist_ok=True);ass=[];t0=0;parts=[];auds=[]
for i,(typ,src,st) in enumerate(vis):
    adur=vo[i]["al"]["character_end_times_seconds"][-1];dur=round(adur+0.4,2)
    out=f"seg/s{i}.mp4";extra=""
    if i in cap:
        extra=f",drawbox=x=40:y=170:w=640:h=110:color=0xC0392B@0.92:t=fill,drawtext=fontfile={F}:text='{cap[i]}':fontcolor=white:fontsize=34:x=(w-text_w)/2:y=208"
    if typ=="rec":
        run(["ffmpeg","-v","error","-y","-ss",str(st),"-i",src,"-t",str(dur),"-vf",SC+",tpad=stop_mode=clone:stop_duration=3"+extra,"-t",str(dur),"-an","-c:v","libx264","-pix_fmt","yuv420p",out])
    elif typ=="vid":
        f=min(1.5,max(1.0,dur/4.0))
        run(["ffmpeg","-v","error","-y","-i",src,"-vf",f"setpts={f}*PTS,"+SC+",tpad=stop_mode=clone:stop_duration=5"+extra,"-t",str(dur),"-an","-c:v","libx264","-pix_fmt","yuv420p",out])
    elif typ=="still":
        n=int(dur*30)
        run(["ffmpeg","-v","error","-y","-loop","1","-i",src,"-vf",f"scale=1440:2560:force_original_aspect_ratio=increase,crop=1440:2560,zoompan=z='1+0.10*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=720x1280:fps=30,setsar=1"+extra,"-frames:v",str(n),"-c:v","libx264","-pix_fmt","yuv420p",out])
    elif typ=="seq":
        (s1,f1,r1),(s2,f2,r2)=src;a=round(4*f1,2);b=dur-a
        run(["ffmpeg","-v","error","-y","-i",s1,"-i",s2,"-filter_complex",
             f"[0:v]setpts={f1}*PTS,{SC}[a];[1:v]{'reverse,' if r2 else ''}setpts={f2}*PTS,{SC},tpad=stop_mode=clone:stop_duration=4,trim=0:{b},setpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=1[v];[v]null{extra}[o]",
             "-map","[o]","-t",str(dur),"-an","-c:v","libx264","-pix_fmt","yuv420p",out])
    elif typ=="mix":
        a=2.3;b=round(dur-a,2)
        run(["ffmpeg","-v","error","-y","-i",C+"clip_6_repartidor.mp4","-loop","1","-i","form_tall.png","-filter_complex",
             f"[0:v]trim=0:{a},setpts=PTS-STARTPTS,{SC}[a];[1:v]crop=720:1280:0:'min(2376-1280,max(0,(t-0.6)/({b}-1.2)*(2376-1280)))',fps=30,setsar=1,trim=0:{b},setpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=1[v];[v]null{extra}[o]",
             "-map","[o]","-t",str(dur),"-an","-c:v","libx264","-pix_fmt","yuv420p",out])
    else:
        n=int(dur*30)
        run(["ffmpeg","-v","error","-y","-loop","1","-i","endcard.png","-vf",f"scale=1440:2560,zoompan=z='1+0.04*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=720x1280:fps=30,setsar=1","-frames:v",str(n),"-c:v","libx264","-pix_fmt","yuv420p",out])
    parts.append(out)
    run(["ffmpeg","-v","error","-y","-i",f"vo{i}.mp3","-af",f"apad,atrim=0:{dur}","-ar","44100","-ac","2",f"seg/a{i}.wav"]);auds.append(f"seg/a{i}.wav")
    W=words(i);ch=[];cur=[]
    for w in W:
        cur.append(w)
        if sum(len(x[0])+1 for x in cur)>=17 or w[0][-1] in ".,:…": ch.append(cur);cur=[]
    if cur: ch.append(cur)
    if i!=8:
      for c in ch:
        for k,w in enumerate(c):
            a=t0+w[1]; b=t0+(c[k+1][1] if k+1<len(c) else w[2]+0.12)
            ass.append((a,b,"{\\an5\\pos(360,860)\\q2}"+" ".join(("{\\c&H00E1FF&}"+x[0]+"{\\c&HFFFFFF&}") if x is w else x[0] for x in c)))
    t0+=dur
def ts(x): return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
hdr=open("/tmp/claude-0/s/187613835411/scratchpad/clay/final2.py").read().split('hdr="""')[1].split('"""')[0]
ass.sort(key=lambda e:e[0]);ass=[(a,min(b,ass[k+1][0]) if k+1<len(ass) else b,t) for k,(a,b,t) in enumerate(ass)]
open("subs.ass","w").write(hdr+"".join(f"Dialogue: 0,{ts(a)},{ts(b)},D,,0,0,0,,{t}\n" for a,b,t in ass))
open("l.txt","w").write("".join(f"file '{p}'\n" for p in parts))
run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i","l.txt","-c","copy","v.mp4"])
run(["ffmpeg","-v","error","-y"]+sum([["-i",a] for a in auds],[])+["-filter_complex","".join(f"[{k}:a]" for k in range(len(auds)))+f"concat=n={len(auds)}:v=0:a=1,loudnorm=I=-14[a]","-map","[a]","a.wav"])
run(["ffmpeg","-v","error","-y","-i","v.mp4","-i","a.wav","-vf","ass=subs.ass","-c:v","libx264","-crf","20","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-shortest","ZN_comentarios_v4.mp4"])
print("ok",t0)
