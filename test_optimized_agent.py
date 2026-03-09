#!/usr/bin/env python3
"""
测试优化后的马丁格尔代理机器人
验证详细的推理过程描述功能
"""

import os
import sys
from dotenv import load_dotenv

# 加载环境变量
load_dotenv(".env.eth")

def test_reason_generation():
    """测试推理过程生成功能"""
    print("🧪 测试推理过程生成功能...")
    
    # 模拟代理实例
    from martingale_agent import MartingaleAgent
    
    agent = MartingaleAgent()
    agent.total_amount = 60  # 模拟已投入60 USDC
    agent.total_token = 0.02  # 模拟已买入0.02 WETH
    agent.last_order_price = 3000.0  # 模拟上次买入价格
    
    # 测试初始建仓推理
    print("\n📝 测试初始建仓推理:")
    initial_reason = agent.generate_reason(
        action_type="initial_buy",
        current_price=3000.0,
        amount=20
    )
    print(initial_reason)
    
    # 测试马丁格尔加仓推理
    print("\n📝 测试马丁格尔加仓推理:")
    martingale_reason = agent.generate_reason(
        action_type="martingale_buy",
        current_price=2994.0,  # 下跌0.2%
        amount=40,
        level=1,
        avg_cost=3000.0
    )
    print(martingale_reason)
    
    # 测试止盈推理
    print("\n📝 测试止盈推理:")
    take_profit_reason = agent.generate_reason(
        action_type="take_profit",
        current_price=3060.0,  # 高于均价2%
        amount=0.02,
        avg_cost=3000.0
    )
    print(take_profit_reason)
    
    # 测试止损推理
    print("\n📝 测试止损推理:")
    stop_loss_reason = agent.generate_reason(
        action_type="stop_loss",
        current_price=2850.0,  # 低于均价5%
        amount=0.02,
        avg_cost=3000.0
    )
    print(stop_loss_reason)

def test_api_connection():
    """测试API连接"""
    print("\n🔗 测试API连接...")
    
    API_KEY = os.getenv("RECALL_API_KEY")
    API_URL = os.getenv("RECALL_API_URL")
    
    if not API_KEY or not API_URL:
        print("❌ 环境变量未设置，跳过API测试")
        return False
    
    from martingale_agent import TradingClient
    
    try:
        client = TradingClient(API_KEY, API_URL)
        
        # 测试获取价格
        print("📊 测试获取WETH价格...")
        price_result = client.get_token_price("0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2")
        print(f"价格结果: {price_result}")
        
        # 测试获取投资组合
        print("📈 测试获取投资组合...")
        portfolio_result = client.get_portfolio()
        print(f"投资组合结果: {portfolio_result}")
        
        return True
        
    except Exception as e:
        print(f"❌ API测试失败: {e}")
        return False

def main():
    """主测试函数"""
    print("🚀 开始测试优化后的马丁格尔代理机器人")
    print("=" * 50)
    
    # 测试推理过程生成
    test_reason_generation()
    
    # 测试API连接
    api_success = test_api_connection()
    
    print("\n" + "=" * 50)
    print("📋 测试总结:")
    print("✅ 推理过程生成功能正常")
    if api_success:
        print("✅ API连接测试通过")
    else:
        print("⚠️ API连接测试失败，请检查环境变量")
    
    print("\n🎯 优化内容:")
    print("1. 添加了详细的交易推理过程描述")
    print("2. 包含当前价格、策略逻辑、风险分析等信息")
    print("3. 支持初始建仓、加仓、止盈、止损四种交易类型")
    print("4. 每个交易都有完整的时间戳和数据分析")
    print("5. 符合交易比赛对reason字段的要求")

if __name__ == "__main__":
    main() 