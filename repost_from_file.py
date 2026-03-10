import argparse
import requests


def parse_raw_request(filepath: str) -> tuple[str, str, dict, str]:
    """解析原始 HTTP 请求文件，返回 (method, url, headers, body)"""
    with open(filepath, "r", encoding="utf-8") as f:
        raw = f.read()

    # 按空行分割请求头和请求体（\r\n\r\n 或 \n\n）
    if "\r\n\r\n" in raw:
        head_section, body = raw.split("\r\n\r\n", 1)
        lines = head_section.split("\r\n")
    elif "\n\n" in raw:
        head_section, body = raw.split("\n\n", 1)
        lines = head_section.split("\n")
    else:
        lines = raw.splitlines()
        body = ""

    body = body.strip()

    # 解析请求行，例如: POST /api/user/checkin HTTP/2
    request_line = lines[0].strip()
    parts = request_line.split(" ")
    method = parts[0].upper()
    path = parts[1] if len(parts) > 1 else "/"

    # 解析 headers
    headers = {}
    host = ""
    for line in lines[1:]:
        line = line.strip()
        if not line:
            continue
        if ": " in line:
            key, value = line.split(": ", 1)
            headers[key] = value
            if key.lower() == "host":
                host = value

    # 根据 Host 和 path 构建完整 URL
    url = f"https://{host}{path}" if host else path

    return method, url, headers, body


def replay_request(filepath: str):
    method, url, headers, body = parse_raw_request(filepath)

    print(f"请求方法 (Method): {method}")
    print(f"请求地址 (URL): {url}")
    print(f"请求头数量 (Headers Count): {len(headers)}")
    if body:
        print(f"请求体 (Body): {body[:200]}...")
    print("-" * 50)

    try:
        if method == "GET":
            response = requests.get(url, headers=headers)
        elif method == "POST":
            response = requests.post(url, headers=headers, data=body if body else None)
        elif method == "PUT":
            response = requests.put(url, headers=headers, data=body if body else None)
        elif method == "DELETE":
            response = requests.delete(url, headers=headers)
        elif method == "PATCH":
            response = requests.patch(url, headers=headers, data=body if body else None)
        else:
            response = requests.request(method, url, headers=headers, data=body if body else None)

        print(f"状态码 (Status Code): {response.status_code}")
        print(f"响应内容 (Response Text): {response.text}")
    except requests.exceptions.SSLError as e:
        print(f"SSL错误 (SSLError): {e}")
        print("提示: 如果遇到 'unexpected EOF while reading' 错误，可能是因为目标服务器启用了 TLS 指纹识别或要求 HTTP/2。")
        print("建议使用 `curl_cffi` 库来模拟浏览器请求，安装: pip install curl_cffi")
    except Exception as e:
        print(f"请求时发生错误: {e}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="从原始 HTTP 请求文件重放请求")
    parser.add_argument("-f", "--file", required=True, help="原始 HTTP 请求文件路径 (如 post.txt)")
    args = parser.parse_args()

    replay_request(args.file)
