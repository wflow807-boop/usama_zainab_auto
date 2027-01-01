import requests, asyncio, subprocess
from datetime import date
import edge_tts

today = date.today().isoformat()
with open(f"story-{today}.md", encoding="utf-8") as f:
    story = f.read()

# 1. Image
prompt = "Romantic Pakistani couple Usama and Zainab in Lahore, cinematic, beautiful"
img_url = f"https://image.pollinations.ai/prompt/{requests.utils.quote(prompt)}?width=1080&height=1920&nologo=true"
open("cover.jpg","wb").write(requests.get(img_url, timeout=60).content)
print("Image done")

# 2. 2 Awazain
async def make_voices():
    usama_text = "Zainab, tum meri duniya ho. Tumhare baghair sab adhoora lagta hai."
    zainab_text = "Usama, tum hi meri khushi ho. Tumhare saath har pal khaas lagta hai."
    await edge_tts.Communicate(usama_text, "ur-PK-AsadNeural").save("usama.mp3")
    await edge_tts.Communicate(zainab_text, "ur-PK-UzmaNeural").save("zainab.mp3")
    subprocess.run(["ffmpeg","-y","-i","concat:usama.mp3|zainab.mp3","-acodec","copy","voice.mp3"], check=True)

asyncio.run(make_voices())
print("2 Voices done")

# 3. Video
cmd = ["ffmpeg","-y","-loop","1","-i","cover.jpg","-i","voice.mp3","-c:v","libx264","-tune","stillimage","-c:a","aac","-pix_fmt","yuv420p","-shortest",f"video-{today}.mp4"]
subprocess.run(cmd, check=True)
print("Video done!")
