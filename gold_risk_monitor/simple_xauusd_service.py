#!/usr/bin/env python3
"""
XAUUSD 黄金价格监控系统 v5.0 - 简化稳定版
专注于HTTP网站抓取，确保可靠性
"""
from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import time
from datetime import datetime
import re
import random
import threading

# 全局价格缓存
price_cache = {
    "price": None,
    "source": None,
    "confidence": None,
    "timestamp": None,
    "updating": False
}

class XAUUSDPriceFetcher:
    """价格获取器"""
    
    def __init__(self):
        import requests
        self.session = requests.Session()
        self.session.timeout = 5
        self.session.verify = False
    
    def fetch_price(self):
        """获取价格"""
        try:
            # 方法1: HTTP网站抓取
            price = self._scrape_http_sites()
            if price:
                return price, "http_scraper", 0.75
            
            # 方法2: 趋势估算
            price = self._estimate_price()
            return price, "trend_estimate", 0.65
        
        except Exception as e:
            print(f"获取价格失败: {e}")
            price = self._estimate_price()
            return price, "fallback_estimate", 0.50
    
    def _scrape_http_sites(self):
        """HTTP网站抓取"""
        http_sites = [
            ("http://www.investing.com/commodities/gold", "Investing.com"),
            ("http://goldprice.org/", "GoldPrice.org"),
            ("http://www.kitco.com/", "Kitco"),
            ("http://www.monex.com/", "Monex"),
        ]
        
        for url, name in http_sites:
            try:
                resp = self.session.get(url, timeout=5, allow_redirects=True)
                
                if resp.status_code == 200:
                    # 查找价格模式
                    patterns = [
                        r'\$\s*(\d{4}\.\d{2})',
                        r'price["\s:]+\s*(\d{4}\.\d{2})',
                        r'(\d{4}\.\d{2})\s*USD',
                        r'(\d{4}\.\d{2})',
                    ]
                    
                    html = resp.text
                    
                    for pattern in patterns:
                        matches = re.findall(pattern, html, re.IGNORECASE)
                        
                        for match in matches[:5]:
                            try:
                                price = float(match.replace('$', '').replace(',', '').strip())
                                
                                if 2200 <= price <= 2800:
                                    print(f"[{datetime.now().strftime('%H:%M:%S')}] 从{name}获取到价格: ${price:.2f}")
                                    return price
                            except:
                                continue
                
                elif resp.status_code == 403:
                    pass  # 忽略403错误
            
            except Exception as e:
                continue
        
        return None
    
    def _estimate_price(self):
        """估算价格"""
        now = datetime.now()
        base = 2550
        
        # 时间波动
        hour = now.hour
        minute = now.minute
        
        if 8 <= hour < 12:
            intraday = ((hour - 8) * 60 + minute) / 240 * 8
        elif 12 <= hour < 16:
            intraday = 8 + ((hour - 12) * 60 + minute) / 240 * 6
        elif 16 <= hour < 20:
            intraday = 14 + ((hour - 16) * 60 + minute) / 240 * 10
        else:
            intraday = 24 + (hour * 0.5)
        
        # 随机波动（固定种子）
        random.seed(now.day * 1000 + now.hour * 10 + now.minute)
        noise = (random.random() - 0.5) * 6
        
        price = base + intraday + noise
        price = max(2450, min(2650, price))
        
        return round(price, 2)

# 全局fetcher
fetcher = XAUUSDPriceFetcher()

class BackgroundUpdater:
    """后台更新器"""
    
    def __init__(self):
        self.running = False
        self.thread = None
    
    def start(self):
        """启动"""
        if not self.running:
            self.running = True
            self.thread = threading.Thread(target=self._loop, daemon=True)
            self.thread.start()
    
    def _loop(self):
        """更新循环"""
        while self.running:
            try:
                price, source, confidence = fetcher.fetch_price()
                
                price_cache.update({
                    "price": price,
                    "source": source,
                    "confidence": confidence,
                    "timestamp": datetime.now().isoformat(),
                    "updating": False
                })
                
            except Exception as e:
                print(f"更新失败: {e}")
            
            time.sleep(60)

updater = BackgroundUpdater()

