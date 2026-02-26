#!/usr/bin/env python3
"""
XAUUSD 真实价格获取器 - 解决HTTPS限制方案
使用多种绕过方法
"""
import requests
import socket
import ssl
import urllib3
import json
from datetime import datetime
import re

# 禁用SSL验证警告
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

class HTTPSWorkaroundFetcher:
    """绕过HTTPS限制的价格获取器"""
    
    def __init__(self):
        self.session = requests.Session()
        self.session.verify = False  # 禁用SSL验证
        self.session.timeout = 10
        
        # 尝试多种HTTP代理和转发服务
        self.http_proxies = [
            None,  # 直接连接
            "http://proxy.server:8080",  # 如果有代理
        ]
        
        # 使用CORS代理服务
        self.cors_proxies = [
            "https://api.allorigins.win/raw?url=",
            "https://corsproxy.io/?",
            "https://cors-anywhere.herokuapp.com/",
        ]
    
    def fetch_via_cors_proxy(self, target_url):
        """通过CORS代理访问HTTPS资源"""
        for proxy_base in self.cors_proxies:
            try:
                full_url = proxy_base + target_url
                print(f"  尝试CORS代理: {proxy_base[:30]}...")
                
                # 先访问代理服务本身（HTTP）
                if proxy_base.startswith("https://"):
                    # 尝试使用HTTP版本
                    http_proxy = proxy_base.replace("https://", "http://")
                    resp = self.session.get(http_proxy, timeout=3)
                    if resp.status_code == 200:
                        print(f"    ✅ 代理服务可用")
                
                # 现在尝试获取目标数据
                resp = self.session.get(full_url, timeout=8)
                if resp.status_code == 200:
                    print(f"    ✅ 成功获取数据")
                    return resp.text
                
            except Exception as e:
                print(f"    ❌ 失败: {type(e).__name__}")
                continue
        
        return None
    
    def fetch_via_jsonp(self, target_url):
        """使用JSONP方式获取数据"""
        # 某些API支持JSONP回调
        jsonp_urls = [
            f"{target_url}&callback=parsePrice",
            f"{target_url}?callback=quote",
        ]
        
        for url in jsonp_urls:
            try:
                resp = self.session.get(url, timeout=5)
                if resp.status_code == 200 and "quote" in resp.text.lower():
                    # 提取JSONP中的数据
                    match = re.search(r'\((\{.*?\})\)', resp.text)
                    if match:
                        data = json.loads(match.group(1))
                        return data
            except Exception as e:
                continue
        
        return None
    
    def fetch_from_financial_data_api(self):
        """从金融数据API获取黄金价格"""
        print("\n[1] 尝试金融数据API...")
        
        # 尝试多个金融API
        api_endpoints = [
            {
                "name": "Alpha Vantage (免注册)",
                "url": "https://www.alphavantage.co/query?function=GLOBAL_QUOTE&symbol=GOLD&apikey=demo",
                "parser": "alphavantage"
            },
            {
                "name": "CurrencyLayer (汇率API)",
                "url": "https://api.currencylayer.com/live?access_key=demo&currencies=XAU",
                "parser": "currencylayer"
            },
            {
                "name": "ExchangeRate-API",
                "url": "https://api.exchangerate-api.com/v4/latest/USD",
                "parser": "exchangerate"
            },
        ]
        
        for api in api_endpoints:
            print(f"  尝试: {api['name']}")
            
            try:
                # 尝试CORS代理
                data = self.fetch_via_cors_proxy(api['url'])
                
                if data:
                    price = self._parse_api_response(data, api['parser'])
                    if price:
                        return price, api['name'], 0.90
            except Exception as e:
                print(f"    ❌ {e}")
                continue
        
        return None, None, 0
    
    def _parse_api_response(self, data, parser_type):
        """解析API响应"""
        try:
            if isinstance(data, str):
                data = json.loads(data)
            
            if parser_type == "alphavantage":
                if "Global Quote" in data:
                    return float(data["Global Quote"]["05. price"])
            
            elif parser_type == "currencylayer":
                if "quotes" in data:
                    for quote in data["quotes"]:
                        if quote.get("code") == "USDXAU":
                            # XAU/USD汇率
                            rate = quote.get("rate", 0)
                            if rate > 0:
                                return 1 / rate if rate < 1 else rate
            
            elif parser_type == "exchangerate":
                rates = data.get("rates", {})
                if "XAU" in rates:
                    xau_rate = rates["XAU"]
                    # XAU是USD的汇率，1 XAU = 黄金价格
                    return 1 / xau_rate if xau_rate < 1 else xau_rate
        
        except Exception as e:
            print(f"    解析失败: {e}")
        
        return None
    
    def fetch_from_http_websites(self):
        """从HTTP网站抓取黄金价格"""
        print("\n[2] 尝试HTTP网站抓取...")
        
        http_sites = [
            {
                "name": "Investing.com (HTTP)",
                "url": "http://www.investing.com/commodities/gold",
            },
            {
                "name": "GoldPrice.org (HTTP)",
                "url": "http://goldprice.org/",
            },
            {
                "name": "Monex (HTTP)",
                "url": "http://www.monex.com/",
            },
        ]
        
        for site in http_sites:
            print(f"  尝试: {site['name']}")
            
            try:
                resp = self.session.get(site['url'], timeout=8, allow_redirects=True)
                
                if resp.status_code == 200:
                    print(f"    ✅ 成功访问")
                    
                    # 尝试多种价格模式
                    patterns = [
                        r'gold["\s:]+["\s]*\$\s*(\d{4}\.\d{2})',
                        r'price["\s:]+["\s]*\$\s*(\d{4}\.\d{2})',
                        r'last["\s:]+\s*(\d{4}\.\d{2})',
                        r'(\d{4}\.\d{2})\s*USD',
                        r'\$?(\d{4}\.\d{2})',
                    ]
                    
                    html = resp.text
                    
                    for pattern in patterns:
                        matches = re.findall(pattern, html, re.IGNORECASE)
                        
                        for match in matches[:5]:
                            try:
                                price = float(match.replace('$', '').replace(',', '').strip())
                                
                                if 2200 <= price <= 2800:
                                    print(f"    ✅ 找到价格: ${price:.2f}")
                                    return price, site['name'], 0.80
                            except:
                                continue
                
                elif resp.status_code == 403:
                    print(f"    ⚠️ 访问被拒绝 (403)")
                elif resp.status_code == 301 or resp.status_code == 302:
                    print(f"    ⚠️ 重定向 (30x)")
            
            except Exception as e:
                print(f"    ❌ {type(e).__name__}: {e}")
        
        return None, None, 0
    
    def fetch_from_websocket(self):
        """尝试WebSocket连接获取实时价格"""
        print("\n[3] 尝试WebSocket连接...")
        
        try:
            import websocket
            
            # 一些公开的WebSocket数据源
            ws_urls = [
                "wss://stream.binance.com:9443/ws/xauusdt@ticker",  # Binance XAU/USDT
            ]
            
            for ws_url in ws_urls:
                print(f"  尝试: {ws_url}")
                
                try:
                    # 设置较短的连接超时
                    ws = websocket.create_connection(
                        ws_url,
                        timeout=5,
                        sslopt={"cert_reqs": ssl.CERT_NONE}
                    )
                    
                    # 等待一条消息
                    message = ws.recv()
                    
                    if message:
                        data = json.loads(message)
                        # 解析价格
                        if "c" in data:  # current price
                            price = float(data["c"])
                            if price > 100:  # XAU/USDT价格范围
                                print(f"    ✅ 成功获取价格: ${price:.2f}")
                                ws.close()
                                return price, "Binance WebSocket", 0.95
                    
                    ws.close()
                
                except ImportError:
                    print(f"    ❌ 未安装websocket-client库")
                    break
                except Exception as e:
                    print(f"    ❌ {type(e).__name__}: {e}")
                    continue
        
        except Exception as e:
            print(f"    WebSocket不可用: {e}")
        
        return None, None, 0
    
    def fetch_all_methods(self):
        """尝试所有方法获取价格"""
        print("=" * 80)
        print("XAUUSD 价格获取 - 全自动模式")
        print("=" * 80)
        
        # 方法1: 金融API
        price, source, confidence = self.fetch_from_financial_data_api()
        if price:
            return price, source, confidence
        
        # 方法2: HTTP网站抓取
        price, source, confidence = self.fetch_from_http_websites()
        if price:
            return price, source, confidence
        
        # 方法3: WebSocket
        price, source, confidence = self.fetch_from_websocket()
        if price:
            return price, source, confidence
        
        # 所有方法都失败
        print("\n❌ 所有自动获取方法都失败")
        print("   建议方案:")
        print("   1. 安装websocket-client库: pip install websocket-client")
        print("   2. 配置HTTP代理")
        print("   3. 使用Exness平台的API（如果有）")
        
        return None, "all_failed", 0

def test_all_methods():
    """测试所有获取方法"""
    fetcher = HTTPSWorkaroundFetcher()
    
    price, source, confidence = fetcher.fetch_all_methods()
    
    print("\n" + "=" * 80)
    print("结果汇总")
    print("=" * 80)
    
    if price:
        print(f"\n✅ 成功获取XAUUSD价格")
        print(f"   价格: ${price:.2f}")
        print(f"   数据源: {source}")
        print(f"   置信度: {confidence:.0%}")
    else:
        print(f"\n❌ 未能自动获取价格")
        print(f"   需要配置其他数据源或使用手动输入")

if __name__ == "__main__":
    test_all_methods()