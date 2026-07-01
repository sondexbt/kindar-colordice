import re

with open(r'c:\Users\yasmo\Desktop\Opsify AI\dice\dice-bongo\script.js', 'r', encoding='utf-8') as f:
    text = f.read()

# Extract the rigging and panel functions
functions_to_extract = [
    r'function closeDevPanel.*?\}',
    r'function openDevPanel.*?\}',
    r'function clearDevRig.*?\}',
    r'function getRiggedColor.*?\}',
]

extracted = []
for pattern in functions_to_extract:
    match = re.search(pattern, text, re.DOTALL)
    if match:
        extracted.append(match.group(0))

with open(r'c:\Users\yasmo\Desktop\Opsify AI\dice\kinder-dice\dev_js.txt', 'w', encoding='utf-8') as f2:
    f2.write("\n\n".join(extracted))

print("dev_js extracted.")
