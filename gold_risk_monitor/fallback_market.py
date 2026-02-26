"""
备用行情数据模块 - 无需API密钥
"""
import requests
import json
from datetime import datetime

class FallbackMarketData:
    def __init__(self):
        self.alpha_vantage_demo_key = "demo"  # 免费演示密钥
    
    def get_gold_price(self):
        """获取黄金价格（使用Alpha Vantage免费API）"""
        try:
            url = f"https://www.alphavantage.co/query?function=GOLD&apikey={self.alpha_vantage_demo_key}"
            response = requests.get(url, timeout=10)
            data = response.json()
            
            # 解析黄金价格数据
            if "Realtime Gold Price" in data:
                price = float(data["Realtime Gold Price"]["USD"])
                return {
                    "symbol": "XAU/USD",
                    "price": price,
                    "timestamp": datetime.now().isoformat(),
                    "source": "Alpha Vantage (demo)"
                }
            else:
                # 备用：返回模拟数据
                return self._get_mock_gold_data()
                
        except Exception as e:
            print(f"获取黄金价格失败: {e}")
            return self._get_mock_gold_data()
    
    def _get_mock_gold_data(self):
        """返回模拟的黄金价格数据"""
        import random
        base_price = 2350.0  # 当前黄金价格基准
        fluctuation = random.uniform(-50, 50)
        return {
            "symbol": "XAU/USD",
            "price": base_price + fluctuation,
            "timestamp": datetime.now().isoformat(),
            "source": "Mock Data (fallback)"
        }
    
    def get_historical_volatility(self, days=30):
        """获取历史波动率（模拟数据）"""
        # 模拟历史波动数据
        volatility_data = []
        for i in range(days):
            volatility_data.append({
                "date": datetime.now().strftime(f"%Y-%m-%d"),
                "high": 2400 + i,
                "low": 2300 - i,
                "close": 2350
            })
        return volatility_data