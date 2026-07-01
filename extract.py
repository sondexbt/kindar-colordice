import re

with open(r'c:\Users\yasmo\Desktop\Opsify AI\dice\dice-bongo\index.html', 'r', encoding='utf-8') as f:
    text = f.read()

match = re.search(r'(<div id="devPanel" class="dev-panel">.*?)<!-- Load script -->', text, re.DOTALL)
if match:
    dev_html = match.group(1).strip()
    with open(r'c:\Users\yasmo\Desktop\Opsify AI\dice\kinder-dice\dev_html.txt', 'w', encoding='utf-8') as f2:
        f2.write(dev_html)
    print("dev_html extracted.")
else:
    print("dev_html not found.")
