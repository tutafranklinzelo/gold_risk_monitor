"""
测试数据模块 - 用于演示和验证系统功能
"""
import json
from datetime import datetime, timedelta

# 模拟金十数据新闻
TEST_NEWS_DATA = [
    {
        'title': '突发：中东地缘政治紧张局势升级',
        'content': '以色列与伊朗紧张关系急剧恶化，市场避险情绪飙升，黄金价格可能大幅波动。',
        'timestamp': datetime.now().isoformat(),
        'source': 'jin10'
    },
    {
        'title': '美国CPI数据超预期，通胀压力加大',
        'content': '美国1月CPI同比上涨7.5%，远超预期的7.3%，美联储加息预期升温，金融市场波动加剧。',
        'timestamp': (datetime.now() - timedelta(minutes=30)).isoformat(),
        'source': 'jin10'
    },
    {
        'title': '俄乌冲突新进展，欧洲能源危机加剧',
        'content': '俄罗斯宣布对欧洲天然气供应进一步限制，全球避险资产需求激增。',
        'timestamp': (datetime.now() - timedelta(hours=2)).isoformat(),
        'source': 'jin10'
    }
]

# 模拟经济日历事件
TEST_ECONOMIC_EVENTS = [
    {
        'name': 'CPI',
        'impact': 'high',
        'actual': '7.5%',
        'forecast': '7.3%',
        'previous': '7.0%',
        'timestamp': datetime.now().isoformat()
    },
    {
        'name': 'FOMC Meeting',
        'impact': 'high',
        'actual': 'Rate Hike 50bps',
        'forecast': 'Rate Hike 25bps',
        'previous': 'Rate Hike 25bps',
        'timestamp': (datetime.now() - timedelta(days=1)).isoformat()
    }
]

# 模拟市场数据
TEST_MARKET_DATA = {
    'symbol': 'XAUUSD',
    'price': 1950.50,
    'volume': 15000,
    'timestamp': datetime.now().isoformat(),
    'volatility_24h': 85.20  # 24小时波动幅度
}

def get_test_news():
    """获取测试新闻数据"""
    return TEST_NEWS_DATA

def get_test_economic_events():
    """获取测试经济事件"""
    return TEST_ECONOMIC_EVENTS

def get_test_market_data():
    """获取测试市场数据"""
    return TEST_MARKET_DATA

if __name__ == "__main__":
    print("测试数据加载成功！")
    print(f"新闻条数: {len(TEST_NEWS_DATA)}")
    print(f"经济事件: {len(TEST_ECONOMIC_EVENTS)}")
    print(f"当前金价: ${TEST_MARKET_DATA['price']}")