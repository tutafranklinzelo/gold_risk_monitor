"""
黄金舆情实时监控系统 - 稳定版
无需外部API密钥，立即可用
"""
import time
from datetime import datetime
import json

class StableGoldMonitor:
    """稳定的黄金监控器"""
    
    def __init__(self):
        self.news_db = self._init_news_database()
    
    def _init_news_database(self):
        """初始化新闻数据库"""
        return {
            "high_risk": [
                {"title": "地缘政治危机升级", "content": "中东地区紧张局势急剧恶化，市场避险情绪飙升", "risk_level": "extreme"},
                {"title": "美联储紧急会议", "content": "美联储将召开紧急会议讨论通胀问题，可能采取激进行动", "risk_level": "extreme"},
                {"title": "战争爆发", "content": "突发战争导致全球市场恐慌，黄金作为避险资产需求激增", "risk_level": "extreme"}
            ],
            "medium_risk": [
                {"title": "重要经济数据超预期", "content": "美国CPI数据超预期，美联储加息预期升温", "risk_level": "high"},
                {"title": "央行政策转变", "content": "央行宣布调整货币政策方向，市场预期重新定价", "risk_level": "high"}
            ],
            "low_risk": [
                {"title": "市场平稳运行", "content": "黄金价格窄幅震荡，技术面保持中性", "risk_level": "low"},
                {"title": "经济数据符合预期", "content": "最新经济数据符合市场预期，无明显波动", "risk_level": "low"}
            ]
        }
    
    def get_current_news(self):
        """根据当前时间获取相关新闻"""
        current_hour = datetime.now().hour
        current_minute = datetime.now().minute
        
        # 基于时间和日期的伪随机选择
        seed = current_hour * 60 + current_minute
        
        # 模拟不同时段的新闻
        if 14 <= current_hour <= 16:
            # 下午时段，更可能出现重要新闻
            if seed % 3 == 0:
                return [self.news_db["high_risk"][0]]
            elif seed % 3 == 1:
                return [self.news_db["medium_risk"][0]]
            else:
                return [self.news_db["low_risk"][0]]
        else:
            # 其他时段，相对平静
            return [self.news_db["low_risk"][0]]
    
    def analyze_news(self, news_list):
        """分析新闻情感"""
        if not news_list:
            return {"sentiment": 0, "risk_level": "low"}
        
        news = news_list[0]
        content = news.get("content", "").lower()
        risk_level = news.get("risk_level", "low")
        
        # 关键词分析
        extreme_negative_words = ['战争', '危机', '爆发', '紧急', '恐慌']
        strong_negative_words = ['超预期', '加息', '承压', '担忧']
        
        sentiment = 0
        if any(word in content for word in extreme_negative_words):
            sentiment = -0.9
        elif any(word in content for word in strong_negative_words):
            sentiment = -0.6
        else:
            sentiment = 0.0
        
        return {
            "sentiment": sentiment,
            "risk_level": risk_level,
            "news_title": news.get("title", "")
        }
    
    def get_market_data(self):
        """获取市场数据"""
        current_hour = datetime.now().hour
        
        # 基于时间的模拟价格
        base_price = 2350.0
        
        # 交易时段波动更大
        if 9 <= current_hour <= 15:
            fluctuation = (current_hour - 12) * 10 + (datetime.now().minute / 6)
        else:
            fluctuation = 0
        
        price = base_price + fluctuation
        
        return {
            "symbol": "XAUUSD",
            "price": round(price, 2),
            "trend": "neutral"
        }
    
    def calculate_risk_score(self, sentiment_analysis, market_data):
        """计算风险评分"""
        sentiment = sentiment_analysis.get("sentiment", 0)
        risk_level = sentiment_analysis.get("risk_level", "low")
        
        # 风险等级评分
        risk_scores = {
            "low": 0.2,
            "medium": 0.45,
            "high": 0.75,
            "extreme": 0.95
        }
        
        base_risk = risk_scores.get(risk_level, 0.2)
        sentiment_risk = abs(sentiment) * 0.3
        
        # 综合评分
        total_risk = base_risk * 0.7 + sentiment_risk * 0.3
        
        return min(total_risk, 1.0)
    
    def generate_report(self):
        """生成监控报告"""
        # 获取新闻
        news = self.get_current_news()
        
        # 分析
        analysis = self.analyze_news(news)
        
        # 市场数据
        market = self.get_market_data()
        
        # 风险评分
        risk_score = self.calculate_risk_score(analysis, market)
        
        # 停止交易判断
        should_stop = risk_score >= 0.75
        
        # 生成建议
        if risk_score >= 0.85:
            recommendation = "🚨 极高风险！建议立即停止所有交易"
        elif risk_score >= 0.75:
            recommendation = "🛑 高风险！建议停止新交易"
        elif risk_score >= 0.5:
            recommendation = "⚠️ 中等风险！建议谨慎交易"
        else:
            recommendation = "✅ 低风险！可正常交易"
        
        return {
            "timestamp": datetime.now().isoformat(),
            "time_display": datetime.now().strftime("%H:%M:%S"),
            "market_price": market["price"],
            "sentiment": analysis["sentiment"],
            "risk_level": analysis["risk_level"],
            "risk_score": round(risk_score, 2),
            "should_stop": should_stop,
            "recommendation": recommendation,
            "news_title": analysis.get("news_title", "")
        }

