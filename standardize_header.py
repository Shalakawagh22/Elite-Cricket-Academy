import os
import re

template_dir = r'c:\Users\user\Desktop\EliteCricket_A-main\templates'

header_regex = re.compile(r'<header.*?>.*?</header>', re.DOTALL)
include_stmt = "{% include 'header.html' %}"

processed = 0

for filename in os.listdir(template_dir):
    if filename.endswith('.html') and filename != 'header.html':
        filepath = os.path.join(template_dir, filename)
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # If it has a header tag but doesn't have the include statement yet
        if header_regex.search(content) and include_stmt not in content:
            new_content = header_regex.sub(include_stmt, content)
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(new_content)
            processed += 1
            print(f"Replaced header in {filename}")
        elif include_stmt not in content:
            # If there's no header tag and no include statement, maybe we should insert it after <body>
            # But let's only replace existing headers to avoid breaking dashboard_admin.html
            pass

print(f"Successfully replaced headers in {processed} files.")
