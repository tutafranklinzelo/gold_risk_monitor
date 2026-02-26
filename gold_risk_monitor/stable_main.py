"""
稳定版黄金风险监控系统 - 主应用入口
"""
from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import threading
import time
from urllib.parse import urlparse
from fallback_sentiment import FallbackSentimentAnalyzer
from fallback_market import FallbackMarketData
from risk_evaluator import RiskEvaluator

class GoldRiskHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/health':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            response = {"status": "healthy", "version": "1.0.0"}
            self.wfile.write(json.dumps(response).encode())
        else:
            self.send_response(404)
            self.end_headers()
    
    def do_POST(self):
        if self.path == '/analyze_risk':
            try:
                # 模拟数据采集
                market_data = FallbackMarketData().get_gold_price()
                news_data = [
                    {"title": "模拟新闻", "content": "地缘政治紧张局势升级"},
                    {"title": "经济数据", "content": "CPI数据超预期"}
                ]
                
                # 舆情分析
                analyzer = FallbackSentimentAnalyzer()
                sentiment_score = analyzer.analyze_news_batch(news_data)
                event_impact = 0.8  # 模拟事件冲击
                
                # 风险评估
                evaluator = RiskEvaluator()
                risk_score = evaluator.calculate_risk_score(
                    market_data, sentiment_score, event_impact
                )
                should_stop_trading = evaluator.should_stop_trading(risk_score)
                
                response = {
                    "risk_score": risk_score,
                    "stop_trading": should_stop_trading,
                    "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
                    "market_price": market_data["price"],
                    "sentiment_score": sentiment_score
                }
                
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps(response).encode())
                
            except Exception as e:
                self.send_response(500)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                error_response = {"error": str(e), "stop_trading": False}
                self.wfile.write(json.dumps(error_response).encode())
        else:
            self.send_response(404)
            self.end_headers()

def run_server():
    server_address = ('', 8000)
    httpd = HTTPServer(server_address, GoldRiskHandler)
    print("🚀 黄金风险监控系统已启动")
    print("📡 服务地址: http://localhost:8000")
    print("🧪 测试命令: curl -X POST http://localhost:8000/analyze_risk")
    httpd.serve_forever()

if __name__ == "__main__":
    run_server()