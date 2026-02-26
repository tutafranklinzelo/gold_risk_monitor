#!/usr/bin/env python3
"""
Exness API 自动价格更新器
自动从Exness获取实时价格并更新到本地监控系统
"""
import requests
import json
import time
import sys
from datetime import datetime

class ExnessAutoUpdater:
    """Exness API自动更新器"""
    
    def __init__(self, api_key=None, update_interval=60):
        """
        初始化
        
        Args:
            api_key: Exness API密钥（可选，如果没有可以使用手动输入）
            update_interval: 更新间隔（秒），默认60秒
        """
        self.api_key = api_key
        self.update_interval = update_interval
        self.monitor_url = "http://localhost:8000"
        
        # 如果有API密钥，初始化客户端
        if self.api_key:
            self.exness_client = ExnessAPIClient(api_key)
        else:
            self.exness_client = None
        
        self.running = False
    
    def start(self):
        """启动自动更新"""
        self.running = True
        print(f"\n{'='*60}")
        print("🚀 Exness 自动价格更新器")
        print(f"{'='*60}")
        print(f"⏰ 更新间隔: {self.update_interval}秒")
        print(f"📡 监控地址: {self.monitor_url}")
        
        if self.exness_client:
            print(f"🔑 API模式: 使用Exness API")
        else:
            print(f"📝 手动模式: 需要手动输入价格")
        
        print(f"{'='*60}\n")
        
        try:
            self._update_loop()
        except KeyboardInterrupt:
            print(f"\n\n⏹️  停止自动更新")
            self.running = False
    
    def _update_loop(self):
        """更新循环"""
        while self.running:
            try:
                if self.exness_client:
                    # 使用API获取价格
                    price_data = self.exness_client.get_xauusd_price()
                    
                    if price_data:
                        success = self._update_monitor(price_data)
                        
                        if success:
                            print(f"[{datetime.now().strftime('%H:%M:%S')}] "
                                  f"✅ 价格已更新: ${price_data['price']:.2f} "
                                  f"(Bid: ${price_data['bid']:.2f}, Ask: ${price_data['ask']:.2f}, "
                                  f"Spread: ${price_data['spread']:.2f})")
                        else:
                            print(f"[{datetime.now().strftime('%H:%M:%S')}] "
                                  f"⚠️ 获取到价格但更新监控失败")
                    else:
                        print(f"[{datetime.now().strftime('%H:%M:%S')}] "
                              f"❌ 从Exness API获取价格失败")
                
                else:
                    # 手动模式
                    print(f"\n[{datetime.now().strftime('%H:%M:%S')}] "
                          f"请输入Exness平台上的XAUUSD价格")
                    print("格式: bid_price,ask_price (例如: 5183.50,5185.50)")
                    
                    try:
                        user_input = input("请输入: ").strip()
                        bid, ask = map(float, user_input.split(','))
                        
                        price_data = {
                            "bid": bid,
                            "ask": ask,
                            "price": (bid + ask) / 2,
                            "spread": ask - bid
                        }
                        
                        success = self._update_monitor(price_data)
                        
                        if success:
                            print(f"✅ 价格已更新: ${price_data['price']:.2f}")
                        else:
                            print(f"❌ 更新失败")
                    
                    except (ValueError, KeyboardInterrupt):
                        print(f"❌ 输入格式错误，请重新输入")
                        continue
                
                time.sleep(self.update_interval)
            
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"❌ 错误: {e}")
                time.sleep(self.update_interval)
    
    def _update_monitor(self, price_data):
        """更新本地监控系统"""
        try:
            url = f"{self.monitor_url}/set-exness"
            data = {
                "bid": price_data['bid'],
                "ask": price_data['ask']
            }
            
            resp = requests.post(url, json=data, timeout=5)
            
            if resp.status_code == 200:
                result = resp.json()
                return result.get('success', False)
        
        except Exception as e:
            print(f"更新监控失败: {e}")
        
        return False


class ExnessAPIClient:
    """Exness API客户端"""
    
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://www.exness.com/api/v1"
        
        self.session = requests.Session()
        self.session.headers.update({
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        })
        self.session.verify = False  # 禁用SSL验证
    
    def get_xauusd_price(self):
        """获取XAUUSD实时价格"""
        try:
            # 尝试多个端点
            endpoints = [
                f"{self.base_url}/rates/XAUUSD",
                f"{self.base_url}/rates",
            ]
            
            for endpoint in endpoints:
                try:
                    resp = self.session.get(endpoint, timeout=10)
                    
                    if resp.status_code == 200:
                        data = resp.json()
                        
                        # 尝试不同的响应格式
                        if 'rates' in data and 'XAUUSD' in data['rates']:
                            rates = data['rates']['XAUUSD']
                            bid = float(rates.get('bid', 0))
                            ask = float(rates.get('ask', 0))
                            
                            if bid > 0 and ask > 0:
                                return {
                                    "price": (bid + ask) / 2,
                                    "bid": bid,
                                    "ask": ask,
                                    "spread": ask - bid,
                                    "timestamp": datetime.now().isoformat()
                                }
                        
                        elif isinstance(data, list):
                            for item in data:
                                if isinstance(item, dict) and item.get('symbol') == 'XAUUSD':
                                    bid = float(item.get('bid', 0))
                                    ask = float(item.get('ask', 0))
                                    
                                    if bid > 0 and ask > 0:
                                        return {
                                            "price": (bid + ask) / 2,
                                            "bid": bid,
                                            "ask": ask,
                                            "spread": ask - bid,
                                            "timestamp": datetime.now().isoformat()
                                        }
                
                except Exception as e:
                    continue
        
        except Exception as e:
            print(f"Exness API错误: {e}")
        
        return None


def main():
    """主函数"""
    import argparse
    
    parser = argparse.ArgumentParser(
        description='Exness 自动价格更新器',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用示例:
  
  # 使用Exness API（需要API密钥）
  python3 exness_auto_updater.py --api-key YOUR_API_KEY --interval 60
  
  # 手动输入模式（不需要API密钥）
  python3 exness_auto_updater.py --manual
  
  # 指定更新间隔（默认60秒）
  python3 exness_auto_updater.py --api-key YOUR_API_KEY --interval 30
        """
    )
    
    parser.add_argument(
        '--api-key',
        help='Exness API密钥'
    )
    
    parser.add_argument(
        '--manual',
        action='store_true',
        help='手动输入模式（不需要API密钥）'
    )
    
    parser.add_argument(
        '--interval',
        type=int,
        default=60,
        help='更新间隔（秒），默认60秒'
    )
    
    parser.add_argument(
        '--monitor-url',
        default='http://localhost:8000',
        help='本地监控系统地址'
    )
    
    args = parser.parse_args()
    
    # 验证参数
    if args.manual and args.api_key:
        print("⚠️ 警告: 同时指定了--manual和--api-key，将使用API模式")
    
    # 创建更新器
    updater = ExnessAutoUpdater(
        api_key=args.api_key if not args.manual else None,
        update_interval=args.interval
    )
    
    if args.monitor_url:
        updater.monitor_url = args.monitor_url
    
    # 启动
    updater.start()


if __name__ == "__main__":
    main()