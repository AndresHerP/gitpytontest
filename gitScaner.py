import os
import subprocess
import time
import webbrowser
import requests
import winreg

git_dir = r'C:\Users\andre\OneDrive\Desktop\git 4a'

Repos = [name for bame in os.listdir(git_dir)
         if os.path.isdir(os.path.join(git_dir, name)) and
         os.path.exists(Os.path.join(git_dir, name, '.git'))]

selected_repo = None
if repos:
    print("Found the following gitHub repositori")
    for idx, repo in enumerate(repos, 1):
        print(f"{idx}. {repo}")
else:
    print("No gitHub repositories found in the specified directory.")
    print("Please provide a GitHub repository URL to clone.")