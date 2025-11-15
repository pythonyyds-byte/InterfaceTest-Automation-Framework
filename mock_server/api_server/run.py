import subprocess
import sys

try:
    # 尝试运行flask服务
    subprocess.run([sys.executable, "base/flask_service.py"], check=True)
except subprocess.CalledProcessError:
    print("运行失败，尝试安装依赖...")
    # 安装依赖
    subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
    # 再次运行
    subprocess.run([sys.executable, "base/flask_service.py"])