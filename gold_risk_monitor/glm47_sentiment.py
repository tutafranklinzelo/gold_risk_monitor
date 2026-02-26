"""
GLM-4.7 深度舆情分析模块
使用GLM-4.7进行上下文感知的智能舆情分析
"""
import requests
import json
import time
from datetime import datetime
import logging

class GLM47SentimentAnalyzer:
    def __init__(self, api_key=""):
        self.api_key = api_key
        self.api_url = "https://open.bigmodel.cn/api/paas/v4/chat/completions"
        self.model = "glm-4-plus"  # 或使用 "glm-4-flash"
        self.logger = logging.getLogger(__name__)
        
    def analyze_market_news(self, news_list, market_context=None):
        """
        使用GLM-4.7深度分析市场新闻
        
        参数:
            news_list: 新闻列表 [{"title": "...", "content": "..."}]
            market_context: 市场上下文 {"current_price": ..., "trend": ...}
        
        返回:
            {
                "overall_sentiment": -1 to 1,
                "risk_level": "low" | "medium" | "high" | "extreme",
                "key_events": [...],
                "impact_assessment": "...",
                "price_direction_prediction": "up" | "down" | "neutral"
            }
        """
        if not news_list:
            return self._neutral_analysis()
        
        # 构建分析提示词
        prompt = self._build_analysis_prompt(news_list, market_context)
        
        try:
            # 调用GLM-4.7 API
            response = self._call_glm47_api(prompt)
            return self._parse_glm47_response(response)
        except Exception as e:
            self.logger.error(f"GLM-4.7分析失败: {e}")
            # 降级到简单分析
            return self._fallback_analysis(news_list)
    
    def _build_analysis_prompt(self, news_list, market_context):
        """构建GLM-4.7分析提示词"""
        prompt = """你是一位专业的金融舆情分析专家。请分析以下市场新闻对黄金价格(XAUUSD)的影响。

【当前市场背景】"""
        if market_context:
            prompt += f"""
- 当前黄金价格: ${market_context.get('current_price', 0):.2f}
- 市场趋势: {market_context.get('trend', '中性')}
- 时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"""
        
        prompt += """

【最新新闻】"""
        for i, news in enumerate(news_list, 1):
            prompt += f"""
{i}. {news.get('title', '无标题')}
   内容: {news.get('content', '无内容')}"""
        
        prompt += """

【分析要求】
请从以下维度进行分析：
1. 舆情情感倾向 (-1.0到1.0，负数代表看空，正数代表看多)
2. 风险等级 (low/medium/high/extreme)
3. 关键风险事件识别
4. 对黄金价格的影响程度和方向
5. 短期波动预期 (预计未来2-4小时的波动幅度，以美元计)

请以JSON格式返回结果：
{
    "overall_sentiment": 数值,
    "risk_level": "等级",
    "key_events": ["事件1", "事件2"],
    "impact_assessment": "详细影响分析",
    "price_direction_prediction": "up/down/neutral",
    "expected_volatility_2h": "预计2小时波动幅度(美元)"
}

请确保分析准确、专业，考虑新闻的时效性和重要性。"""
        
        return prompt
    
    def _call_glm47_api(self, prompt):
        """调用GLM-4.7 API"""
        if not self.api_key:
            raise Exception("未设置GLM-4.7 API密钥")
        
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": self.model,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "temperature": 0.7,
            "top_p": 0.9
        }
        
        response = requests.post(
            self.api_url,
            headers=headers,
            json=payload,
            timeout=30
        )
        
        if response.status_code == 200:
            return response.json()
        else:
            raise Exception(f"API调用失败: {response.status_code}")
    
    def _parse_glm47_response(self, response):
        """解析GLM-4.7响应"""
        try:
            content = response["choices"][0]["message"]["content"]
            # 尝试提取JSON
            json_start = content.find("{")
            json_end = content.rfind("}") + 1
            if json_start != -1 and json_end != -1:
                json_str = content[json_start:json_end]
                result = json.loads(json_str)
                return result
            else:
                # 如果没有找到JSON，进行简单解析
                return self._simple_parse(content)
        except Exception as e:
            self.logger.error(f"解析响应失败: {e}")
            raise e
    
    def _simple_parse(self, content):
        """简单解析文本响应"""
        # 简单的关键词匹配
        if "极高" in content or "extreme" in content.lower():
            risk_level = "extreme"
        elif "高" in content or "high" in content.lower():
            risk_level = "high"
        elif "中" in content or "medium" in content.lower():
            risk_level = "medium"
        else:
            risk_level = "low"
        
        if "上涨" in content or "up" in content.lower():
            direction = "up"
        elif "下跌" in content or "down" in content.lower():
            direction = "down"
        else:
            direction = "neutral"
        
        return {
            "overall_sentiment": 0.0,
            "risk_level": risk_level,
            "key_events": [],
            "impact_assessment": content[:200],
            "price_direction_prediction": direction,
            "expected_volatility_2h": "50"
        }
    
    def _neutral_analysis(self):
        """中性分析结果"""
        return {
            "overall_sentiment": 0.0,
            "risk_level": "low",
            "key_events": [],
            "impact_assessment": "无明显舆情影响",
            "price_direction_prediction": "neutral",
            "expected_volatility_2h": "20"
        }
    
    def _fallback_analysis(self, news_list):
        """降级分析（当API不可用时）"""
        # 简单的统计关键词出现频率
        negative_keywords = ['下跌', '暴跌', '危机', '战争', '制裁', '恐慌', '风险', '损失', '卖压']
        positive_keywords = ['上涨', '暴涨', '利好', '稳定', '增长', '收益', '买盘', '支撑']
        
        negative_count = 0
        positive_count = 0
        
        for news in news_list:
            text = news.get('content', '') + news.get('title', '')
            negative_count += sum(1 for kw in negative_keywords if kw in text)
            positive_count += sum(1 for kw in positive_keywords if kw in text)
        
        total = negative_count + positive_count
        if total == 0:
            sentiment = 0.0
        else:
            sentiment = (positive_count - negative_count) / total
        
        # 确定风险等级
        if sentiment < -0.5:
            risk_level = "extreme"
        elif sentiment < -0.2:
            risk_level = "high"
        elif sentiment > 0.5:
            risk_level = "medium"  # 上涨也可能是高风险
        else:
            risk_level = "low"
        
        return {
            "overall_sentiment": sentiment,
            "risk_level": risk_level,
            "key_events": [news.get('title', '') for news in news_list],
            "impact_assessment": f"基于{len(news_list)}条新闻的简单分析",
            "price_direction_prediction": "up" if sentiment > 0 else "down" if sentiment < 0 else "neutral",
            "expected_volatility_2h": str(abs(sentiment) * 100 + 20)
        }