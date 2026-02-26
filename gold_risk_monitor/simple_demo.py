"""
简化版演示脚本 - 无需启动服务
"""
import json
from datetime import datetime

def calculate_risk_score(sentiment_score, event_impact, historical_prob=0.3, spread_speed=0.5):
    """计算风险评分"""
    weights = {
        'sentiment': 0.4,
        'event': 0.3, 
        'historical': 0.2,
        'spread': 0.1
    }
    
    risk_score = (
        weights['sentiment'] * abs(sentiment_score) +
        weights['event'] * event_impact +
        weights['historical'] * historical_prob +
        weights['spread'] * spread_speed
    )
    
    return min(risk_score, 1.0)

def should_stop_trading(risk_score, threshold=0.75):
    """判断是否停止交易"""
    return risk_score >= threshold

def demo_scenarios():
    """演示不同场景"""
    print("🎯 黄金风险监控系统 - 简化演示")
    print("=" * 60)
    
    scenarios = [
        {
            "name": "🔥 高风险场景 - 地缘政治危机 + 超预期CPI",
            "sentiment": -0.85,  # 强烈负面情绪
            "event_impact": 0.95,  # 高冲击事件
            "historical_prob": 0.8,  # 历史高波动概率
            "expected_volatility": "±150美元"
        },
        {
            "name": "⚠️ 中等风险场景 - 温和经济数据",
            "sentiment": -0.3,   # 轻微负面
            "event_impact": 0.4,   # 中等冲击
            "historical_prob": 0.25, # 历史低波动概率  
            "expected_volatility": "±60美元"
        },
        {
            "name": "✅ 低风险场景 - 平静市场",
            "sentiment": 0.1,    # 中性偏正面
            "event_impact": 0.1,   # 低冲击
            "historical_prob": 0.1,  # 历史极低波动概率
            "expected_volatility": "±20美元"
        }
    ]
    
    for i, scenario in enumerate(scenarios, 1):
        risk_score = calculate_risk_score(
            scenario['sentiment'],
            scenario['event_impact'],
            scenario['historical_prob']
        )
        stop_trading = should_stop_trading(risk_score)
        
        print(f"\n{i}. {scenario['name']}")
        print(f"   情绪强度: {abs(scenario['sentiment']):.2f}")
        print(f"   事件冲击: {scenario['event_impact']:.2f}")
        print(f"   历史概率: {scenario['historical_prob']:.2f}")
        print(f"   风险评分: {risk_score:.2f}")
        print(f"   预期波动: {scenario['expected_volatility']}")
        print(f"   🚨 建议操作: {'🛑 停止新交易' if stop_trading else '✅ 可正常交易'}")

def test_real_time_simulation():
    """模拟实时监控"""
    print("\n\n📊 实时监控模拟")
    print("=" * 60)
    
    # 模拟新闻事件流
    news_events = [
        {"time": "14:30", "title": "CPI数据发布", "sentiment": -0.7, "impact": 0.8},
        {"time": "14:35", "title": "地缘政治紧张", "sentiment": -0.9, "impact": 0.9},
        {"time": "14:40", "title": "美联储讲话", "sentiment": 0.2, "impact": 0.3}
    ]
    
    print("时间线分析:")
    cumulative_risk = 0
    for event in news_events:
        risk_contribution = calculate_risk_score(
            event['sentiment'], 
            event['impact'],
            0.5  # 假设历史概率
        )
        cumulative_risk = max(cumulative_risk, risk_contribution)
        action = "🛑 STOP" if should_stop_trading(cumulative_risk) else "✅ CONTINUE"
        
        print(f"  {event['time']} | {event['title']:<15} | 风险: {cumulative_risk:.2f} | {action}")

if __name__ == "__main__":
    demo_scenarios()
    test_real_time_simulation()
    
    print(f"\n🕒 演示完成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("💡 提示: 完整版系统支持API调用、自动化监控和实时数据采集")