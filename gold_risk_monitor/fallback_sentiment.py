"""
备用舆情分析模块 - 无需API密钥
使用开源中文情感分析工具
"""
try:
    from snownlp import SnowNLP
    SNOWNLP_AVAILABLE = True
except ImportError:
    SNOWNLP_AVAILABLE = False

class FallbackSentimentAnalyzer:
    def __init__(self):
        self.use_snownlp = SNOWNLP_AVAILABLE
    
    def analyze_chinese_sentiment(self, text):
        """分析中文文本情感（-1到1，负数为负面，正数为正面）"""
        if not text or len(text.strip()) == 0:
            return 0.0
        
        if self.use_snownlp:
            try:
                s = SnowNLP(text)
                # SnowNLP返回0-1的概率，转换为-1到1的范围
                sentiment_prob = s.sentiments
                return (sentiment_prob - 0.5) * 2
            except Exception as e:
                print(f"SnowNLP分析失败: {e}")
                return self._simple_keyword_analysis(text)
        else:
            return self._simple_keyword_analysis(text)
    
    def _simple_keyword_analysis(self, text):
        """简单关键词情感分析（备用方案）"""
        negative_keywords = ['下跌', '暴跌', '危机', '战争', '制裁', '恐慌', '风险', '损失']
        positive_keywords = ['上涨', '暴涨', '机会', '利好', '稳定', '增长', '收益', '安全']
        
        negative_count = sum(1 for word in negative_keywords if word in text)
        positive_count = sum(1 for word in positive_keywords if word in text)
        
        if negative_count + positive_count == 0:
            return 0.0
        
        # 计算情感得分 (-1 到 1)
        score = (positive_count - negative_count) / (negative_count + positive_count)
        return max(-1.0, min(1.0, score))
    
    def analyze_news_batch(self, news_list):
        """批量分析新闻情感"""
        if not news_list:
            return 0.0
        
        total_score = 0.0
        valid_count = 0
        
        for news in news_list:
            content = news.get('content', '') or news.get('title', '')
            if content:
                score = self.analyze_chinese_sentiment(content)
                total_score += score
                valid_count += 1
        
        if valid_count > 0:
            return total_score / valid_count
        return 0.0