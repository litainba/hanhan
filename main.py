import asyncio
from agents.agent import Agent

async def multi_agent_pipeline(user_request):
    collector = Agent("Collector", "收集信息，整理成结构化数据")
    analyst = Agent("Analyst", "分析信息，提出建议和决策方案")
    executor = Agent("Executor", "执行具体操作或输出最终结果")
    
    collected_data = await collector.respond(user_request)
    print(f"\n=== Collector 收集数据 ===\n{collected_data}\n")
    
    analysis = await analyst.respond(collected_data)
    print(f"\n=== Analyst 分析结果 ===\n{analysis}\n")
    
    execution = await executor.respond(analysis)
    print(f"\n=== Executor 执行结果 ===\n{execution}\n")
    
    return execution

if __name__ == "__main__":
    user_input = input("请输入任务描述：")
    asyncio.run(multi_agent_pipeline(user_input))