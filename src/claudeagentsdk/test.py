import anyio
from claude_agent_sdk import query
from dotenv import load_dotenv

load_dotenv()

async def _run():
    async for message in query(prompt="What is 2+2?"):
        print(message)

def main() -> None:
    anyio.run(_run)