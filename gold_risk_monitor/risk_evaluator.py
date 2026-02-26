"""
风险评估模块
"""
import time
from datetime import datetime
from config import settings
import logging

class RiskEvaluator:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
    
    def calculate_risk_score(self, market_data, sentiment_score, event_impact):
        """计算综合风险评分"""
        # 获取历史波动概率（需要实现历史数据分析）
        historical_volatility_prob = self._get_historical_volatility_probability(
            market_data, sentiment_score, event_impact
        )
        
        # 计算舆情传播速度（简化版）
        spread_speed = self._calculate_spread_speed()
        
        # 综合风险评分
        risk_score = (
            settings.SENTIMENT_WEIGHT * abs(sentiment_score) +  # 情绪强度（绝对值）
            settings.EVENT_WEIGHT * event_impact +
            settings.HISTORICAL_WEIGHT * historical_volatility_prob +
            settings.SPREAD_WEIGHT * spread_speed
        )
        
        return min(risk_score, 1.0)  # 限制在0-1范围内
    
    def _get_historical_volatility_probability(self, market_data, sentiment_score, event_impact):
        """基于历史数据计算波动概率"""
        # 这里需要实现历史数据分析逻辑
        # 简化版本：基于当前情绪和事件冲击估算
        base_prob = 0.2  # 基础概率
        if abs(sentiment_score) > 0.7:  # 强烈情绪
            base_prob += 0.3
        if event_impact > 0.8:  # 高冲击事件
            base_prob += 0.25
        
        return min(base_prob, 1.0)
    
    def _calculate_spread_speed(self):
        """计算舆情传播速度（简化版）"""
        # 实际应用中需要监控多个数据源的更新频率
        return 0.5  # 默认中等传播速度
    
    def should_stop_trading(self, risk_score):
        """判断是否应该停止交易"""
        return risk_score >= settings.RISK_THRESHOLD
    
    def get_current_timestamp(self):
        """获取当前时间戳"""
        return datetime.now().isoformat()