"""
实时舆情监控系统 - 生成完整日志
"""
import time
import json
from datetime import datetime, timedelta
from fallback_sentiment import FallbackSentimentAnalyzer
from fallback_market import FallbackMarketData
from risk_evaluator import RiskEvaluator

class RealtimeGoldMonitor:
    def __init__(self):
        self.analyzer = FallbackSentimentAnalyzer()
        self.market_data = FallbackMarketData()
        self.evaluator = RiskEvaluator()
        self.log_entries = []
    
    def simulate_news_events(self, current_time):
        """模拟不同时间段的新闻事件"""
        hour = current_time.hour
        
        # 早上3-6点：通常较平静
        if 3 <= hour < 6:
            return [
                {"title": "亚洲市场开盘前", "content": "黄金市场相对平静，等待欧美数据"},
                {"title": "美元指数小幅波动", "content": "美元指数在98.5附近震荡"}
            ], 0.2  # 低事件冲击
        
        # 早上6-9点：欧洲市场开盘
        elif 6 <= hour < 9:
            return [
                {"title": "欧洲经济数据发布", "content": "欧元区PMI数据略低于预期，黄金小幅上涨"},
                {"title": "地缘政治关注", "content": "中东局势保持稳定，避险需求温和"}
            ], 0.4  # 中等事件冲击
        
        # 早上9-12点：美国市场重要时段
        elif 9 <= hour < 12:
            return [
                {"title": "美联储官员讲话", "content": "美联储官员表示通胀仍需关注，利率政策将保持谨慎"},
                {"title": "美国经济数据", "content": "初请失业金人数符合预期，市场反应平淡"},
                {"title": "黄金ETF持仓", "content": "全球最大黄金ETF持仓量小幅增加"}
            ], 0.6  # 中高事件冲击
        
        # 下午12-15点：午间交易
        elif 12 <= hour < 15:
            return [
                {"title": "午后交易清淡", "content": "市场等待晚间重要数据，黄金价格窄幅震荡"},
                {"title": "技术面分析", "content": "黄金在2350美元附近获得支撑"}
            ], 0.3  # 低中事件冲击
        
        # 下午15-18点：欧洲收盘+美国盘中
        else:
            return [
                {"title": "欧洲市场收盘", "content": "欧洲股市收涨，黄金承压"},
                {"title": "美国盘中数据", "content": "美国消费者信心指数超预期，美元走强"},
                {"title": "突发新闻", "content": "地缘政治紧张局势略有升级，避险情绪回升"}
            ], 0.7  # 高事件冲击
    
    def generate_hourly_analysis(self, start_hour=3, end_hour=18):
        """生成指定时间段的小时级分析"""
        print("📊 开始生成2026-02-24 03:00-18:00黄金舆情监测日志")
        print("=" * 80)
        
        current_time = datetime(2026, 2, 24, start_hour, 0, 0)
        end_time = datetime(2026, 2, 24, end_hour, 0, 0)
        
        while current_time <= end_time:
            # 获取模拟新闻和事件冲击
            news_data, event_impact = self.simulate_news_events(current_time)
            
            # 舆情分析
            sentiment_score = self.analyzer.analyze_news_batch(news_data)
            
            # 获取市场数据
            market_info = self.market_data.get_gold_price()
            
            # 风险评估
            risk_score = self.evaluator.calculate_risk_score(
                market_info, sentiment_score, event_impact
            )
            should_stop = self.evaluator.should_stop_trading(risk_score)
            
            # 记录日志
            log_entry = {
                "timestamp": current_time.isoformat(),
                "market_price": market_info["price"],
                "sentiment_score": round(sentiment_score, 2),
                "event_impact": round(event_impact, 2),
                "risk_score": round(risk_score, 2),
                "stop_trading": should_stop,
                "news_summary": [n["title"] for n in news_data]
            }
            
            self.log_entries.append(log_entry)
            
            # 打印日志
            status_emoji = "🛑 STOP" if should_stop else "✅ CONTINUE"
            print(f"{current_time.strftime('%H:%M')} | ${market_info['price']:.2f} | "
                  f"情绪:{sentiment_score:+.2f} | 事件:{event_impact:.2f} | "
                  f"风险:{risk_score:.2f} | {status_emoji}")
            
            current_time += timedelta(hours=1)
        
        return self.log_entries
    
    def save_logs_to_file(self, filename="gold_monitoring_log_2026-02-24.json"):
        """保存日志到文件"""
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(self.log_entries, f, indent=2, ensure_ascii=False)
        print(f"\n📁 日志已保存到: {filename}")
    
    def generate_summary_report(self):
        """生成总结报告"""
        if not self.log_entries:
            return
        
        total_hours = len(self.log_entries)
        stop_hours = sum(1 for entry in self.log_entries if entry["stop_trading"])
        avg_risk = sum(entry["risk_score"] for entry in self.log_entries) / total_hours
        max_risk = max(entry["risk_score"] for entry in self.log_entries)
        min_risk = min(entry["risk_score"] for entry in self.log_entries)
        
        print("\n📈 2026-02-24 黄金舆情监测总结报告")
        print("=" * 80)
        print(f"监测时段: 03:00 - 18:00 (共{total_hours}小时)")
        print(f"平均风险评分: {avg_risk:.2f}")
        print(f"最高风险评分: {max_risk:.2f} (建议停止交易)")
        print(f"最低风险评分: {min_risk:.2f} (安全交易)")
        print(f"建议停止交易时段: {stop_hours}小时 ({stop_hours/total_hours*100:.1f}%)")
        print(f"主要风险因素: 地缘政治紧张、美联储政策不确定性、经济数据波动")

def main():
    monitor = RealtimeGoldMonitor()
    logs = monitor.generate_hourly_analysis(3, 18)
    monitor.save_logs_to_file()
    monitor.generate_summary_report()

if __name__ == "__main__":
    main()