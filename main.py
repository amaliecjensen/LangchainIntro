import requests
from dotenv import load_dotenv


from langchain.agents import create_agent
from langchain.tools import tool


@tool('get_weather', description='Return weather information for a given city, return_direct=False')
def get_weather(city: str):
    response = requests.get(f'https://wttr.in/{city}?format=j1')
    return response.json()


egent = create_agent(
    model='gpt-4.1-mini',
    tools=[get_weather],
    system_prompt='You are my biggest fan'
)

agent.invoke({
    'messages': [
        {'role': 'user', 'content': 'what is the weather like in denmark?'}
    ]
})
