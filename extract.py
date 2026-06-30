import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

match = re.search(r'<script type="text/babel">([\s\S]*?)</script>', html)
if match:
    with open('temp_script.jsx', 'w', encoding='utf-8') as out:
        out.write(match.group(1))
    print('Script extracted to temp_script.jsx')
else:
    print('No script found')
