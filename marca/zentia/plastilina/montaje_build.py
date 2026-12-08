import subprocess,os
F="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
R="/home/user/maison-nacar-ops/marca/zentia/plastilina/"
segs=[
 ("vid","clip1_0.mp4",0,3.0,1.0,"Lo que nadie te cuenta de pasarte el día con el móvil."),
 ("vid","clip2_0.mp4",0,4.0,1.25,"Cuando bajas la cabeza, los músculos de la nuca tiran para sujetarla."),
 ("vid","clip3b_0.mp4",0,4.0,1.0,"Por la tarde, para mirar atrás con el coche, giras el cuerpo entero."),
 ("img","esc4_0.png",None,3.2,None,"Y a las siete, la nuca pesa como una mochila."),
 ("vid","c_esc5_0.mp4",0,3.5,1.0,"Un masaje está genial… pero no puedes ir cada día."),
 ("img","p6_0.png",None,3.8,None,"Por eso existe esto: seis cabezales, calor constante y cuatro modos de masaje por impulsos."),
 ("img","p7c_0.png",None,3.6,None,"Sin cables. Quince niveles: empiezas en el uno y subes a tu ritmo."),
 ("vid","c_esc8_0.mp4",0,3.0,1.0,"En el sofá, mientras ves la tele."),
 ("vid","c_esc9b_0.mp4",0,3.6,1.0,"Y viene en pack de dos: uno para ti y otro para regalar."),
 ("img","esc9_0.png",None,5.5,None,"2 masajeadores por 69,90 €. Envío gratis. Pagas al recibirlo. 30 días para probarlo."),
 ("end",None,None,3.0,None,"Pídelo antes del [FECHA] y llega antes de Reyes"),
]
from PIL import Image
im=Image.open(R+"producto_referencia_6vistas.jpg").crop((0,0,460,384)); im.save("prodcrop.png")
out=[]
for i,(t,src,ss,dur,slow,txt) in enumerate(segs):
    tf=f"seg/t{i}.txt"; open(tf,'w').write(txt)
    sub=(f"drawbox=x=0:y=ih*0.74:w=iw:h=ih*0.14:color=black@0.45:t=fill,"
         f"drawtext=fontfile={F}:textfile={tf}:fontcolor=white:fontsize=34:line_spacing=8:"
         f"x=(w-text_w)/2:y=h*0.745+10:borderw=2:bordercolor=black@0.6")
    # wrap text manually
    words=txt.split();lines=[];cur=""
    for w in words:
        if len(cur)+len(w)>30: lines.append(cur.strip());cur=""
        cur+=w+" "
    lines.append(cur.strip()); open(tf,'w').write("\n".join(lines))
    o=f"seg/s{i}.mp4";out.append(o)
    base=["ffmpeg","-v","error","-y"]
    n=int(dur*24)
    if t=="vid":
        vf=f"trim=0:{dur/slow},setpts=PTS*{slow},scale=720:1280,setsar=1,fps=24,{sub}"
        cmd=base+["-i",src,"-vf",vf,"-t",str(dur)]
    elif t=="img":
        vf=f"scale=1440:2560:force_original_aspect_ratio=increase,crop=1440:2560,zoompan=z='1+0.0015*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=720x1280:fps=24,{sub}"
        cmd=base+["-loop","1","-i",src,"-vf",vf,"-frames:v",str(n)]
    elif t in("sq","prod"):
        vf=(f"split[a][b];[a]scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,boxblur=20[bg];"
            f"[b]scale=720:-1,zoompan=z='1+0.0012*on':d={n}:s=720x{ '720' if t=='sq' else '600'}:fps=24[fg];"
            f"[bg][fg]overlay=(W-w)/2:(H-h)/2-80,{sub}")
        if t=="prod": vf=vf.replace("boxblur=20","boxblur=20,eq=brightness=0.25")
        cmd=base+["-loop","1","-i",src,"-filter_complex",vf,"-frames:v",str(n)]
    else:
        vf=(f"color=c=0x16244A:s=720x1280:d={dur}:r=24,drawtext=fontfile={F}:text='ZENTIA':fontcolor=white:fontsize=64:x=(w-text_w)/2:y=h*0.35,"
            f"drawtext=fontfile={F}:textfile={tf}:fontcolor=white:fontsize=36:line_spacing=10:x=(w-text_w)/2:y=h*0.5,"
            f"drawtext=fontfile={F}:text='Animación creada con IA':fontcolor=white@0.7:fontsize=22:x=(w-text_w)/2:y=h*0.9")
        cmd=base+["-f","lavfi","-i",vf,"-t",str(dur)]
    cmd+=["-an","-c:v","libx264","-pix_fmt","yuv420p","-r","24",o]
    r=subprocess.run(cmd,capture_output=True,text=True)
    if r.returncode: print(i,r.stderr[-600:])
open("seg/list.txt","w").write("".join(f"file '{os.path.abspath(o)}'\n" for o in out))
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i","seg/list.txt","-c","copy","borrador_v3.mp4"])
print(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0","borrador_v3.mp4"],capture_output=True,text=True).stdout)
