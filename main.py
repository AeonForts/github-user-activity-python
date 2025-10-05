import sys
from utility import fetch_github_activity

def main():
    if len(sys.argv) < 2:
      print("Usage: Python main.py <username>")
      return
  
    username = sys.argv[1]
    fetcher = fetch_github_activity(username)
    fetcher.display_summary()

if __name__ == "__main__":
  main()