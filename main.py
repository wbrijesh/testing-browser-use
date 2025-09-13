from browser_use import Agent
from browser_use.browser import BrowserSession
from dotenv import load_dotenv
import asyncio
import argparse

load_dotenv()

def parse_args():
    parser = argparse.ArgumentParser(description='Browser Use Agent CLI')
    parser.add_argument('--cdp-url', help='CDP URL for the remote browser')
    parser.add_argument('--task', help='Task for the agent to perform')
    return parser.parse_args()

def get_user_input(args):
    if not args.cdp_url:
        args.cdp_url = input("Enter CDP URL: ").strip()
    if not args.task:
        args.task = input("Enter task: ").strip()
    return args

async def main():
    args = parse_args()
    args = get_user_input(args)

    # Connect to remote browser using BrowserSession
    browser_session = BrowserSession(cdp_url=args.cdp_url)
    await browser_session.start()

    # Initialize Browser Use agent
    from browser_use.llm import ChatGoogle
    llm = ChatGoogle(model="gemini-2.5-flash")

    agent = Agent(task=args.task, llm=llm, browser=browser_session)

    # Run the agent
    result = await agent.run()

    # Keep the browser open after task completion for inspection/debugging
    # await browser_session.stop()

if __name__ == "__main__":
    asyncio.run(main())
