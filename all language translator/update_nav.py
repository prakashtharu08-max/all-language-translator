import glob
import re

html_files = glob.glob('*.html')

for file in html_files:
    if file == 'index.html': continue
    
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Check if Tools is already in there
    if 'href=\"index.html#tools\"' not in content:
        # replace the Home link to include Tools below it
        content = re.sub(r'(<li><a href=\"index\.html\".*?>Home</a></li>)', r'\1\n                <li><a href="index.html#tools">Tools</a></li>', content)
        with open(file, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated navbar in {file}")

