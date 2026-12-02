import subprocess, os, json
from PIL import ImageFont
W=os.path.dirname(os.path.abspath(__file__)); S=f"{W}/src"; O=f"{W}/out3"; T=f"{W}/txt3"; V=f"{W}/voz2"
os.makedirs(O,exist_ok=True); os.makedirs(T,exist_ok=True)
F="/usr/share/fonts/opentype/inter/Inter-Bold.otf"
def run(c): subprocess.run(c,check=True)
def dur(p): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p]))
def fit(lines,start=66,maxw=720,floor=26):
    s=start
    while s>floor:
        f=ImageFont.truetype(F,s)
        if max(f.getlength(l) for l in lines)<=maxw: return s
        s-=2
    return floor
def txt(name,text,y=260,start=66):
    lines=text.split("\n"); size=fit(lines,start); out=[]
    for i,l in enumerate(lines):
        p=f"{T}/{name}_{i}.txt"; open(p,'w').write(l)
        out.append(f"drawtext=fontfile={F}:textfile={p}:fontsize={size}:fontcolor=white:borderw=8:bordercolor=black:shadowx=0:shadowy=2:shadowcolor=black@0.35:x=(w-text_w)/2:y={y}+{i}*{int(size*1.25)}")
    return ",".join(out)
ZOOM="scale=w='1080*(1+0.05*t/{d})':h=-2:eval=frame,crop=1080:1920:(iw-1080)/2:(ih-1920)/2,setsar=1,fps=30"
def seg(name,clip,ss,d,text):
    vf=ZOOM.format(d=d)+","+txt(name,text)
    run(["ffmpeg","-v","error","-y","-ss",str(ss),"-t",str(d),"-i",f"{S}/{clip}","-an","-vf",vf,"-c:v","libx264","-preset","medium","-crf","18","-pix_fmt","yuv420p",f"{O}/{name}.mp4"])
def endcard(name,d):
    vf=("scale=1080:-2,crop=1080:1920:0:(ih-1920)/2,"+ZOOM.format(d=d)+","
        +txt(name+"a","2 por 69,90 €",y=250,start=110)+","
        +txt(name+"b","Pagas al recibirlo · Envío gratis",y=400,start=52)+","
        +txt(name+"c","Llega antes de Nochebuena",y=470,start=52))
    run(["ffmpeg","-v","error","-y","-loop","1","-t",str(d),"-i",f"{W}/img/cierre.jpg","-vf",vf,"-c:v","libx264","-preset","medium","-crf","18","-pix_fmt","yuv420p",f"{O}/{name}.mp4"])
def segdur(v,cap): return round(min(max(dur(f"{V}/{v}.wav")+0.35,2.4),cap),2)
# (nombre, clip, inicio, voz, texto, máximo)
P={
 "a1":("clip1.mp4",0.6,"v1","POV: tu madre lleva\n20 años diciendo\n«ay, mi cuello»",7.0),
 "a2":("clip2.mp4",0.0,"v2","Así, su cuello carga\nhasta 27 kg",7.0),
 "b2":("clip2.mp4",0.0,"v2b","Así carga tu cuello\ncuando miras el móvil:\nhasta 27 kg",7.0),
 "a3":("clip3.mp4",0.1,"v3","Este año, no le regales\notra bata",3.8),
 "c3":("clip3.mp4",0.1,"v3c","El regalo que tu madre\nSÍ va a usar",3.8),
 "a4":("clip4.mp4",0.0,"v4","6 cabezales + calor\n15 min en el sofá",3.92),
 "a5":("clip5.mp4",0.1,"v5","Pack Navidad:\n1 para ella + 1 para ti",3.8),
}
D={}
for k,(c,ss,v,t,cap) in P.items():
    D[k]=segdur(v,cap); seg(k,c,ss,D[k],t)
D["end"]=round(dur(f"{V}/v6.wav")+0.6,2); endcard("end",D["end"])
VO={k:P[k][2] for k in P}; VO["end"]="v6"
def build(name,parts):
    lst=f"{O}/{name}.txt"; open(lst,'w').write("".join(f"file '{O}/{p}.mp4'\n" for p in parts))
    run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",lst,"-c","copy",f"{O}/{name}_v.mp4"])
    total=sum(D[p] for p in parts)
    ins=["-i",f"{O}/{name}_v.mp4","-i",f"{W}/img/musica.wav"]; flt=[]; labels=[]; t=0
    for i,p in enumerate(parts):
        ins+=["-i",f"{V}/{VO[p]}.wav"]; ms=int((t+0.12)*1000)
        flt.append(f"[{i+2}:a]aresample=48000,adelay={ms}|{ms},apad[v{i}]"); labels.append(f"[v{i}]"); t+=D[p]
    flt.append(f"[1:a]aresample=48000,atrim=0:{total},volume=0.11,afade=t=in:d=0.5,afade=t=out:st={total-0.8}:d=0.8[m]")
    flt.append(f"{''.join(labels)}amix=inputs={len(parts)}:normalize=0[vo]")
    flt.append(f"[vo]volume=1.6[vo2];[m][vo2]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
    run(["ffmpeg","-v","error","-y",*ins,"-filter_complex",";".join(flt),"-map","0:v","-map","[a]","-c:v","copy","-c:a","aac","-b:a","192k","-ar","48000","-t",str(total),"-movflags","+faststart",f"{O}/{name}.mp4"])
    print(name,round(total,2))
build("ZN_video_A_pov-madre",["a1","a2","a3","a4","a5","end"])
build("ZN_video_B_27kg",["b2","a3","a4","a5","end"])
build("ZN_video_C_regalo",["c3","a4","a5","end"])
