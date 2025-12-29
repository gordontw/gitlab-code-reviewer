import os
import sys
import json
import urllib.request
import argparse
import subprocess
import re

def get_git_remote_info():
    try:
        url = subprocess.check_output(["git", "remote", "get-url", "origin"]).decode().strip()
        # Handle SSH and HTTP/S URLs
        # Example SSH: git@gitlab.com:group/project.git
        # Example HTTP: https://gitlab.com/group/project.git
        
        if url.startswith("git@"):
            host_part = url.split(":")[0].split("@")[1]
            path_part = url.split(":")[1]
            host = f"https://{host_part}"
        else:
            match = re.match(r"(https?://[^/]+)/(.*)", url)
            if match:
                host = match.group(1)
                path_part = match.group(2)
            else:
                raise ValueError("Could not parse git remote URL")

        project_path = path_part.replace(".git", "")
        return host, project_path
    except Exception as e:
        print(f"Error getting git remote info: {e}", file=sys.stderr)
        return None, None

def get_gitlab_changes(host, token, project_path, mr_id):
    # GitLab API supports URL-encoded project path as ID
    encoded_path = urllib.parse.quote(project_path, safe='')
    base_url = f"{host}/api/v4/projects/{encoded_path}/merge_requests/{mr_id}/changes"
    headers = {
        "PRIVATE-TOKEN": token
    }
    
    req = urllib.request.Request(base_url, headers=headers)
    
    try:
        with urllib.request.urlopen(req) as response:
            data = json.loads(response.read().decode())
            return data
    except urllib.error.HTTPError as e:
        print(f"Error fetching MR: {e.code} {e.reason}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"An error occurred: {e}", file=sys.stderr)
        sys.exit(1)

def format_changes(data):
    print(f"Title: {data.get('title')}")
    print(f"Description: {data.get('description')}")
    print("-" * 40)
    
    changes = data.get('changes', [])
    for change in changes:
        new_path = change.get('new_path')
        diff = change.get('diff')
        print(f"File: {new_path}")
        print("Diff:")
        print(diff)
        print("=" * 40)

def main():
    parser = argparse.ArgumentParser(description='Fetch GitLab MR changes automatically.')
    parser.add_argument('mr_id', type=int, help='Merge Request ID')
    args = parser.parse_args()

    token = os.environ.get('GITLAB_TOKEN')
    if not token:
        print("Error: Please set GITLAB_TOKEN environment variable.", file=sys.stderr)
        sys.exit(1)

    host, project_path = get_git_remote_info()
    if not host or not project_path:
        print("Error: Could not determine GitLab host or project path from git remote.", file=sys.stderr)
        sys.exit(1)

    print(f"Detected Host: {host}")
    print(f"Detected Project: {project_path}")
    
    data = get_gitlab_changes(host, token, project_path, args.mr_id)
    format_changes(data)

if __name__ == "__main__":
    main()