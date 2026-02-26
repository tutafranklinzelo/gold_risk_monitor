"""
最终集成演示 - 完整的舆情监测和风险评估系统
"""
import json
import time
from fallback_sentiment import FallbackSentimentAnalyzer
from fallback_market import FallbackMarketData
from risk_evaluator import RiskEvaluator

def run_complete_system_demo():
    """运行完整的系统演示"""
    print("🎯 黄金风险监控系统 - 完整演示")
    print("=" * 60)
    
    # 初始化组件
    sentiment_analyzer = FallbackSentimentAnalyzer()
    market_data_fetcher = FallbackMarketData()
    risk_evaluator = RiskEvaluator()
    
    # 测试场景1: 高风险场景
    print("🔥 场景1: 高风险 - 地缘政治危机 + 超预期经济数据")
    high_risk_news = [
        {"title": "中东局势急剧恶化", "content": "多国宣布紧急状态，避险情绪高涨"},
        {"title": "CPI数据超预期", "content": "通胀飙升至8.5%，市场恐慌蔓延"}
    ]
    
    sentiment_score = sentiment_analyzer.analyze_news_batch(high_risk_news)
    market_data = market_data_fetcher.get_gold_price()
    event_impact = 0.95  # 高冲击事件
    
    risk_score = risk_evaluator.calculate_risk_score(market_data, sentiment_score, event_impact)
    should_stop = risk_evaluator.should_stop_trading(risk_score)
    
    print(f"   舆情情感得分: {sentiment_score:.2f}")
    print(f"   黄金价格: ${market_data['price']:.2f}")
    print(f"   事件冲击: {event_impact:.2f}")
    print(f"   综合风险评分: {risk_score:.2f}")
    print(f"   建议操作: {'🛑 停止交易' if should_stop else '✅ 继续交易'}")
    print()
    
    # 测试场景2: 中等风险场景
    print("⚠️  场景2: 中等风险 - 温和经济数据")
    medium_risk_news = [
        {"title": "PMI数据略低于预期", "content": "制造业活动放缓，但整体稳定"}
    ]
    
    sentiment_score = sentiment_analyzer.analyze_news_batch(medium_risk_news)
    market_data = market_data_fetcher.get_gold_price()
    event_impact = 0.4  # 中等冲击事件
    
    risk_score = risk_evaluator.calculate_risk_score(market_data, sentiment_score, event_impact)
    should_stop = risk_evaluator.should_stop_trading(risk_score)
    
    print(f"   舆情情感得分: {sentiment_score:.2f}")
    print(f"   黄金价格: ${market_data['price']:.2f}")
    print(f"   事件冲击: {event_impact:.2f}")
    print(f"   综合风险评分: {risk_score:.2f}")
    print(f"   建议操作: {'🛑 停止交易' if should_stop else '✅ 继续交易'}")
    print()
    
    # 测试场景3: 实时监控模拟
    print("📊 实时监控模拟 (每30秒更新)")
    print("-" * 40)
    
    monitoring_news_sequence = [
        {"news": [{"title": "正常市场日", "content": "市场平静"}], "event": 0.1},
        {"news": [{"title": "美联储官员讲话", "content": "言论偏鹰派"}], "event": 0.6},
        {"news": [{"title": "地缘政治紧张", "content": "避险情绪上升"}], "event": 0.8}
    ]
    
    for i, scenario in enumerate(monitoring_news_sequence):
        sentiment_score = sentiment_analyzer.analyze_news_batch(scenario["news"])
        market_data = market_data_fetcher.get_gold_price()
        event_impact = scenario["event"]
        
        risk_score = risk_evaluator.calculate_risk_score(market_data, sentiment_score, event_impact)
        should_stop = risk_evaluator.should_stop_trading(risk_score)
        
        current_time = time.strftime("%H:%M:%S")
        print(f"{current_time} | 风险评分: {risk_score:.2f} | {'🛑 STOP' if should_stop else '✅ CONTINUE'}")
        
        if i < len(monitoring_news_sequence) - 1:
            time.sleep(1)  # 模拟时间间隔
    
    print("\n✅ 系统演示完成!")
    print("\n📋 部署说明:")
    print("1. 安装依赖: pip install -r requirements.txt")
    print("2. 配置API密钥: cp .env.example .env && 编辑.env文件")
    print("3. 启动服务: python stable_main.py")
    print("4. 调用API: POST http://localhost:8000/analyze_risk")
    print("\n💡 系统特点:")
    print("- 支持无API密钥的备用模式")
    print("- 实时舆情分析和风险评估")
    print("- 可集成到任何交易系统")
    print("- 模块化设计，易于扩展")

if __name__ == "__main__":
    run_complete_system_demo()