"""
基于GLM-4.7的智能风险评估模块
"""
import logging
from datetime import datetime

class GLM47RiskEvaluator:
    def __init__(self, risk_threshold=0.75):
        self.risk_threshold = risk_threshold
        self.logger = logging.getLogger(__name__)
    
    def evaluate_comprehensive_risk(self, glm_analysis, market_data, historical_context=None):
        """
        基于GLM-4.7分析结果进行综合风险评估
        
        参数:
            glm_analysis: GLM-4.7分析结果
            market_data: 市场数据
            historical_context: 历史数据上下文
        
        返回:
            {
                "risk_score": 0-1,
                "should_stop_trading": bool,
                "risk_details": {...},
                "trading_recommendation": "..."
            }
        """
        # 1. 基础风险评分 (基于GLM-4.7的风险等级)
        base_risk = self._risk_level_to_score(glm_analysis.get("risk_level", "low"))
        
        # 2. 舆情强度调整
        sentiment = glm_analysis.get("overall_sentiment", 0)
        sentiment_intensity = abs(sentiment)
        sentiment_risk = sentiment_intensity * 0.3
        
        # 3. 波动预期调整
        expected_volatility = self._parse_volatility(glm_analysis.get("expected_volatility_2h", "20"))
        volatility_risk = min(expected_volatility / 100.0, 1.0) * 0.3
        
        # 4. 市场位置调整 (是否接近关键支撑/阻力位)
        market_position_risk = self._assess_market_position(market_data)
        
        # 5. 综合风险评分
        risk_score = (
            base_risk * 0.4 +           # GLM-4.7风险等级
            sentiment_risk * 0.3 +      # 舆情强度
            volatility_risk * 0.2 +     # 波动预期
            market_position_risk * 0.1  # 市场位置
        )
        
        risk_score = min(risk_score, 1.0)
        
        # 6. 判断是否停止交易
        should_stop = risk_score >= self.risk_threshold
        
        # 7. 生成交易建议
        recommendation = self._generate_recommendation(
            glm_analysis, risk_score, market_data
        )
        
        return {
            "risk_score": round(risk_score, 2),
            "should_stop_trading": should_stop,
            "risk_details": {
                "base_risk": round(base_risk, 2),
                "sentiment_risk": round(sentiment_risk, 2),
                "volatility_risk": round(volatility_risk, 2),
                "market_position_risk": round(market_position_risk, 2),
                "risk_level": glm_analysis.get("risk_level", "low"),
                "expected_volatility_2h": glm_analysis.get("expected_volatility_2h", "未知")
            },
            "trading_recommendation": recommendation,
            "timestamp": datetime.now().isoformat()
        }
    
    def _risk_level_to_score(self, risk_level):
        """将风险等级转换为评分"""
        level_map = {
            "low": 0.2,
            "medium": 0.45,
            "high": 0.75,
            "extreme": 0.95
        }
        return level_map.get(risk_level.lower(), 0.2)
    
    def _parse_volatility(self, volatility_str):
        """解析波动预期字符串"""
        try:
            # 尝试提取数字
            import re
            match = re.search(r'(\d+\.?\d*)', volatility_str)
            if match:
                return float(match.group(1))
        except:
            pass
        return 20.0  # 默认20美元波动
    
    def _assess_market_position(self, market_data):
        """评估市场位置风险"""
        if not market_data:
            return 0.3
        
        price = market_data.get("price", 2350)
        
        # 简化的位置风险评估
        # 如果价格偏离最近价格超过1%，则认为有一定风险
        # 这里简化处理，实际需要历史价格数据
        deviation = abs(price - 2350) / 2350  # 假设2350为基准
        
        if deviation > 0.05:  # 偏离超过5%
            return 0.8
        elif deviation > 0.02:  # 偏离超过2%
            return 0.5
        else:
            return 0.3
    
    def _generate_recommendation(self, glm_analysis, risk_score, market_data):
        """生成交易建议"""
        risk_level = glm_analysis.get("risk_level", "low")
        direction = glm_analysis.get("price_direction_prediction", "neutral")
        current_price = market_data.get("price", 0) if market_data else 0
        
        if risk_score >= 0.9:
            return f"⚠️ 极高风险！建议立即停止所有交易。当前金价${current_price:.2f}，{glm_analysis.get('impact_assessment', '')}"
        
        elif risk_score >= 0.75:
            return f"🛑 高风险！建议停止新交易，谨慎持有。预期{glm_analysis.get('expected_volatility_2h', '')}美元波动。"
        
        elif risk_score >= 0.5:
            if direction == "up":
                return f"⚠️ 中等风险偏多，可谨慎做多，但需严格控制仓位。预期短期${glm_analysis.get('expected_volatility_2h', '')}美元波动。"
            elif direction == "down":
                return f"⚠️ 中等风险偏空，可谨慎做空，但需严格控制仓位。预期短期${glm_analysis.get('expected_volatility_2h', '')}美元波动。"
            else:
                return f"⚠️ 中等风险，建议减仓观望，等待更明确信号。"
        
        else:
            if direction == "up":
                return f"✅ 低风险偏多，可正常做多。当前金价${current_price:.2f}，${glm_analysis.get('impact_assessment', '')}"
            elif direction == "down":
                return f"✅ 低风险偏空，可正常做空。当前金价${current_price:.2f}，${glm_analysis.get('impact_assessment', '')}"
            else:
                return f"✅ 低风险，市场相对平静，可正常交易。"

class GLM47Monitor:
    """GLM-4.7舆情监控器"""
    
    def __init__(self, api_key=""):
        self.sentiment_analyzer = GLM47SentimentAnalyzer(api_key)
        self.risk_evaluator = GLM47RiskEvaluator()
        self.market_data_fetcher = None  # 待集成
        self.logger = logging.getLogger(__name__)
    
    def monitor_market(self, news_list, market_context=None):
        """监控市场并返回风险评估"""
        try:
            # 1. GLM-4.7深度分析
            glm_analysis = self.sentiment_analyzer.analyze_market_news(
                news_list, market_context
            )
            
            # 2. 获取市场数据
            market_data = self._get_market_data() or {}
            
            # 3. 综合风险评估
            risk_result = self.risk_evaluator.evaluate_comprehensive_risk(
                glm_analysis, market_data
            )
            
            # 4. 整合结果
            final_result = {
                **risk_result,
                "glm_analysis": glm_analysis,
                "market_data": market_data,
                "analysis_timestamp": datetime.now().isoformat()
            }
            
            return final_result
            
        except Exception as e:
            self.logger.error(f"监控失败: {e}")
            return self._emergency_response()
    
    def _get_market_data(self):
        """获取市场数据"""
        # 这里需要集成真实的市场数据API
        # 目前返回模拟数据
        return {
            "symbol": "XAUUSD",
            "price": 2350.0,
            "trend": "neutral",
            "volume": 10000
        }
    
    def _emergency_response(self):
        """紧急响应（系统异常时）"""
        return {
            "risk_score": 1.0,
            "should_stop_trading": True,
            "trading_recommendation": "🚨 系统异常！建议立即停止交易并检查系统状态。",
            "error": True,
            "timestamp": datetime.now().isoformat()
        }