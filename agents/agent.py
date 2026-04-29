import openai
from config import OPENAI_API_KEY, MODEL, TEMPERATURE
import asyncio

openai.api_key = OPENAI_API_KEY

class Agent:
    def __init__(self, name, role_description):
        self.name = name
        self.role_description = role_description
    
    async def respond(self, message):
        prompt = f"你是 {self.name}，角色：{self.role_description}。\n用户输入: {message}\n请给出专业回答:"
        response = await asyncio.to_thread(lambda: openai.ChatCompletion.create(
            model=MODEL,
            messages=[{"role": "user", "content": prompt}],
            temperature=TEMPERATURE
        ))
        return response.choices[0].message.content.strip()