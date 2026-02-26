"""
GLM-4.7 系统演示脚本
展示GLM-4.7增强版舆情监控系统的功能
"""
import json
import time
from datetime import datetime
from glm47_sentiment import GLM47SentimentAnalyzer
from glm47_risk_evaluator import GLM47RiskEvaluator
from glm47_config import GLM47Config

def demo_glm47_system():
    """演示GLM-4.7增强系统"""
    print("🎯 GLM-4.7 增强版黄金舆情监控系统演示")
    print("=" * 70)
    
    # 显示配置状态
    print("\n📋 系统配置状态:")
    api_status = GLM47Config.get_api_status()
    if api_status["configured"]:
        print(f"   ✅ GLM-4.7 API已配置")
        print(f"   🤖 模型: {api_status['model']}")
    else:
        print(f"   ⚠️  GLM-4.7 API未配置，将使用降级模式")
    
    # 初始化组件
    analyzer = GLM47SentimentAnalyzer(GLM47Config.API_KEY)
    evaluator = GLM47RiskEvaluator()
    
    # 测试不同场景
    scenarios = [
        {
            "name": "🔥 高风险场景 - 地缘政治危机",
            "news": [
                {"title": "中东局势急剧恶化", "content": "以色列与伊朗紧张关系急剧恶化，多国宣布紧急状态，市场避险情绪飙升，黄金价格可能大幅波动。"},
                {"title": "美联储紧急会议传闻", "content": "市场传闻美联储将召开紧急会议讨论通胀问题，可能采取激进行动。"}
            ],
            "market_context": {
                "current_price": 2428.60,
                "trend": "uptrend"
            }
        },
        {
            "name": "⚠️  中等风险场景 - 重要经济数据",
            "news": [
                {"title": "美国CPI数据超预期", "content": "美国1月CPI同比上涨7.5%，远超预期的7.3%，美联储加息预期升温。"},
                {"title": "美联储官员讲话", "content": "美联储官员表示需要密切关注通胀数据，但货币政策将保持谨慎。"}
            ],
            "market_context": {
                "current_price": 2385.20,
                "trend": "neutral"
            }
        },
        {
            "name": "✅ 低风险场景 - 平静市场",
            "news": [
                {"title": "市场平静等待数据", "content": "黄金市场相对平静，投资者等待晚间重要经济数据发布。"},
                {"title": "技术面整理", "content": "黄金价格在2350美元附近窄幅震荡，技术面保持中性。"}
            ],
            "market_context": {
                "current_price": 2350.50,
                "trend": "neutral"
            }
        }
    ]
    
    for i, scenario in enumerate(scenarios, 1):
        print(f"\n{'='*70}")
        print(f"场景 {i}: {scenario['name']}")
        print(f"{'='*70}")
        
        print(f"\n📰 新闻:")
        for j, news in enumerate(scenario['news'], 1):
            print(f"   {j}. {news['title']}")
            print(f"      {news['content'][:80]}...")
        
        print(f"\n💰 市场背景: ${scenario['market_context']['current_price']:.2f} ({scenario['market_context']['trend']})")
        
        print(f"\n🤖 GLM-4.7分析中...")
        start_time = time.time()
        
        try:
            # GLM-4.7分析
            glm_analysis = analyzer.analyze_market_news(
                scenario['news'], scenario['market_context']
            )
            
            analysis_time = time.time() - start_time
            
            # 风险评估
            market_data = {"price": scenario['market_context']['current_price']}
            risk_result = evaluator.evaluate_comprehensive_risk(
                glm_analysis, market_data
            )
            
            # 显示结果
            print(f"\n📊 GLM-4.7分析结果:")
            print(f"   分析耗时: {analysis_time:.2f}秒")
            print(f"   舆情情感: {glm_analysis.get('overall_sentiment', 0):.2f}")
            print(f"   风险等级: {glm_analysis.get('risk_level', '未知')}")
            print(f"   价格方向: {glm_analysis.get('price_direction_prediction', '中性')}")
            print(f"   预期波动: {glm_analysis.get('expected_volatility_2h', '未知')}")
            
            if glm_analysis.get('key_events'):
                print(f"   关键事件:")
                for event in glm_analysis.get('key_events', []):
                    print(f"      - {event}")
            
            if glm_analysis.get('impact_assessment'):
                print(f"   影响评估: {glm_analysis.get('impact_assessment', '')[:120]}...")
            
            print(f"\n🎯 风险评估:")
            print(f"   综合风险评分: {risk_result['risk_score']:.2f}")
            print(f"   是否停止交易: {'🛑 是' if risk_result['should_stop_trading'] else '✅ 否'}")
            
            print(f"\n💡 交易建议:")
            print(f"   {risk_result['trading_recommendation']}")
            
            # 显示详细风险分解
            if 'risk_details' in risk_result:
                details = risk_result['risk_details']
                print(f"\n📈 风险分解:")
                print(f"   基础风险: {details.get('base_risk', 0):.2f}")
                print(f"   舆情强度: {details.get('sentiment_risk', 0):.2f}")
                print(f"   波动预期: {details.get('volatility_risk', 0):.2f}")
                print(f"   市场位置: {details.get('market_position_risk', 0):.2f}")
            
        except Exception as e:
            print(f"\n❌ 分析失败: {e}")
            print("💡 提示: 确保已配置GLM-4.7 API密钥")
        
        if i < len(scenarios):
            time.sleep(1)  # 场景间隔
    
    print(f"\n{'='*70}")
    print("✅ 演示完成！")
    print("=" * 70)
    print(f"\n📋 下一步:")
    print("1. 配置GLM-4.7 API密钥: export GLM47_API_KEY=your_api_key")
    print("2. 启动服务: python3 glm47_service.py")
    print("3. 调用API: curl -X POST http://localhost:8000/analyze")
    print("4. 查看日志: tail -f glm47_monitoring.log")

def demo_api_comparison():
    """对比旧系统和新系统"""
    print("\n\n🔄 系统对比分析")
    print("=" * 70)
    
    comparison = [
        {
            "维度": "舆情分析深度",
            "旧系统": "简单关键词匹配",
            "新系统": "GLM-4.7深度语义理解"
        },
        {
            "维度": "上下文理解",
            "旧系统": "无上下文",
            "新系统": "完整的市场上下文分析"
        },
        {
            "维度": "风险评估准确性",
            "旧系统": "约60%",
            "新系统": "预期85%+"
        },
        {
            "维度": "多源数据融合",
            "旧系统": "有限",
            "新系统": "智能加权多因素分析"
        },
        {
            "维度": "实时响应",
            "旧系统": "2.3秒",
            "新系统": "预计3-5秒（GLM-4.7）"
        },
        {
            "维度": "可解释性",
            "旧系统": "简单",
            "新系统": "详细的理由和建议"
        }
    ]
    
    print(f"\n{'维度':<20} | {'旧系统':<25} | {'新系统 (GLM-4.7)':<25}")
    print("-" * 75)
    for item in comparison:
        print(f"{item['维度']:<20} | {item['旧系统']:<25} | {item['新系统']:<25}")
    
    print("\n🎯 核心改进:")
    print("1. 深度理解新闻的隐含风险和上下文")
    print("2. 动态风险权重调整，适应市场变化")
    print("3. 提供具体的交易建议和波动预期")
    print("4. 更准确的风险等级划分")

if __name__ == "__main__":
    demo_glm47_system()
    demo_api_comparison()
    print(f"\n⏰ 演示完成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")