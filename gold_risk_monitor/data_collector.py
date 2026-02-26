"""
数据采集模块 - 增强版
"""
import requests
from bs4 import BeautifulSoup
import json
import time
from datetime import datetime, timedelta
import logging

class DataCollector:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        self.logger = logging.getLogger(__name__)
    
    def get_market_data(self):
        """获取黄金市场数据 - 模拟数据（实际需要Exness API）"""
        # 模拟当前金价和波动
        return {
            'symbol': 'XAUUSD',
            'price': 2025.50,
            'timestamp': datetime.now().isoformat(),
            'daily_range': 15.2  # 当日波动范围
        }
    
    def get_jin10_news(self):
        """从金十数据抓取实时新闻"""
        try:
            url = "https://www.jin10.com"
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            news_items = []
            
            # 查找新闻条目（根据实际HTML结构调整）
            # 这里使用通用的新闻选择器
            news_containers = soup.find_all(['div', 'article'], class_=lambda x: x and ('news' in x.lower() or 'flash' in x.lower()))
            
            for container in news_containers[:10]:  # 只取最新的10条
                title_elem = container.find(['h1', 'h2', 'h3', 'span', 'div'], 
                                          class_=lambda x: x and ('title' in x.lower() or 'headline' in x.lower()))
                content_elem = container.find(['p', 'div'], 
                                            class_=lambda x: x and ('content' in x.lower() or 'text' in x.lower()))
                
                if title_elem:
                    title = title_elem.get_text().strip()
                    content = content_elem.get_text().strip() if content_elem else title
                    news_items.append({
                        'title': title,
                        'content': content,
                        'timestamp': datetime.now().isoformat(),
                        'source': 'jin10'
                    })
            
            # 如果没有找到具体元素，返回模拟数据用于测试
            if not news_items:
                news_items = self._get_test_news_data()
            
            return news_items
            
        except Exception as e:
            self.logger.error(f"Failed to get Jin10 news: {e}")
            return self._get_test_news_data()
    
    def _get_test_news_data(self):
        """返回测试新闻数据"""
        return [
            {
                'title': '美联储主席暗示可能推迟降息',
                'content': '美联储主席在最新讲话中表示，由于通胀数据仍然高于预期，可能需要推迟降息计划。这可能导致美元走强，黄金承压。',
                'timestamp': datetime.now().isoformat(),
                'source': 'test'
            },
            {
                'title': '中东地缘政治紧张局势升级',
                'content': '中东地区紧张局势进一步升级，多国呼吁外交解决。避险情绪上升，黄金作为传统避险资产受到关注。',
                'timestamp': datetime.now().isoformat(),
                'source': 'test'
            }
        ]
    
    def get_economic_calendar(self):
        """获取重要经济事件"""
        # 返回今日重要经济事件
        today = datetime.now().date()
        events = []
        
        # 模拟重要事件
        important_events = [
            {'name': '美国CPI数据', 'impact': 'high', 'time': f"{today}T13:30:00"},
            {'name': '美联储官员讲话', 'impact': 'medium', 'time': f"{today}T18:00:00"}
        ]
        
        # 检查是否有今天的重要事件
        for event in important_events:
            event_date = datetime.fromisoformat(event['time']).date()
            if event_date == today:
                events.append(event)
        
        return events