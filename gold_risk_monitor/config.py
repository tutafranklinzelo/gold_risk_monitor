"""
配置管理模块 - 修复Pydantic兼容性
"""
from pydantic_settings import BaseSettings
import os

class Settings(BaseSettings):
    # API密钥配置
    ALIYUN_NLP_APPKEY: str = os.getenv("ALIYUN_NLP_APPKEY", "")
    ALIYUN_NLP_SECRET: str = os.getenv("ALIYUN_NLP_SECRET", "")
    
    # 数据源配置
    JIN10_BASE_URL: str = "https://www.jin10.com"
    EXNESS_API_KEY: str = os.getenv("EXNESS_API_KEY", "")
    
    # 风险阈值配置
    RISK_THRESHOLD: float = 0.75
    HISTORICAL_VOLATILITY_THRESHOLD: float = 0.35  # 35%概率触发
    
    # 权重配置
    SENTIMENT_WEIGHT: float = 0.4
    EVENT_WEIGHT: float = 0.3
    HISTORICAL_WEIGHT: float = 0.2
    SPREAD_WEIGHT: float = 0.1
    
    class Config:
        env_file = ".env"

# 创建设置实例
try:
    settings = Settings()
except Exception as e:
    print(f"配置加载失败: {e}")
    # 使用默认配置
    class MockSettings:
        ALIYUN_NLP_APPKEY = ""
        ALIYUN_NLP_SECRET = ""
        JIN10_BASE_URL = "https://www.jin10.com"
        EXNESS_API_KEY = ""
        RISK_THRESHOLD = 0.75
        HISTORICAL_VOLATILITY_THRESHOLD = 0.35
        SENTIMENT_WEIGHT = 0.4
        EVENT_WEIGHT = 0.3
        HISTORICAL_WEIGHT = 0.2
        SPREAD_WEIGHT = 0.1
    
    settings = MockSettings()