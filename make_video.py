import requests, asyncio, subprocess
from datetime import date
from PIL import Image, ImageDraw
import edge_tts

today = date.today().isoformat()

# 30 SEC - 6 Lines, har line ~5 sec
dialogues = [
    ("usama", "Aaa Zainab suno to zara... tumhara workflow to dil me chal raha hai."),
    ("zainab", "Acha jii... Usama tum phir shuru ho gaye? Pehle n8n to sikhao."),
    ("usama", "Dekho jaan, n8n me trigger hota hai... jese tumhe dekh ke mera dil trigger ho jata hai."),
    ("zainab", "Ufff... tum na bohat flirty ho gaye ho. Phir action kya hota hai?"),
    ("usama", "Action ye hai ke jab tum online aati ho, to mera pura system khud hi on ho jata hai."),
    ("zainab", "Haye Allah... matlab tumne mujhe apne n8n me automate kar liya hai? Cute!"),
]

# Description + Tags - TikTok ke liye
desc = f"""Usama ne Zainab ko n8n sikha diya 😍 | Trigger = Dil ❤️ Action = Pyaar
Aaj ka lesson: N8N me Trigger -> Action -> Auto Reply
Roz nayi story + n8n seekho!

#n8n #automation #usama #zainab #lovestory #pakistanitiktok #learnn8n #ai #workflow #couplegoals #urdustory #foryou #fyp #viral
"""
open(f"description-{today}.txt","w",encoding="utf-8").write(desc)
print("Description done")

async def speak(text, voice, fname):
    # Realistic - thora slow, natural gap ke liye
    await edge_tts.Communicate(text, voice, rate="+5%").save(fname)

async def main():
    parts = []
    for i, (who, text) in enumerate(dialogues):
        # 1. Background - N8N Hacking Clip jaisa
        bg_prompt = "n8n workflow hacking terminal green code matrix, dark, automation dashboard"
        cartoon_prompt = "Cute 3D cartoon Pakistani couple flirting, boy teasing girl, pixar style"
        bg_url = f"https://image.pollinations.ai/prompt/{requests.utils.quote(bg_prompt)}?width=1080&height=1920&nologo=true"
        cart_url = f"https://image.pollinations.ai/prompt/{requests.utils.quote(cartoon_prompt)}?width=800&height=800&nologo=true"
        bg = Image.open(requests.get(bg_url, timeout=90, stream=True).raw).convert("RGB").resize((1080,1920))
        cart = Image.open(requests.get(cart_url, timeout=90, stream=True).raw).convert("RGB").resize((700,700))
        bg.paste(cart, (190, 150)) # Cartoon upar
        draw = ImageDraw.Draw(bg)
        draw.rectangle([0,1450,1080,1920], fill=(0,0,0))
        draw.text((30,1500), text[:90], fill=(255,255,0))
        draw.text((30,1650), f"{who.upper()}: {text[:80]}", fill=(255,255,255))
        bg.save(f"scene{i}.jpg")

        # 2. Voice - Realistic
        voice = "ur-PK-AsadNeural" if who=="usama" else "ur-PK-UzmaNeural"
        await speak(text, voice, f"v{i}.mp3")
        # 0.5 sec gap - real life wali baat jaisa
        subprocess.run(["ffmpeg","-y","-i",f"v{i}.mp3","-af","apad=pad_dur=0.5",f"voice{i}.mp3"], check=True)

        # 3. 5 sec ka part - zoom ke saath
        subprocess.run(["ffmpeg","-y","-loop","1","-i",f"scene{i}.jpg","-i",f"voice{i}.mp3","-vf","scale=2160:3840,zoompan=z='1+0.001*on':d=125:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1080x1920:fps=25","-t","5","-c:v","libx264","-pix_fmt","yuv420p","-c:a","aac","-shortest",f"part{i}.mp4"], check=True)
        parts.append(f"part{i}.mp4")

    with open("list.txt","w") as f:
        for p in parts: f.write(f"file '{p}'\n")
    subprocess.run(["ffmpeg","-y","-f","concat","-safe","0","-i","list.txt","-c","copy",f"video-{today}.mp4"], check=True)
    print("30 sec video done!")

asyncio.run(main())
