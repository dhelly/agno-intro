from agno.agent import Agent
from agno.workflow import Workflow
from agno.tools.duckduckgo import DuckDuckGoTools

from dotenv import load_dotenv

load_dotenv()

researcher = Agent(name="Researcher", tools=[DuckDuckGoTools()])
writer = Agent(name="Writer", instructions="Write engaging content")

workflow = Workflow(
    name="Content Workflow",
    description="A workflow for creating content",
    steps=[researcher, writer],
)

workflow.print_response("Crie um post para um blog sobre AI Agents", stream=True)