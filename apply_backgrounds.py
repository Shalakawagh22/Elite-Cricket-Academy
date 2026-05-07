from pathlib import Path
import re

root = Path(r'c:/Users/user/Desktop/EliteCricket_A-main')
files = list(root.glob('templates/*.html')) + [root / 'static/css/style.css', root / 'static/css/base.css']

new_body = (
    "background-color: #f9fafb;\n"
    "            background-image: linear-gradient(135deg, rgba(249,250,251,0.95), rgba(240,253,244,0.95)), url('/static/images/global_bg.png');\n"
    "            background-size: cover;\n"
    "            background-position: center top;\n"
    "            background-repeat: no-repeat;\n"
    "            background-attachment: fixed;\n"
    "            background-blend-mode: lighten;"
)

pattern = re.compile(r'background:\s*linear-gradient\(135deg,\s*#f9fafb 0%,\s*#f0fdf4 100%\);')
style_match = re.compile(r'(body\s*\{\s*\n\s*margin:\s*0;\s*\n\s*font-family:\s*\'Poppins\',\s*sans-serif;\s*\n)(\s*\})')
base_match = re.compile(r'background:\s*linear-gradient\(135deg,\s*var\(--bg-light\) 0%,\s*#f0fdf4 100%\);')

for file in files:
    text = file.read_text(encoding='utf-8')
    original = text

    if file.name == 'style.css':
        text = re.sub(
            style_match,
            r"\1            color: #1f2937;\n            line-height: 1.6;\n            background-color: #f9fafb;\n            background-image: linear-gradient(180deg, rgba(249,250,251,0.97), rgba(240,253,244,0.97)), url('../images/global_bg.png');\n            background-size: cover;\n            background-position: center top;\n            background-repeat: no-repeat;\n            background-attachment: fixed;\n            background-blend-mode: lighten;\n\2",
            text,
            count=1,
        )
    elif file.name == 'base.css':
        text = base_match.sub(new_body, text)
    else:
        text = pattern.sub(new_body, text)

    if text != original:
        file.write_text(text, encoding='utf-8')
        print('updated', file.relative_to(root))
