import json,base64,urllib.request
V="30jLfQdV8RTduXvosh02"
S=[
"Me han escrito que esto es una estafa.",
"Y que da calambrazos.",
"Normal: si compraste uno de esos que solo vibran, acabó en un cajón.",
"Este no vibra: lleva impulsos de verdad, calor constante y seis cabezales.",
"¿Calambrazos? El hormigueo se nota, sí. Por eso tiene quince niveles y empiezas en el uno.",
"Quince minutos en el sofá, mientras ves la tele.",
"¿Y si es una estafa? No pagas nada hasta tenerlo en la mano. Y si no te convence, tienes treinta días.",
"Dos por sesenta y nueve con noventa: uno para ti y otro para regalar.",
"Sale mañana mismo. Pídelo hoy.",
]
out=[]
for i,t in enumerate(S):
    prev=S[i-1] if i else None; nxt=S[i+1] if i+1<len(S) else None
    body={"text":t,"model_id":"eleven_multilingual_v2","voice_settings":{"stability":0.4,"similarity_boost":0.8,"style":0.35,"use_speaker_boost":True,"speed":1.15}}
    if prev: body["previous_text"]=prev
    if nxt: body["next_text"]=nxt
    req=urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{V}/with-timestamps?output_format=mp3_44100_128",data=json.dumps(body).encode(),headers={"Content-Type":"application/json"})
    d=json.load(urllib.request.urlopen(req))
    open(f"vo{i}.mp3","wb").write(base64.b64decode(d["audio_base64"]))
    out.append({"text":t,"al":d["alignment"]})
    print(i,d["alignment"]["character_end_times_seconds"][-1])
json.dump(out,open("vo.json","w"))
