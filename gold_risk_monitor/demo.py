"""
系统演示脚本
"""
import requests
import json
import time
from test_data import TEST_NEWS_DATA, TEST_ECONOMIC_EVENTS

def demo_risk_analysis():
    """演示风险分析流程"""
    print("🚀 黄金风险监控系统演示")
    print("=" * 50)
    
    # 模拟测试数据
    print("📊 测试数据准备:")
    print(f"   - 新闻条数: {len(TEST_NEWS_DATA)}")
    print(f"   - 经济事件: {len(TEST_ECONOMIC_EVENTS)}")
    print()
    
    # 调用API进行风险分析
    print("🔍 执行风险分析...")
    try:
        response = requests.post("http://localhost:8000/analyze_risk", timeout=10)
        result = response.json()
        
        print("✅ 分析结果:")
        print(f"   风险评分: {result.get('risk_score', 'N/A'):.2f}")
        print(f"   停止交易: {'是' if result.get('stop_trading') else '否'}")
        print(f"   时间戳: {result.get('timestamp', 'N/A')}")
        
        # 风险等级判断
        risk_score = result.get('risk_score', 0)
        if risk_score >= 0.75:
            print("⚠️  高风险警告: 建议暂停新交易!")
        elif risk_score >= 0.5:
            print("🔶 中等风险: 保持谨慎，减少仓位")
        else:
            print("✅ 低风险: 可正常交易")
            
    except Exception as e:
        print(f"❌ API调用失败: {e}")
        print("💡 请确保服务已启动: python main.py")

def demo_historical_scenarios():
    """演示历史场景回测"""
    print("\n📈 历史场景回测演示")
    print("=" * 50)
    
    scenarios = [
        {
            "name": "2020年3月疫情恐慌",
            "sentiment": -0.9,
            "event_impact": 0.95,
            "expected_volatility": "±150美元"
        },
        {
            "name": "2022年俄乌冲突",
            "sentiment": -0.85,
            "event_impact": 0.9,
            "expected_volatility": "±130美元"
        },
        {
            "name": "正常市场日",
            "sentiment": 0.1,
            "event_impact": 0.2,
            "expected_volatility": "±30美元"
        }
    ]
    
    for scenario in scenarios:
        risk_score = (
            0.4 * abs(scenario["sentiment"]) +
            0.3 * scenario["event_impact"] +
            0.2 * (0.8 if "恐慌" in scenario["name"] or "冲突" in scenario["name"] else 0.2) +
            0.1 * 0.6
        )
        should_stop = risk_score >= 0.75
        
        print(f"场景: {scenario['name']}")
        print(f"  风险评分: {risk_score:.2f}")
        print(f"  预期波动: {scenario['expected_volatility']}")
        print(f"  建议操作: {'停止交易' if should_stop else '正常交易'}")
        print()

if __name__ == "__main__":
    demo_risk_analysis()
    demo_historical_scenarios()