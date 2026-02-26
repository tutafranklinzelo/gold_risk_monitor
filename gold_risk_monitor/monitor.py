"""
自动化监控脚本 - 每5分钟检查一次风险
"""
import time
import requests
import logging
from datetime import datetime

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/risk_monitor.log'),
        logging.StreamHandler()
    ]
)

def check_gold_risk():
    """检查黄金风险并发送通知"""
    try:
        response = requests.post("http://localhost:8000/analyze_risk", timeout=10)
        result = response.json()
        
        risk_score = result.get('risk_score', 0)
        stop_trading = result.get('stop_trading', False)
        
        if stop_trading:
            message = f"🚨 高风险警报! 风险评分: {risk_score:.2f} - 建议停止新交易"
            logging.warning(message)
            # 这里可以集成邮件/短信通知
        else:
            message = f"✅ 风险正常 - 评分: {risk_score:.2f}"
            logging.info(message)
            
    except Exception as e:
        logging.error(f"风险检查失败: {e}")

def main():
    """主监控循环"""
    logging.info("黄金风险监控启动...")
    
    while True:
        try:
            check_gold_risk()
            # 每5分钟检查一次
            time.sleep(300)
        except KeyboardInterrupt:
            logging.info("监控已停止")
            break
        except Exception as e:
            logging.error(f"监控循环错误: {e}")
            time.sleep(60)  # 出错后等待1分钟重试

if __name__ == "__main__":
    main()