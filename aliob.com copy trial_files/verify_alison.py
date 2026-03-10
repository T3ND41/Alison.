import os
import re

def check_updates(file_path):
    if not os.path.exists(file_path):
        return
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    
    # Check for search bar action
    search_actions = re.findall(r'action="https://alison\.com/courses"', content)
    # Check for alison.com links
    alison_links = re.findall(r'href="https://alison\.com/', content)
    
    print(f"File: {file_path}")
    print(f"  Search form connected: {len(search_actions) > 0}")
    print(f"  Number of links connected to Alison: {len(alison_links)}")

if __name__ == '__main__':
    check_updates('index.html')
    check_updates(r'c:\Users\JAKE\Desktop\aliob.com copy trial.htm')
