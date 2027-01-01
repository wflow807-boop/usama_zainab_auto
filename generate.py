import os, requests, datetime

token = os.environ.get("HF_TOKEN")
today = datetime.date.today().strftime("%Y-%m-%d")

prompt = f"Write a short romantic Urdu-English love story of Usama and Zainab for {today}, 300 words, sweet and emotional, in Roman Urdu."

headers = {"Authorization": f"Bearer {token}"}
data = {"inputs": prompt, "parameters": {"max_new_tokens": 500, "temperature": 0.8}}

r = requests.post("https://api-inference.huggingface.co/models/mistralai/Mistral-7B-Instruct-v0.3", headers=headers, json=data)
result = r.json()

try:
    text = result[0]['generated_text']
except:
    text = str(result)

with open(f"story-{today}.md", "w", encoding="utf-8") as f:
    f.write(f"# Usama & Zainab - {today}\n\n" + text)

print("Done!")
