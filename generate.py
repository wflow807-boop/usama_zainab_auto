import datetime, requests, urllib.parse

today = datetime.date.today().strftime("%Y-%m-%d")
prompt = f"Write a short romantic Urdu-English love story of Usama and Zainab for {today}, 300 words, sweet and emotional, in Roman Urdu."

url = "https://text.pollinations.ai/" + urllib.parse.quote(prompt)
r = requests.get(url, timeout=120)
text = r.text

with open(f"story-{today}.md", "w", encoding="utf-8") as f:
    f.write(f"# Usama & Zainab - {today}\n\n" + text)

print("Done!")
print(text[:500])
