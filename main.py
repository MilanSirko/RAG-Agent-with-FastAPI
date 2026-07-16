from rag import loadfile
from aiagent import call, startup
import asyncio

async def main():
    await startup()
    while True:
        user=input('You:')
        if user.strip() == '/load':
            try:
                filetpath=input('Filepath:').strip().strip('"')
                chunk_count=loadfile(filetpath)
                print(f'Done file is updated: chunks: {chunk_count}')
            except Exception as e:
                print(f'Error: {e}')
            continue
        result=await call(user)
        print(result['output'])

asyncio.run(main())

            

