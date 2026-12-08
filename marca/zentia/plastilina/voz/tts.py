import json,base64,urllib.request
V="GhR7VKlpqCgZ2eIm6cvV"
S=[
"Lo que nadie te cuenta de pasarte el día con el móvil.",
"Cuando bajas la cabeza, los músculos de la nuca tiran para sujetarla. Y cuanto más la bajas, más tiran.",
"Por la tarde, para mirar atrás con el coche, giras el cuerpo entero.",
"Y a las siete, la nuca pesa como una mochila.",
"Un masaje está genial... pero no puedes ir cada día.",
"Por eso existe esto: seis cabezales, calor constante y cuatro modos de masaje por impulsos.",
"Sin cables. Quince niveles: empiezas en el uno y subes a tu ritmo.",
"En el sofá, mientras ves la tele.",
"Y viene en pack de dos: uno para ti y otro para regalar.",
"Dos masajeadores por sesenta y nueve con noventa, con envío gratis. Pagas al recibirlo, y tienes treinta días para probarlo.",
"Pídelo ahora en el enlace.",
]
out=[]
for i,t in enumerate(S):
    prev=S[i-1] if i else None; nxt=S[i+1] if i+1<len(S) else None
    body={"text":t,"model_id":"eleven_multilingual_v2","voice_settings":{"stability":0.5,"similarity_boost":0.75,"style":0.2}}
    if prev: body["previous_text"]=prev
    if nxt: body["next_text"]=nxt
    req=urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{V}/with-timestamps?output_format=mp3_44100_128",data=json.dumps(body).encode(),headers={"Content-Type":"application/json"})
    d=json.load(urllib.request.urlopen(req))
    open(f"vo{i}.mp3","wb").write(base64.b64decode(d["audio_base64"]))
    out.append({"text":t,"al":d["alignment"]})
    print(i,d["alignment"]["character_end_times_seconds"][-1])
json.dump(out,open("vo.json","w"))
