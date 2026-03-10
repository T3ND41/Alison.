import os
import re

def verify_and_fix_links(file_path):
    if not os.path.exists(file_path):
        print(f"File {file_path} not found")
        return

    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()

    # Get list of local files
    local_files = os.listdir('.')
    
    def link_replacer(match):
        attr = match.group(1)
        url = match.group(2)
        
        # If it's already a local file that exists, keep it
        if url in local_files:
            return f'{attr}="{url}"'
        
        # If it's a URL but we have a local version (basename match)
        basename = url.split('/')[-1].split('?')[0]
        if basename in local_files:
            return f'{attr}="{basename}"'
            
        return match.group(0)

    # Replace src="..." and href="..."
    new_content = re.sub(r'(src|href)="([^"]*)"', link_replacer, content)
    
    # Special check for Bootstrap
    # Many sites use bootstrap.min.css or similar. Let's see if we have it.
    bootstrap_files = [f for f in local_files if 'bootstrap' in f.lower()]
    if bootstrap_files:
        print(f"Found bootstrap files: {bootstrap_files}")
    else:
        print("No bootstrap files found locally.")

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    print(f"Verified and fixed links in {file_path}")

if __name__ == '__main__':
    verify_and_fix_links('index.html')
