import os, requests, datetime, json

token = os.environ.get("HF_TOKEN")
today = datetime.date.today().strftime("%Y-%m-%d")

prompt = f"Write a short romantic Urdu-English love story of Usama and Zainab for {today}, 300 words, sweet and emotional, in Roman Urdu."

headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
data = {
"model": "meta-llama/Meta-Llama-3.1-8B-Instruct",  "messages": [{"role": "user", "content": prompt}],
  "max_tokens": 800,
  "temperature": 0.8
}

r = requests.post("https://router.huggingface.co/v1/chat/completions", headers=headers, json=data)
result = r.json()
print(result)

try:
    text = result['choices'][0]['message']['content']
except:
    text = str(result)

with open(f"story-{today}.md", "w", encoding="utf-8") as f:
    f.write(f"# Usama & Zainab - {today}\n\n" + text)

print("Done!")
