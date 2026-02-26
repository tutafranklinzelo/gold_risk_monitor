#!/bin/bash

echo "🧪 黄金风险监控系统API测试"
echo "================================"

# 测试健康检查
echo "1. 健康检查..."
curl -s http://localhost:8000/health | jq .

echo ""
echo "2. 风险分析测试..."
curl -s -X POST http://localhost:8000/analyze_risk | jq .

echo ""
echo "3. 连续监控测试（每30秒一次）..."
for i in {1..3}; do
    echo "   第 $i 次分析..."
    curl -s -X POST http://localhost:8000/analyze_risk | jq .
    sleep 30
done

echo "✅ 测试完成！"