import os
import re

def connect_to_alison(file_path):
    if not os.path.exists(file_path):
        print(f"File {file_path} not found")
        return

    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()

    # 1. Update the Search Bar
    # Usually Alison search forms have action="/courses" or similar.
    # We'll look for any form that looks like a search form and point its action to Alison.
    # Pattern: <form ... action="/courses" ...> or similar
    content = re.sub(r'action="/courses"', 'action="https://alison.com/courses"', content)
    
    # 2. Update all relative links
    # Match <a ... href="PATH" ...> where PATH does not start with http, https, mailto, tel, or #
    def link_replacer(match):
        full_tag = match.group(0)
        prefix = match.group(1)
        url = match.group(2)
        suffix = match.group(3)
        
        # Skip absolute links, anchors, and common protocols
        if url.startswith(('http', 'https', 'mailto', 'tel', '#', '//')):
            return full_tag
            
        # If it's a relative path, prepend https://alison.com
        # If it starts with /, it's a root-relative path
        # If it doesn't, it's relative to current dir.
        # Most of these will be root-relative in a scraped site.
        new_url = "https://alison.com" + (url if url.startswith('/') else '/' + url)
        return f'{prefix}href="{new_url}"{suffix}'

    # Use a regex that captures the href attribute within an <a> tag
    content = re.sub(r'(<a[^>]*\s)href="([^"]*)"([^>]*>)', link_replacer, content)

    # 3. Also check for any other common relative paths in script/link tags if needed
    # but the user specifically asked for "all links", which usually means <a> tags.
    # Let's also handle form actions just in case there are others.
    content = re.sub(r'(<form[^>]*\s)action="([^"]*)"([^>]*>)', 
                     lambda m: f'{m.group(1)}action="https://alison.com{m.group(2) if m.group(2).startswith("/") else "/" + m.group(2)}"{m.group(3)}' 
                     if not m.group(2).startswith(('http', 'https', '//')) else m.group(0), 
                     content)

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"Connected search bar and links to alison.com in {file_path}")

if __name__ == '__main__':
    connect_to_alison('index.html')
    connect_to_alison(r'c:\Users\JAKE\Desktop\aliob.com copy trial.htm')
