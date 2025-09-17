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