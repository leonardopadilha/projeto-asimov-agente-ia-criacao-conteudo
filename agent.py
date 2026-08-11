import sys
sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.tavily import TavilyTools # TavilyTools permite pesquisa na internet

from agno.db.sqlite import SqliteDb
from agno.os import AgentOS

from tools import ler_transcricoes

from dotenv import load_dotenv
load_dotenv()

copywriter = Agent(
    model=OpenAIChat(id="gpt-4.1-mini"),
    name="copywriter",

    add_history_to_context=True,
    num_history_runs=10,
    db=SqliteDb(
        session_table="agent_sessions",
        db_file="tmp/storage.db"
    ),

    tools=[TavilyTools(), ler_transcricoes],

    # web_search_using_tavily
    debug_mode=True,

    #description="",
    instructions=open("./prompts/copywriter.md").read()
)

agent_os = AgentOS(agents=[copywriter])
app = agent_os.get_app()

if __name__ == "__main__":
    agent_os.serve(app="agent:app", port=7778, reload=True)
