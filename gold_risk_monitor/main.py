"""
黄金风险监控系统 - 主应用入口
"""
from fastapi import FastAPI
import uvicorn
from config import settings
from data_collector import DataCollector
from sentiment_analyzer import SentimentAnalyzer
from risk_evaluator import RiskEvaluator

app = FastAPI(title="Gold Risk Monitor")

@app.get("/health")
async def health_check():
    return {"status": "healthy", "version": "1.0.0"}

@app.post("/analyze_risk")
async def analyze_gold_risk():
    """主风险分析流程"""
    try:
        # 1. 数据采集
        collector = DataCollector()
        market_data = collector.get_market_data()
        news_data = collector.get_news_data()
        economic_events = collector.get_economic_calendar()
        
        # 2. 舆情分析
        analyzer = SentimentAnalyzer()
        sentiment_score = analyzer.analyze_news_sentiment(news_data)
        event_impact = analyzer.analyze_event_impact(economic_events)
        
        # 3. 风险评估
        evaluator = RiskEvaluator()
        risk_score = evaluator.calculate_risk_score(
            market_data, sentiment_score, event_impact
        )
        
        # 4. 交易决策
        should_stop_trading = evaluator.should_stop_trading(risk_score)
        
        return {
            "risk_score": risk_score,
            "stop_trading": should_stop_trading,
            "timestamp": evaluator.get_current_timestamp()
        }
    except Exception as e:
        return {"error": str(e), "stop_trading": False}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)