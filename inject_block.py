import sys

html = '''
<div class="block-ref" id="blockPanel">
  <div class="bl-title">BLOCK COLORS</div>
  <div class="bl-row" id="bl-red" onclick="toggleBlock('red')">
    <div class="bl-sq red"></div>
    <div class="bl-label">RED</div>
    <div class="bl-ban">🚫</div>
  </div>
  <div class="bl-row" id="bl-orange" onclick="toggleBlock('orange')">
    <div class="bl-sq orange"></div>
    <div class="bl-label\">ORANGE</div>
    <div class="bl-ban">🚫</div>
  </div>
  <div class="bl-row" id="bl-yellow" onclick="toggleBlock('yellow')">
    <div class="bl-sq yellow"></div>
    <div class="bl-label">YELLOW</div>
    <div class="bl-ban">🚫</div>
  </div>
  <div class="bl-row" id="bl-green" onclick="toggleBlock('green')">
    <div class="bl-sq green"></div>
    <div class="bl-label">GREEN</div>
    <div class="bl-ban">🚫</div>
  </div>
  <div class="bl-row" id="bl-blue" onclick="toggleBlock('blue')">
    <div class="bl-sq blue"></div>
    <div class="bl-label">BLUE</div>
    <div class="bl-ban">🚫</div>
  </div>
  <div class="bl-row" id="bl-purple" onclick="toggleBlock('purple')">
    <div class="bl-sq purple"></div>
    <div class="bl-label">PURPLE</div>
    <div class="bl-ban">🚫</div>
  </div>
</div>
'''

path = r'c:\Users\yasmo\Desktop\Opsify AI\dice\kinder-dice\index.html'
with open(path, 'r', encoding='utf-8') as f:
    text = f.read()

if 'id="blockPanel"' not in text:
    text = text.replace('</body>', html + '\n</body>')
    with open(path, 'w', encoding='utf-8') as f:
        f.write(text)
    print('blockPanel added!')
else:
    print('blockPanel already exists!')
