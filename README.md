# repost_from_file

从原始 HTTP 报文文件重放请求的命令行工具。

## 使用方法

```bash
python repost_from_file.py -f <报文文件>
```

**示例：**

```bash
python repost_from_file.py -f post.txt
```

## 报文文件格式

直接从浏览器 DevTools → Network → 右键请求 → **Copy as raw request** 粘贴保存即可：

```
POST /api/user/checkin HTTP/2
Host: xxx.xxx.com
Cookie: session=xxx
Content-Length: 0
User-Agent: Mozilla/5.0 ...
Accept: application/json

(可选的请求体)
```

工具会自动解析：请求方法、URL（从 Host + path 拼接）、所有 Headers、请求体（Body）。

## 适用范围

- **Python 版本**：3.9+
- **依赖库**：`requests`（`pip install requests`）
- **支持的 HTTP 方法**：所有（GET / POST / PUT / DELETE / PATCH / HEAD / OPTIONS 等）
- **支持有/无请求体**的报文
