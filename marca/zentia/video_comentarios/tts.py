import json,base64,urllib.request
V="gc61tTk93h3LBXPxew2V"
S=[
"Me han escrito que esto es una estafa.",
"Y otro, que da calambrazos.",
"Vamos a ver qué es, y qué no es.",
"Funciona con impulsos y calor. Y sí, se nota un hormigueo: por eso empiezas en el nivel uno de quince, y subes a tu ritmo.",
"No cura nada. Es un rato de calor en el sofá, mientras ves la tele.",
"Y para que no tengas que fiarte de mí: lo pagas cuando te llega, y tienes treinta días para probarlo.",
"Dos por sesenta y nueve con noventa: uno para ti, y otro para regalar.",
"Sale al día siguiente. Pídelo en el enlace.",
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