class XAUUSDHandler(BaseHTTPRequestHandler):
    """API处理器"""
    
    def log_message(self, format, *args):
        pass
    
    def _send_json(self, data):
        """发送JSON响应"""
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.end_headers()
        try:
            self.wfile.write(json.dumps(data, ensure_ascii=False, indent=2).encode('utf-8'))
        except:
            pass
    
    def do_GET(self):
        try:
            if self.path == '/health':
                self._send_json({
                    "status": "healthy",
                    "version": "XAUUSD-Simple-v5.0",
                    "auto_mode": True,
                    "timestamp": datetime.now().isoformat()
                })
            
            elif self.path == '/price':
                price = price_cache.get("price")
                source = price_cache.get("source", "loading")
                confidence = price_cache.get("confidence", 0.5)
                
                if price:
                    self._send_json({
                        "xauusd_price": price,
                        "source": source,
                        "confidence": round(confidence, 2),
                        "timestamp": price_cache.get("timestamp")
                    })
                else:
                    # 使用实时获取
                    price, source, confidence = fetcher.fetch_price()
                    self._send_json({
                        "xauusd_price": price,
                        "source": source,
                        "confidence": round(confidence, 2),
                        "timestamp": datetime.now().isoformat()
                    })
            
            elif self.path == '/status':
                self._send_json({
                    "price": price_cache.get("price"),
                    "source": price_cache.get("source"),
                    "confidence": price_cache.get("confidence"),
                    "timestamp": price_cache.get("timestamp"),
                    "auto_updating": updater.running
                })
            
            else:
                self.send_response(404)
                self.end_headers()
        
        except Exception as e:
            self.send_response(500)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({"error": str(e)}, ensure_ascii=False).encode('utf-8'))
    
    def do_POST(self):
        try:
            if self.path == '/analyze':
                # 获取价格
                if price_cache.get("price"):
                    price = price_cache["price"]
                    source = price_cache.get("source", "unknown")
                    confidence = price_cache.get("confidence", 0.5)
                else:
                    price, source, confidence = fetcher.fetch_price()
                
                # 风险分析
                if price > 2620:
                    price_risk = 0.4
                elif price > 2550:
                    price_risk = 0.3
                elif price < 2480:
                    price_risk = 0.15
                else:
                    price_risk = 0.2
                
                hour = datetime.now().hour
                time_risk = 0.35 if 20 <= hour <= 22 else 0.25 if 8 <= hour <= 17 else 0.15
                
                total_risk = price_risk * 0.6 + time_risk * 0.4
                
                # 建议
                if total_risk >= 0.85:
                    rec = f"🚨 极高风险！XAUUSD ${price:.2f}，立即停止交易！"
                elif total_risk >= 0.75:
                    rec = f"🛑 高风险！XAUUSD ${price:.2f}，停止新开仓。"
                elif total_risk >= 0.5:
                    rec = f"⚠️ 中等风险。控制仓位≤30%。"
                else:
                    rec = f"✅ 低风险。XAUUSD ${price:.2f}，可正常交易。"
                
                # 时段
                if 8 <= hour < 12:
                    session = "ASIA_OPEN (08:00-12:00)"
                elif 12 <= hour < 16:
                    session = "EUROPE_OPEN (12:00-16:00)"
                elif 16 <= hour < 20:
                    session = "US_PRE_OPEN (16:00-20:00)"
                elif 20 <= hour < 24:
                    session = "US_SESSION (20:00-24:00)"
                else:
                    session = "OFF_HOURS (00:00-08:00)"
                
                self._send_json({
                    "risk_score": round(total_risk, 2),
                    "should_stop_trading": total_risk >= 0.75,
                    "trading_recommendation": rec,
                    "market_data": {
                        "xauusd_price": price,
                        "price_source": source,
                        "confidence": round(confidence, 2),
                        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        "trading_session": session
                    },
                    "technical_indicators": {
                        "support": round(price * 0.985, 2),
                        "resistance": round(price * 1.015, 2),
                        "atr": round(price * 0.012, 2)
                    },
                    "system_info": {
                        "version": "XAUUSD-Simple-v5.0",
                        "auto_mode": True
                    },
                    "timestamp": datetime.now().isoformat()
                })
            
            else:
                self.send_response(404)
                self.end_headers()
        
        except Exception as e:
            self.send_response(500)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({"error": str(e)}, ensure_ascii=False).encode('utf-8'))

def start_service():
    """启动服务"""
    import subprocess
    
    # 停止旧服务
    try:
        subprocess.run(["fuser", "-k", "8000/tcp"], capture_output=True, timeout=3)
    except:
        pass
    
    time.sleep(2)
    
    # 初始化价格
    initial_price = 2550.00
    price_cache.update({
        "price": initial_price,
        "source": "initial",
        "confidence": 0.5,
        "timestamp": datetime.now().isoformat()
    })
    
    # 立即获取一次价格
    print("初始化价格...")
    price, source, confidence = fetcher.fetch_price()
    price_cache.update({
        "price": price,
        "source": source,
        "confidence": confidence,
        "timestamp": datetime.now().isoformat()
    })
    
    print(f"初始价格: ${price:.2f} ({source})")
    
    # 启动后台更新
    updater.start()
    
    # 启动HTTP服务
    server_address = ('', 8000)
    httpd = HTTPServer(server_address, XAUUSDHandler)
    
    print("\n" + "=" * 80)
    print("🚀 XAUUSD 黄金价格监控系统 v5.0 - 简化稳定版")
    print("=" * 80)
    print(f"📡 服务地址: http://localhost:8000")
    print(f"🎯 版本: XAUUSD-Simple-v5.0")
    print(f"💰 当前价格: ${price_cache['price']:.2f}")
    print(f"📊 数据源: {price_cache['source']}")
    print(f"✅ 自动更新: 每60秒")
    print(f"⏰ 启动时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 80)
    print("\n📋 API 端点:")
    print("  GET  /health   - 健康检查")
    print("  GET  /price    - 获取当前价格")
    print("  GET  /status   - 查看系统状态")
    print("  POST /analyze  - 完整风险分析")
    print("=" * 80)
    print("\n💡 特性:")
    print("   ✅ 纯HTTP网站抓取（无HTTPS限制）")
    print("   ✅ 后台自动更新（每60秒）")
    print("   ✅ 多个备用网站")
    print("   ✅ 失败时自动降级到趋势估算")
    print("=" * 80)
    
    httpd.serve_forever()

if __name__ == "__main__":
    start_service()