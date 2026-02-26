"""
基于GLM-4.7的黄金舆情监控系统 - 主服务
"""
from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import time
import os
from datetime import datetime
from glm47_sentiment import GLM47SentimentAnalyzer
from glm47_risk_evaluator import GLM47RiskEvaluator

# 从环境变量获取GLM-4.7 API密钥
GLM47_API_KEY = os.getenv("GLM47_API_KEY", "")

class GLM47GoldRiskHandler(BaseHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        # 初始化GLM-4.7组件
        self.sentiment_analyzer = GLM47SentimentAnalyzer(GLM47_API_KEY)
        self.risk_evaluator = GLM47RiskEvaluator()
        super().__init__(*args, **kwargs)
    
    def do_GET(self):
        if self.path == '/health':
            self._json_response({
                "status": "healthy",
                "version": "2.0.0 (GLM-4.7 Enhanced)",
                "glm47_enabled": bool(GLM47_API_KEY),
                "timestamp": datetime.now().isoformat()
            })
        elif self.path == '/status':
            self._json_response({
                "status": "running",
                "glm47_api_configured": bool(GLM47_API_KEY),
                "monitoring_active": True,
                "uptime": time.time() - self.server.start_time
            })
        else:
            self.send_response(404)
            self.end_headers()
    
    def do_POST(self):
        if self.path == '/analyze':
            self._handle_analyze()
        elif self.path == '/analyze_with_news':
            self._handle_analyze_with_news()
        else:
            self.send_response(404)
            self.end_headers()
    
    def _handle_analyze(self):
        """处理标准分析请求（使用模拟新闻）"""
        try:
            # 模拟当前市场新闻
            mock_news = self._get_mock_news()
            market_context = self._get_market_context()
            
            # GLM-4.7分析
            glm_analysis = self.sentiment_analyzer.analyze_market_news(
                mock_news, market_context
            )
            
            # 风险评估
            market_data = self._get_market_data()
            risk_result = self.risk_evaluator.evaluate_comprehensive_risk(
                glm_analysis, market_data
            )
            
            # 整合响应
            response = {
                **risk_result,
                "glm_analysis_summary": {
                    "sentiment": glm_analysis.get("overall_sentiment"),
                    "risk_level": glm_analysis.get("risk_level"),
                    "key_events": glm_analysis.get("key_events", []),
                    "price_direction": glm_analysis.get("price_direction_prediction")
                },
                "current_market": market_context,
                "analysis_method": "GLM-4.7 Deep Analysis" if GLM47_API_KEY else "Fallback Analysis"
            }
            
            self._json_response(response)
            self._log_analysis(response)
            
        except Exception as e:
            self._error_response(str(e))
    
    def _handle_analyze_with_news(self):
        """处理自定义新闻分析请求"""
        try:
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            request_data = json.loads(post_data)
            
            news_list = request_data.get('news', [])
            market_context = request_data.get('market_context', {})
            
            # GLM-4.7分析
            glm_analysis = self.sentiment_analyzer.analyze_market_news(
                news_list, market_context
            )
            
            # 风险评估
            market_data = self._get_market_data()
            risk_result = self.risk_evaluator.evaluate_comprehensive_risk(
                glm_analysis, market_data
            )
            
            response = {
                **risk_result,
                "glm_analysis": glm_analysis,
                "input_news_count": len(news_list)
            }
            
            self._json_response(response)
            
        except Exception as e:
            self._error_response(str(e))
    
    def _get_mock_news(self):
        """获取模拟新闻"""
        return [
            {
                "title": "中东地缘政治紧张局势升级",
                "content": "以色列与伊朗紧张关系急剧恶化，市场避险情绪飙升，黄金价格可能大幅波动。"
            },
            {
                "title": "美联储主席发表重要讲话",
                "content": "美联储主席表示通胀数据仍然高于预期，可能需要推迟降息计划。这可能导致美元走强，黄金承压。"
            }
        ]
    
    def _get_market_context(self):
        """获取市场上下文"""
        return {
            "current_price": 2350.50,
            "trend": "neutral",
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
    
    def _get_market_data(self):
        """获取市场数据"""
        return {
            "symbol": "XAUUSD",
            "price": 2350.50,
            "volume": 15000,
            "daily_high": 2365.00,
            "daily_low": 2340.00
        }
    
    def _json_response(self, data):
        """发送JSON响应"""
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps(data, ensure_ascii=False, indent=2).encode('utf-8'))
    
    def _error_response(self, error_message):
        """发送错误响应"""
        self.send_response(500)
        self.send_header('Content-type', 'application/json')
        self.end_headers()
        error_response = {
            "error": error_message,
            "risk_score": 1.0,
            "should_stop_trading": True,
            "trading_recommendation": f"系统错误: {error_message}，建议暂停交易",
            "timestamp": datetime.now().isoformat()
        }
        self.wfile.write(json.dumps(error_response, ensure_ascii=False).encode('utf-8'))
    
    def _log_analysis(self, response):
        """记录分析日志"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        risk_score = response.get("risk_score", 0)
        should_stop = response.get("should_stop_trading", False)
        recommendation = response.get("trading_recommendation", "")[:100]
        
        log_entry = f"{timestamp} | 风险: {risk_score:.2f} | {'STOP' if should_stop else 'CONTINUE'} | {recommendation}"
        
        print(log_entry)
        
        # 写入日志文件
        try:
            with open("glm47_monitoring.log", "a", encoding="utf-8") as f:
                f.write(log_entry + "\n")
        except:
            pass
    
    def log_message(self, format, *args):
        """重写日志方法，减少控制台输出"""
        pass

class GLM47Server:
    def __init__(self, host='0.0.0.0', port=8000):
        self.host = host
        self.port = port
        self.server = HTTPServer((host, port), GLM47GoldRiskHandler)
        self.server.start_time = time.time()
    
    def start(self):
        print("🚀 GLM-4.7 增强版黄金风险监控系统启动")
        print("=" * 60)
        print(f"📡 服务地址: http://{self.host}:{self.port}")
        print(f"🤖 GLM-4.7状态: {'✅ 已启用' if GLM47_API_KEY else '⚠️ 使用降级模式'}")
        print(f"⏰ 启动时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 60)
        print("📋 API端点:")
        print("  GET  /health          - 健康检查")
        print("  GET  /status          - 系统状态")
        print("  POST /analyze        - 标准分析（模拟新闻）")
        print("  POST /analyze_with_news - 自定义新闻分析")
        print("=" * 60)
        self.server.serve_forever()

def main():
    server = GLM47Server()
    server.start()

if __name__ == "__main__":
    main()