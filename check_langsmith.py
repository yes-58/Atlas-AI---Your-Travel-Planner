from dotenv import load_dotenv
from langsmith import Client
import os

load_dotenv(override=True)

client = Client(
    api_url="https://aws.api.smith.langchain.com",
    api_key=os.getenv("LANGSMITH_API_KEY")
)

try:
    projects = list(client.list_projects(limit=5))

    print("LangSmith authentication successful!")

    for project in projects:
        print(project.name)

except Exception as e:
    print("LangSmith authentication failed:")
    print(type(e).__name__, str(e))