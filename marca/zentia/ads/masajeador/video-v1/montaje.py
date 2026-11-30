import subprocess, os
W=os.path.dirname(os.path.abspath(__file__)); S=f"{W}/src"; O=f"{W}/out"; T=f"{W}/txt"
os.makedirs(O,exist_ok=True); os.makedirs(T,exist_ok=True)
F="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
def run(c): subprocess.run(c,check=True)
def txtfilter(name,text,size=74,y=300):
    parts=[]
    for i,line in enumerate(text.split("\n")):
        p=f"{T}/{name}_{i}.txt"; open(p,'w').write(line)
        parts.append(f"drawtext=fontfile={F}:textfile={p}:fontsize={size}:fontcolor=white:borderw=8:bordercolor=black:x=(w-text_w)/2:y={y}+{i}*{int(size*1.22)}")
    return ",".join(parts)
def seg(out,clip,ss,dur,text,audio_from=None):
    z=f"scale=w='1080*(1+0.05*t/{dur})':h=-2:eval=frame,crop=1080:1920:(iw-1080)/2:(ih-1920)/2,setsar=1"
    vf=z+","+txtfilter(out,text) if text else z
    a_in = audio_from or clip
    run(["ffmpeg","-v","error","-y","-ss",str(ss),"-t",str(dur),"-i",f"{S}/{clip}","-ss","0","-t",str(dur),"-i",f"{S}/{a_in}",
         "-map","0:v","-map","1:a","-vf",vf+",fps=30","-af","aresample=48000,volume=1.0","-c:v","libx264","-preset","medium","-crf","18","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-ar","48000","-ac","2",f"{O}/{out}.mp4"])
def still(out,img,dur,bg="white"):
    # imagen centrada con zoom suave + silencio
    run(["ffmpeg","-v","error","-y","-loop","1","-t",str(dur),"-i",img,"-f","lavfi","-t",str(dur),"-i","anullsrc=r=48000:cl=stereo",
         "-vf",f"scale=1080:-1,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:color=0x16244A,scale=w='1080*(1+0.04*t/{dur})':h=-2:eval=frame,crop=1080:1920:(iw-1080)/2:(ih-1920)/2,setsar=1,fps=30",
         "-c:v","libx264","-preset","medium","-crf","18","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-shortest",f"{O}/{out}.mp4"])
def endcard(out,dur=3.0):
    t1=txtfilter(out+"_a","Pack Navidad",size=96,y=210).replace("fontcolor=white:borderw=8:bordercolor=black","fontcolor=0x16244A:borderw=0")
    t2=txtfilter(out+"_b","2 por 69,90 €",size=130,y=1290).replace("fontcolor=white:borderw=8:bordercolor=black","fontcolor=0x16244A:borderw=0")
    t3=txtfilter(out+"_c","Pagas al recibirlo · Envío gratis",size=52,y=1480).replace("fontcolor=white:borderw=8:bordercolor=black","fontcolor=0x16244A:borderw=0")
    t4=txtfilter(out+"_d","Llega antes de Nochebuena",size=60,y=1600).replace("fontcolor=white:borderw=8:bordercolor=black","fontcolor=white:borderw=0:box=1:boxcolor=0x16244A:boxborderw=24")
    run(["ffmpeg","-v","error","-y","-f","lavfi","-t",str(dur),"-i","color=c=white:s=1080x1920:r=30","-loop","1","-t",str(dur),"-i",f"{W}/img/pack.jpg","-f","lavfi","-t",str(dur),"-i","anullsrc=r=48000:cl=stereo",
         "-filter_complex",f"[1]scale=860:-1[p];[0][p]overlay=(W-w)/2:360[v];[v]{t1},{t2},{t3},{t4},setsar=1[o]","-map","[o]","-map","2:a",
         "-c:v","libx264","-preset","medium","-crf","18","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-shortest",f"{O}/{out}.mp4"])
# segmentos
seg("a1","clip1.mp4",0.6,3.0,"POV: tu madre lleva\n20 años diciendo\n«ay, mi cuello»",audio_from="clip2.mp4")
seg("a2","clip2.mp4",0.0,2.8,"Así, su cuello carga\nhasta 27 kg")
seg("b2","clip2.mp4",0.0,3.0,"Así carga tu cuello\ncuando miras el móvil:\nhasta 27 kg")
seg("a3","clip3.mp4",0.2,3.4,"Este año, no le regales\notra bata")
seg("c3","clip3.mp4",0.2,3.4,"El regalo que tu madre\nSÍ va a usar")
seg("a4","clip4.mp4",0.2,3.3,"6 cabezales + calor\n15 min en el sofá")
still("cab",f"{W}/img/cab.jpg",1.2)
seg("a5","clip5.mp4",0.2,3.4,"Pack Navidad:\n1 para ella + 1 para ti")
endcard("end")
def concat(name,parts):
    lst=f"{O}/{name}.txt"; open(lst,'w').write("".join(f"file '{O}/{p}.mp4'\n" for p in parts))
    run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",lst,"-c:v","libx264","-preset","medium","-crf","19","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-movflags","+faststart",f"{O}/{name}.mp4"])
concat("ZN_video_A_pov-madre",["a1","a2","a3","a4","cab","a5","end"])
concat("ZN_video_B_27kg",["b2","a3","a4","cab","a5","end"])
concat("ZN_video_C_regalo",["c3","a4","cab","a5","end"])