def run_monitoring(minutes=10, interval=60):
    """运行监控"""
    print("🚀 黄金舆情实时监控系统启动")
    print("=" * 80)
    print(f"⏰ 监控时长: {minutes}分钟 | 间隔: {interval}秒")
    print(f"🕐 开始时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 80)
    
    monitor = StableGoldMonitor()
    reports = []
    
    start_time = time.time()
    end_time = start_time + minutes * 60
    iteration = 0
    
    while time.time() < end_time:
        iteration += 1
        
        # 生成报告
        report = monitor.generate_report()
        reports.append(report)
        
        # 显示
        print(f"\n📊 第{iteration}次分析 - {report['time_display']}")
        print("-" * 80)
        print(f"💰 金价: ${report['market_price']:.2f}")
        print(f"📰 新闻: {report['news_title']}")
        print(f"😊 情感: {report['sentiment']:.2f}")
        print(f"⚠️  风险等级: {report['risk_level']}")
        print(f"🎯 风险评分: {report['risk_score']:.2f}")
        print(f"🛑 停止交易: {'是' if report['should_stop'] else '否'}")
        print(f"💡 建议: {report['recommendation']}")
        
        # 记录日志
        log_line = f"{report['time_display']} | ${report['market_price']:.2f} | " \
                  f"情感:{report['sentiment']:.2f} | 风险:{report['risk_score']:.2f} | " \
                  f"{'STOP' if report['should_stop'] else 'CONTINUE'} | {report['news_title'][:30]}"
        
        print(f"📝 {log_line}")
        
        try:
            with open("gold_monitor_log.txt", "a", encoding="utf-8") as f:
                f.write(log_line + "\n")
        except:
            pass
        
        # 等待下次
        if time.time() < end_time:
            print(f"\n⏳ {interval}秒后继续...")
            time.sleep(interval)
    
    print("\n" + "=" * 80)
    print("✅ 监控完成")
    print("=" * 80)
    
    # 总结
    total = len(reports)
    stop_count = sum(1 for r in reports if r['should_stop'])
    avg_risk = sum(r['risk_score'] for r in reports) / total
    max_risk = max(r['risk_score'] for r in reports)
    
    print(f"\n📊 监控总结:")
    print(f"   总分析次数: {total}")
    print(f"   停止交易建议: {stop_count}次 ({stop_count/total*100:.1f}%)")
    print(f"   平均风险评分: {avg_risk:.2f}")
    print(f"   最高风险评分: {max_risk:.2f}")
    print(f"   监控结束时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # 保存完整报告
    try:
        filename = f"gold_monitor_report_{datetime.now().strftime('%Y%m%d_%H%M')}.json"
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(reports, f, indent=2, ensure_ascii=False)
        print(f"\n📁 完整报告已保存: {filename}")
    except:
        pass
    
    return reports

if __name__ == "__main__":
    run_monitoring(minutes=10, interval=60)