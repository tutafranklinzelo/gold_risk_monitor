"""
GLM-4.7 系统配置
"""
import os

class GLM47Config:
    # GLM-4.7 API配置
    API_KEY = os.getenv("GLM47_API_KEY", "")
    API_URL = "https://open.bigmodel.cn/api/paas/v4/chat/completions"
    MODEL = "glm-4-plus"  # 可选: "glm-4-flash" (更快) 或 "glm-4-plus" (更准确)
    
    # 系统配置
    RISK_THRESHOLD = 0.75  # 风险阈值，超过此值建议停止交易
    HIGH_RISK_THRESHOLD = 0.85  # 极高风险阈值
    
    # 系统运行模式
    AUTO_FALLBACK = True  # 当API不可用时自动降级
    ENABLE_LOGGING = True  # 启用日志记录
    
    # 监控配置
    MONITORING_INTERVAL = 300  # 监控间隔（秒），5分钟
    MAX_CONCURRENT_REQUESTS = 5  # 最大并发请求数
    
    # 风险评估权重
    WEIGHTS = {
        "glm_risk_level": 0.4,      # GLM-4.7风险等级权重
        "sentiment_intensity": 0.3, # 舆情强度权重
        "volatility_expectation": 0.2, # 波动预期权重
        "market_position": 0.1      # 市场位置权重
    }
    
    # 风险等级映射
    RISK_LEVEL_SCORES = {
        "low": 0.2,
        "medium": 0.45,
        "high": 0.75,
        "extreme": 0.95
    }
    
    @classmethod
    def get_api_status(cls):
        """检查API配置状态"""
        if cls.API_KEY:
            return {
                "configured": True,
                "model": cls.MODEL,
                "url": cls.API_URL
            }
        else:
            return {
                "configured": False,
                "model": cls.MODEL,
                "note": "将使用降级模式（简单关键词分析）"
            }
    
    @classmethod
    def set_api_key(cls, api_key):
        """设置API密钥"""
        cls.API_KEY = api_key
        os.environ["GLM47_API_KEY"] = api_key