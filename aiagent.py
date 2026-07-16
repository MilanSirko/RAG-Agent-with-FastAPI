import os
import time
import yaml
import rag
from dotenv import load_dotenv
from openai import AsyncOpenAI
from contextlib import AsyncExitStack
from agents import Agent, Runner, function_tool, ModelSettings, set_default_openai_api, set_default_openai_client, set_tracing_disabled

load_dotenv()
set_tracing_disabled(True)
set_default_openai_api('chat_completions')
set_default_openai_client(AsyncOpenAI(base_url=os.getenv('OPENAI_BASE_URL'), api_key=os.getenv('OPENAI_API_KEY')))

with open('config.yaml', encoding='UTF-8') as f:
    cng=yaml.safe_load(f)

@function_tool
async def ragtool(query: str):
    if rag.vectostore is None:
        return 'No document loaded yet'
    retriever=rag.vectostore.as_retriever(search_kwargs={'k': 4})
    chunks=retriever.invoke(query)
    return "\n\n".join(c.page_content for c in chunks)

agents={}
stack= AsyncExitStack()
async def startup():
    agents['ragagent']=Agent(name='RAG agent', model=cng['model'], instructions=cng['promt'],
    tools=[ragtool], model_settings=ModelSettings(max_tokens=2000, temperature=0.1, tool_choice='required'))

async def shutdown():
    await stack.aclose()

async def call(user: str):
    start=time.perf_counter()
    aiagent=await Runner.run(agents['ragagent'], user, max_turns=5)
    usage=aiagent.context_wrapper.usage
    fulltime=time.perf_counter()-start

    response={'output': aiagent.final_output,
              'tokens': usage.total_tokens,
              'time': round(fulltime, 2)}
    return response
    

