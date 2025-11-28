# 导入requests库（必须先导入才能用）
import requests

# 1. 定义要请求的URL
url = "https://jsonplaceholder.typicode.com/posts/1"

# 2. 发送GET请求（requests.get()方法）
response = requests.get(url)

# 3. 打印响应结果（查看服务器返回的内容）
print("1. 响应状态码：", response.status_code)  # 200表示请求成功
print("2. 响应体（JSON格式）：", response.json())  # 自动解析JSON数据
print("3. 帖子标题：", response.json()["title"])  # 提取JSON中的"title"字段