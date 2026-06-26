import requests  # 导入requests库，用于发送HTTP请求

def get_follower_count(username):  # 定义函数，接收用户名参数
    """获取GitHub用户的follower数量"""  # 函数的文档说明
    url = f"https://api.github.com/users/{username}"  # 拼接API地址
    try:  # 尝试执行以下代码
        response = requests.get(url)  # 发送GET请求到GitHub API
        response.raise_for_status()  # 检查HTTP状态码，有错误就抛异常
        data = response.json()  # 把返回的JSON数据转换成Python字典
        return data.get('followers', 0)  # 从字典中获取followers字段，默认为0
    except requests.exceptions.HTTPError as e:  # 如果是HTTP错误（如404、403）
        print(f"HTTP错误: {e}")
        return None
    except requests.exceptions.RequestException as e:  # 如果是其他请求错误（网络断开等）
        print(f"请求错误: {e}")
        return None

if __name__ == "__main__":  # 程序入口，只有直接运行这个文件时才执行
    username = "torvalds"  # 要查询的用户名
    followers = get_follower_count(username)  # 调用函数获取follower数量
    if followers is not None:  # 如果获取成功
        print(f"{username} 的 follower 数量是: {followers}")  # 打印结果