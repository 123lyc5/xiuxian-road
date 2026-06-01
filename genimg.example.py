"""豆包图片生成 — 传入描述，返回图片

使用方法:
  1. 复制此文件为 genimg.py
  2. 填入你的豆包 API Key
  3. 启动 img_server.py
"""

import base64, sys, io, json, requests, os
from pathlib import Path

# ⚠️ 在这里填入你的 API Key
# 获取地址: https://console.volcengine.com/ark/region:ark+cn-beijing/apiKey
API_KEY = "your-api-key-here"
MODEL = "doubao-seedream-5-0-260128"
API_URL = "https://ark.cn-beijing.volces.com/api/v3/images/generations"


def genimg(prompt: str, output_path: str = None, size: str = "2880x1920") -> str:
    """调用豆包生图，返回图片路径"""
    payload = {
        "model": MODEL,
        "prompt": prompt,
        "size": size,
        "n": 1,
        "response_format": "b64_json",
    }
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    resp = requests.post(API_URL, json=payload, headers=headers, timeout=180)
    data = resp.json()

    if "data" in data and len(data["data"]) > 0:
        b64 = data["data"][0].get("b64_json", "")
        img_data = base64.b64decode(b64)

        if not output_path:
            output_path = os.path.join(os.path.dirname(__file__), "generated_char.png")

        with open(output_path, "wb") as f:
            f.write(img_data)
        return output_path
    else:
        return f"API错误: {json.dumps(data, ensure_ascii=False)}"


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print('用法: python genimg.py "图片描述" [输出路径]')
        print('示例: python genimg.py "修仙者，长发飘飘" character.png')
    else:
        prompt = sys.argv[1]
        path = sys.argv[2] if len(sys.argv) > 2 else None
        result = genimg(prompt, path)
        print(result)
