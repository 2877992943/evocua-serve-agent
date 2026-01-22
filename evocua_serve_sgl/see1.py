import subprocess
from json import loads

url1 = "https://gips3.baidu.com/it/u=3886271102,3123389489&fm=3028&app=3028&f=JPEG&fmt=auto?w=1280&h=960"
url2 = "https://gips2.baidu.com/it/u=641660390,3943119249&fm=3074&app=3074&f=PNG?w=2560&h=1440"
url3 = "https://pics0.baidu.com/feed/0b55b319ebc4b745f8aeb98be25ec4188b8215a2.jpeg@f_auto?token=29342cdc6630640d6c61d914d413e5c8"

curl_command = f"""
curl -X POST -s http://127.0.0.1:22002/v1/chat/completions \\
  -H "Content-Type: application/json" \\
  -d '{{
    "model": "ui-tars",
    "messages": [
      {{
        "role": "user",
        "content": [
          {{
            "type": "text",
            "text": "What’s in this image?"
          }},
          {{
            "type": "image_url",
            "image_url": {{
              "url": "{url3}"
            }}
          }}
        ]
      }}
    ],
    "max_tokens": 300
  }}'
"""

response = subprocess.check_output(curl_command, shell=True).decode()
#print(loads(response)["choices"][0])
print(response)



