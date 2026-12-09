import json,subprocess,os
VO="/tmp/claude-0/s/187613835411/scratchpad/voz/"
F="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
import sys
H=sys.argv[1]
vo=json.load(open(VO+"vo.json"))
vo[0]=json.load(open(VO+f"vo_{H}.json"))
vis=[("vid",f"c_{H}_0.mp4"),("vid","clip2_0.mp4"),("vid","clip3b_0.mp4"),("img","esc4_0.png"),("vid","c_esc5_0.mp4"),
     ("img","p6_0.png"),("img","p7c_0.png"),("vid","c_esc8_0.mp4"),("vid","c_esc9b_0.mp4"),("img","esc9_0.png"),("end",None)]
maps={0:{"cinco":"5","veinte":"20","treinta":"30"},5:{"seis":"6","cuatro":"4"},6:{"Quince":"15"},9:{"Dos":"2","treinta":"30"}}
def words(i):
    al=vo[i]["al"];ch=al["characters"];st=al["character_start_times_seconds"];en=al["character_end_times_seconds"]
    W=[];cur="";s=None
    for c,a,b in zip(ch,st,en):
        if c==" ":
            if cur: W.append([cur,s,e]);cur=""
            continue
        if not cur: s=a
        cur+=c;e=b
    if cur: W.append([cur,s,e])
    m=maps.get(i,{})
    for w in W:
        k=w[0].strip(".,:;!?…")
        if k in m: w[0]=w[0].replace(k,m[k])
    if i==6:
        for j in range(1,len(W)):
            if W[j][0].startswith("uno") and W[j-1][0]=="el": W[j][0]=W[j][0].replace("uno","1")
    if i==9:
        t=[w[0] for w in W]; j=t.index("sesenta")
        W[j:j+5]=[["69,90 €,",W[j][1],W[j+4][2]]]
    return W
segs=[];t0=0;ass=[]
for i,(typ,src) in enumerate(vis):
    adur=vo[i]["al"]["character_end_times_seconds"][-1]
    dur=round(max(adur+0.35,2.5),2)
    segs.append((typ,src,dur,t0))
    W=words(i)
    # chunks
    ch=[];cur=[]
    for w in W:
        cur.append(w)
        if sum(len(x[0])+1 for x in cur)>=17 or w[0][-1] in ".,:…": ch.append(cur);cur=[]
    if cur: ch.append(cur)
    for c in ch:
        for k,w in enumerate(c):
            a=t0+w[1]; b=t0+(c[k+1][1] if k+1<len(c) else w[2]+0.12)
            txt="{\\an5\\pos(360,1000)\\q2}"+" ".join(("{\\c&H00E1FF&}"+x[0]+"{\\c&HFFFFFF&}") if x is w else x[0] for x in c)
            ass.append((a,b,txt))
    t0+=dur
def ts(x):
    h=int(x//3600);m=int(x%3600//60);s=x%60;return f"{h}:{m:02d}:{s:05.2f}"
hdr="""[Script Info]
ScriptType: v4.00+
PlayResX: 720
PlayResY: 1280
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: D,DejaVu Sans,54,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,5,2,2,50,50,300,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ass.sort(key=lambda e:e[0])
ass=[(a,min(b,ass[k+1][0]) if k+1<len(ass) else b,t) for k,(a,b,t) in enumerate(ass)]
open(f"subs_{H}.ass","w").write(hdr+"".join(f"Dialogue: 0,{ts(a)},{ts(b)},D,,0,0,0,,{t}\n" for a,b,t in ass))
os.makedirs(f"fin_{H}",exist_ok=True);parts=[]
for i,(typ,src,dur,_) in enumerate(segs):
    o=f"fin_{H}/s{i}.mp4";parts.append(o);n=int(round(dur*24))
    b=["ffmpeg","-v","error","-y"]
    if typ=="vid":
        sl=min(max(dur/4.0,1.0),1.5)
        vf=f"setpts=PTS*{sl},scale=720:1280,setsar=1,fps=24,tpad=stop_mode=clone:stop_duration=5,trim=0:{dur}"
        cmd=b+["-i",src,"-vf",vf]
    elif typ=="img":
        extra=""
        if i==9:
            extra+=",drawbox=x=60:y=ih*0.165:w=iw-120:h=ih*0.135:color=0x16244A@0.88:t=fill"
            for k,(txt,y,fs) in enumerate([("2 masajeadores · 69,90 €",0.18,44),("Envío gratis · Pagas al recibirlo",0.232,30),("30 días para probarlo",0.265,30)]):
                tf=f"fin_{H}/o{k}.txt";open(tf,"w").write(txt)
                extra+=f",drawtext=fontfile={F}:textfile={tf}:fontcolor=white:fontsize={fs}:x=(w-text_w)/2:y=h*{y}"
        vf=f"scale=1440:2560:force_original_aspect_ratio=increase,crop=1440:2560,zoompan=z='1+0.0012*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=720x1280:fps=24{extra}"
        cmd=b+["-loop","1","-i",src,"-vf",vf,"-frames:v",str(n)]
    else:
        open(f"fin_{H}/e.txt","w").write("Pídelo en el enlace")
        vf=(f"color=c=0x16244A:s=720x1280:d={dur}:r=24,drawtext=fontfile={F}:text='ZENTIA':fontcolor=white:fontsize=72:x=(w-text_w)/2:y=h*0.36,"
            f"drawtext=fontfile={F}:textfile=fin_{H}/e.txt:fontcolor=white:fontsize=40:x=(w-text_w)/2:y=h*0.46,"
            f"drawtext=fontfile={F}:text='Animación creada con IA':fontcolor=white@0.75:fontsize=24:x=(w-text_w)/2:y=h*0.62")
        cmd=b+["-f","lavfi","-i",vf,"-t",str(dur)]
    cmd+=["-an","-c:v","libx264","-pix_fmt","yuv420p","-r","24",o]
    r=subprocess.run(cmd,capture_output=True,text=True)
    if r.returncode: print(i,r.stderr[-500:])
open(f"fin_{H}/list.txt","w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in parts))
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",f"fin_{H}/list.txt","-c","copy",f"fin_{H}/video.mp4"])
# audio
ain=[];flt=""
for i,(typ,src,dur,_) in enumerate(segs):
    ain+=["-i",VO+(f"vo_{H}.mp3" if i==0 else f"vo{i}.mp3")]; flt+=f"[{i}:a]aresample=44100,apad,atrim=0:{dur}[a{i}];"
flt+="".join(f"[a{i}]" for i in range(len(segs)))+f"concat=n={len(segs)}:v=0:a=1,loudnorm=I=-14:TP=-1.5[a]"
subprocess.run(["ffmpeg","-v","error","-y"]+ain+["-filter_complex",flt,"-map","[a]","-c:a","aac","-b:a","160k",f"fin_{H}/audio.m4a"])
subprocess.run(["ffmpeg","-v","error","-y","-i",f"fin_{H}/video.mp4","-i",f"fin_{H}/audio.m4a","-vf",f"ass=subs_{H}.ass","-c:v","libx264","-crf","20","-pix_fmt","yuv420p","-c:a","copy","-shortest",f"ZN_plastilina_gancho_{H}.mp4"])
print(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"ZN_plastilina_gancho_{H}.mp4"],capture_output=True,text=True).stdout, t0)
