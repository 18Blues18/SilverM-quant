from agent_integration.api.analyzer import analyze_stock
from agent_integration.llm_adapters.factory import create_llm_by_provider

# 分析单只股票
result = analyze_stock(
    symbol='603916'
)
print(result)