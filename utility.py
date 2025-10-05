import urllib.error
import requests
import urllib.request
import json

class fetch_github_activity:
  def __init__(self,username):
    self.username = username
    self.api_url = f"https://api.github.com/users/{username}/events"

  def fetch(self):
    try:
      with urllib.request.urlopen(self.api_url) as response:
        if response.status != 200:
          print(f"Error: GitHub API returned {response.status}")
          return[]
        
        data = response.read().decode("utf-8") #Convert byte to string
        return json.loads(data) #convert json to python object



    except urllib.error.HTTPError as e:
      if e.code == 404:
        print(f"Error: user '{self.username}' not found.")
      else:
        print(f"HTTP Error {e.code}: {e.reason}")
      return[]

    except urllib.error.URLError as e:
      print(f"connection error: {e.reason}")
      return[]

  def display_summary(self):
    events = self.fetch()

    if not events:
      print("No recent activity found")
      return
    
    print(f"Recent activity for {self.username}:\n")

    for event in events[:10]:
      event_type = event["type"]
      repo_name = event["repo"]["name"]

      # Interpet event type
      if event_type == "PushEvent":
        commits = len(event["payload"].get("commits", []))
        print(f"- Pushed {commits} commits to {repo_name}")

      elif event_type == "IssuesEvent":
        action = event["payload"]["action"]
        print(f"- {action.capitalize()} an issues in {repo_name}")

      elif event_type == "WatchEvent":
        print(f"- Starred {repo_name}")

      elif event_type == "PullRequestEvent":
        action = event["payload"]["action"]
        print(f"- {action.capitalize()} a pull request in {repo_name}")