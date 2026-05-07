import os

template_dir = r'c:\Users\user\Desktop\EliteCricket_A-main\templates'
css_link = '\n    <!-- Global UI Injection -->\n    <link rel="stylesheet" href="/static/css/global_ui.css">\n'

processed_count = 0
for filename in os.listdir(template_dir):
    if filename.endswith('.html'):
        filepath = os.path.join(template_dir, filename)
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Check if already injected
            if 'global_ui.css' not in content:
                # Find the closing </head> tag to inject before it
                if '</head>' in content:
                    content = content.replace('</head>', css_link + '</head>')
                else:
                    # If there's no </head>, just prepend it to the top
                    content = css_link + content
                
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(content)
                processed_count += 1
                print(f"Updated {filename}")
            else:
                print(f"Skipped {filename} (already injected)")
        except Exception as e:
            print(f"Error processing {filename}: {e}")

print(f"\nSuccessfully updated {processed_count} files.")
