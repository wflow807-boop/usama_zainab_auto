import requests, asyncio, subprocess, os
from datetime import date
from PIL import Image, ImageDraw, ImageFont
import edge_tts

today = date.today().isoformat()

# --- SCENES: Cartoon + N8N ---
scenes = [
    {
        "img_prompt": "Cute cartoon Pakistani couple Usama and Zainab talking, 3D pixar style, romantic",
        "usama": "Zainab suno, aaj me tumhe n8n sikhata hun.",
        "zainab": "Acha ji, to suno phir, n8n kya hota hai?",
        "text": "N8N = Automation\nBina code ke\nkaam khud hota hai"
    },
    {
        "img_prompt": "Cartoon boy explaining workflow on laptop, girl listening, cute 3D style",
        "usama": "Dekho Zainab, n8n me hum workflow banate hain, jese pehle trigger, phir action.",
        "zainab": "Ooo matlab jese koi message aaye to khud reply chala jaye?",
        "text": "N8N Workflow:\nTrigger -> Action\nExample: Msg aaya\n-> Auto Reply gaya"
    },
    {
        "img_prompt": "Cute cartoon couple happy, hearts, 3D pixar style, Lahore",
        "usama": "Bilkul aise hi meri jaan, tum meri zindagi ka sab se pyara workflow ho.",
        "zainab": "Aaa aisa nahi hota Usama, tum na bilkul filmy ho gaye ho.",
        "text": "Seekha? N8N se\nStory + Video\n+ TikTok sab Auto"
    }
]

async def speak(text, voice, fname):
    await edge_tts.Communicate(text, voice, rate="+10%").save(fname)

async def main():
    video_parts = []
    for i, s in enumerate(scenes):
        # 1. Cartoon Image
        url = f"https://image.pollinations.ai/prompt/{requests.utils.quote(s['img_prompt'])}?width=1080&height=1920&nologo=true"
        open(f"raw{i}.jpg","wb").write(requests.get(url, timeout=90).content)
        img = Image.open(f"raw{i}.jpg").convert("RGB")
        img = img.resize((1080,1920))

        # 2. Right side pe words likho - White box
        draw = ImageDraw.Draw(img)
        # Left pic upar, neeche text box
        draw.rectangle([0,1300,1080,1920], fill=(0,0,0))
        # Text ko PIL se likho - Roman me taake saaf nazar aaye
        draw.text((40,1350), s["text"], fill=(255,255,0))
        draw.text((40,1550), f"Usama: {s['usama']}", fill=(255,255,255))
        draw.text((40,1700), f"Zainab: {s['zainab']}", fill=(255,150,200))
        img.save(f"scene{i}.jpg")

        # 3. Dono ki awaz - gap ke saath, chat jaisi
        await speak(s["usama"], "ur-PK-AsadNeural", f"u{i}.mp3")
        await speak(s["zainab"], "ur-PK-UzmaNeural", f"z{i}.mp3")
        # Beech me 0.4 sec gap - chat wali feel
        subprocess.run(["ffmpeg","-y","-i",f"u{i}.mp3","-i",f"z{i}.mp3","-filter_complex","[0:a][1:a]concat=n=2:v=0:a=1,apad=pad_dur=0.4[a]","-map","[a]",f"voice{i}.mp3"], check=True)

        # 4. Scene video - zoom effect ke saath (animation jaisa)
        subprocess.run(["ffmpeg","-y","-loop","1","-i",f"scene{i}.jpg","-i",f"voice{i}.mp3","-vf","scale=2160:3840,zoompan=z='min(zoom+0.0015,1.5)':d=250:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1080x1920:fps=25","-c:v","libx264","-pix_fmt","yuv420p","-c:a","aac","-shortest",f"part{i}.mp4"], check=True)
        video_parts.append(f"part{i}.mp4")

    # Sab scenes joro
    with open("list.txt","w") as f:
        for p in video_parts:
            f.write(f"file '{p}'\n")
    subprocess.run(["ffmpeg","-y","-f","concat","-safe","0","-i","list.txt","-c","copy",f"video-{today}.mp4"], check=True)
    print("Realistic video done!")

asyncio.run(main())
