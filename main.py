import os
#from dotenv import load_dotenv
import requests


load_dotenv()

token = os.environ.get("H_API_KEY")

payload_env_creation = {
    "id": "visual-browser",
    "kind": "web",
    "mode": {"type": "visual", "width": 1200, "height": 1200},
    "start_url": "https://www.google.com/"
  }

environment = requests.post("https://agp.eu.hcompany.ai/api/v2/environments", json = payload_env_creation, headers={ "Authorization": f"Bearer {token}", "Content-Type" : "application/json"})

payload_agent_creation = {
    "name": "web-navigator",
    "description": "Navigates and operates interactive websites to carry out a task end to end.",
    "instructions": "Ground every claim in what you actually see; never invent values you have not observed. Check the page changed as expected after each action, operate the controls a task needs (filters, dropdowns, date pickers), and finish the whole task. If something is blocked or unavailable, say so plainly instead of guessing.",
    "environments": ["visual-browser"]
  }

agent = requests.post("https://agp.eu.hcompany.ai/api/v2/agents", json = payload_agent_creation, headers={ "Authorization": f"Bearer {token}", "Content-Type" : "application/json"})

if __name__ == "__main__":
    print(environment.json())
    print(agent.json())