import requests, asyncio, subprocess
from datetime import date
import edge_tts

today = date.today().isoformat()

# 30 sec wali baat
dialogues = [
    ("usama", "Aaa Zainab suno to zara, tumhara workflow to dil me chal raha hai."),
    ("zainab", "Acha jii, Usama tum phir shuru ho gaye? Pehle n8n to sikhao."),
    ("usama", "Dekho jaan, n8n me trigger hota hai, jese tumhe dekh ke mera dil trigger ho jata hai."),
    ("zainab", "Ufff, tum na bohat flirty ho gaye ho. Phir action kya hota hai?"),
    ("usama", "Action ye hai ke jab tum online aati ho, to mera pura system khud hi on ho jata hai."),
    ("zainab", "Haye Allah, matlab tumne mujhe apne n8n me automate kar liya hai? Cute!"),
]

desc = "Usama ne Zainab ko n8n sikha diya 😍 Trigger = Dil, Action = Pyaar #n8n #automation #usama #zainab #lovestory #learnn8n #foryou #fyp #viral"
open(f"description-{today}.txt","w",encoding="utf-8").write(desc)

# 1. Ek hi hacking wali image - jo pehle bhi chali thi
prompt = "n8n hacking terminal green code, cute cartoon couple, dark"
url = f"https://image.pollinations.ai/prompt/{requests.utils.quote(prompt)}?width=1080&height=1920&nologo=true"
open("cover.jpg","wb").write(requests.get(url, timeout=60).content)
print("Image done")

# 2. Awazain
async def make_voice():
    files = []
    for i, (who, text) in enumerate(dialogues):
        voice = "ur-PK-AsadNeural" if who=="usama" else "ur-PK-UzmaNeural"
        await edge_tts.Communicate(text, voice, rate="+5%").save(f"p{i}.mp3")
        files.append(f"p{i}.mp3")
    with open("list.txt","w") as f:
        for fn in files: f.write(f"file '{fn}'\n")
    subprocess.run(["ffmpeg","-y","-f","concat","-safe","0","-i","list.txt","-c","copy","voice.mp3"], check=True)

asyncio.run(make_voice())
print("Voice done")

# 3. Video - 30 sec, zoom ke saath
cmd = ["ffmpeg","-y","-loop","1","-i","cover.jpg","-i","voice.mp3","-vf","scale=2160:3840,zoompan=z='1+0.001*on':d=750:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1080x1920:fps=25","-c:v","libx264","-pix_fmt","yuv420p","-c:a","aac","-shortest",f"video-{today}.mp4"]
subprocess.run(cmd, check=True)
print("Video done!")
