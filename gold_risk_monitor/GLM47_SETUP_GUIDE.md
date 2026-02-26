# GLM-4.7 API配置完整指南

## 🚀 获取GLM-4.7 API密钥

### 方法1: 通过智谱AI官网获取

1. **访问智谱AI官网**
   - 网址: https://open.bigmodel.cn/
   - 注册账号并登录

2. **创建API密钥**
   - 进入"API管理"页面
   - 点击"创建API Key"
   - 复制生成的密钥（格式类似: `sk-xxxxx`）

3. **查看文档**
   - 参考: https://open.bigmodel.cn/dev/api#glm-4

### 方法2: 通过阿里云DashScope获取

1. **访问阿里云DashScope**
   - 网址: https://dashscope.aliyun.com/
   - 开通DashScope服务

2. **获取API-KEY**
   - 进入"API-KEY管理"
   - 创建新的API-KEY
   - 格式类似: `sk-xxxxx`

## 🔧 配置GLM-4.7密钥

### 方式1: 环境变量（推荐）
```bash
export GLM47_API_KEY=your_api_key_here

# 永久设置（添加到 ~/.bashrc）
echo 'export GLM47_API_KEY=your_api_key_here' >> ~/.bashrc
source ~/.bashrc
```

### 方式2: 配置文件
```bash
# 编辑配置文件
cd gold_risk_monitor
nano glm47_config.py

# 修改API_KEY
API_KEY = "your_api_key_here"
```

### 方式3: 临时设置（测试用）
```bash
# 在启动服务前设置
GLM47_API_KEY=your_api_key_here python3 glm47_service.py
```

## ✅ 验证配置

```bash
# 1. 检查环境变量
echo $GLM47_API_KEY

# 2. 测试系统
python3 glm47_demo.py

# 3. 查看服务状态
curl http://localhost:8000/health | jq

# 应该显示 "glm47_enabled": true
```

## 🎯 使用GLM-4.7 API的优势

### 相比降级模式:

| 功能 | 降级模式 | GLM-4.7模式 |
|------|----------|------------|
| 舆情深度理解 | 简单关键词 | 上下文语义理解 |
| 隐含风险识别 | ❌ | ✅ |
| 市场背景融合 | ❌ | ✅ |
| 准确率 | ~60% | 预期85%+ |
| 分析质量 | 基础 | 专业级 |

## 🔍 GLM-4.7 API调用示例

### Python代码:
```python
from glm47_sentiment import GLM47SentimentAnalyzer

# 使用API密钥初始化
analyzer = GLM47SentimentAnalyzer("sk-your-api-key")

# 深度分析新闻
news = [
    {"title": "中东局势恶化", "content": "..."}
]

result = analyzer.analyze_market_news(news, {
    "current_price": 2350,
    "trend": "neutral"
})

print(result)
```

### API响应示例:
```json
{
  "overall_sentiment": -0.85,
  "risk_level": "high",
  "key_events": ["地缘政治危机"],
  "impact_assessment": "详细的风险分析...",
  "price_direction_prediction": "down",
  "expected_volatility_2h": "120"
}
```

## ⚠️ 注意事项

1. **API限流**: GLM-4.7有调用频率限制，注意控制请求量
2. **费用**: 根据调用次数计费，建议设置监控
3. **网络延迟**: API调用需要3-5秒，合理安排监控频率
4. **密钥安全**: 不要将API密钥提交到代码仓库

## 📞 故障排查

### 问题: "GLM-4.7 API未配置"
**解决**: 检查环境变量 $GLM47_API_KEY 是否设置

### 问题: "API调用失败"
**解决**:
1. 验证API密钥格式
2. 检查网络连接
3. 确认API额度是否充足
4. 查看服务日志: `tail -f glm47_service.log`

### 问题: "分析响应时间过长"
**解决**:
1. 检查网络延迟
2. 考虑使用 glm-4-flash 模型（更快）
3. 优化监控间隔时间

## 🎓 最佳实践

1. **先测试再生产**: 用降级模式测试完整流程
2. **监控API调用**: 记录调用次数和成本
3. **设置备用方案**: 当API失败时自动降级
4. **定期更新**: 关注GLM-4.7的模型更新

---

**获取帮助**: 如有问题，请查看智谱AI官方文档或联系技术支持。