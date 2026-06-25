import urllib.request
import json

url = "http://localhost:11434/api/chat"

data = {
    "model": "qwen2.5:1.5b",
    "messages": [
        {"role": "user", "content": "用一句话介绍一下你自己"}
    ],
    "stream": False
}

body = json.dumps(data).encode("utf-8")
req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json"})

with urllib.request.urlopen(req) as response:
    result = json.loads(response.read())
    print(result["message"]["content"])
