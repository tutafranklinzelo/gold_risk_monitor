"""
配置GLM-4.7 API密钥
"""
import os

# 配置API密钥
GLM47_API_KEY = "21de083698ec4f2a9b442ed2bba99781.X5dwiy6tIHVRQU91"

# 设置环境变量
os.environ["GLM47_API_KEY"] = GLM47_API_KEY

print(f"✅ GLM-4.7 API密钥已配置")
print(f"🔑 密钥: {GLM47_API_KEY[:20]}...{GLM47_API_KEY[-10:]}")
print(f"📋 环境变量已设置: GLM47_API_KEY")