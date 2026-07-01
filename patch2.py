import re

path = r'c:\Users\yasmo\Desktop\Opsify AI\dice\kinder-dice\index.html'
with open(path, 'r', encoding='utf-8') as f:
    text = f.read()

# 1. Add Theme Toggle button
theme_btn_html = '''  <button class="theme-btn" id="themeToggleBtn" onclick="toggleTheme()">
    <span id="themeIcon">🌙</span>
  </button>'''
if 'id="themeToggleBtn"' not in text:
    text = text.replace('<div class="theme-wrap" id="themeWrap">', '<div class="theme-wrap" id="themeWrap">\n' + theme_btn_html)

# 2. Add devPanel HTML
with open(r'c:\Users\yasmo\Desktop\Opsify AI\dice\kinder-dice\dev_html.txt', 'r', encoding='utf-8') as f:
    dev_html = f.read()

if 'id="devPanel"' not in text:
    text = text.replace('</body>', dev_html + '\n</body>')

# 3. Add JS for Theme and devPanel
if 'function toggleTheme()' not in text:
    js_to_add = '''
function toggleTheme() {
  document.body.classList.toggle('light');
  document.body.classList.toggle('dark');
  var isDark = document.body.classList.contains('dark');
  document.getElementById('themeIcon').textContent = isDark ? '🌙' : '☀️';
}
function closeDevPanel() {
  document.getElementById("devPanel").style.display = "none";
}
function openDevPanel() {
  document.getElementById("devPanel").style.display = "block";
}
function clearDevRig() {
  for (var i = 0; i < 6; i++) {
    var select = document.getElementById("rigDice-" + i);
    if (select) select.value = "none";
  }
}
function getRiggedColor(index) {
  var select = document.getElementById("rigDice-" + index);
  if (select && select.value !== "none") {
    return select.value;
  }
  return null;
}
document.addEventListener('keydown', function(e) {
  if (e.ctrlKey && e.shiftKey && e.key.toLowerCase() === 'l') {
    var panel = document.getElementById("devPanel");
    if(panel.style.display === "none") { openDevPanel(); } else { closeDevPanel(); }
  }
});
'''
    text = text.replace('</script>\n\n\n<div class="theme-wrap"', js_to_add + '\n</script>\n\n\n<div class="theme-wrap"')

# 4. Integrate getRiggedColor into randomFallback
text = text.replace('r.push({id:pool[Math.floor(Math.random()*pool.length)]})', 'r.push({id: getRiggedColor(i) || pool[Math.floor(Math.random()*pool.length)]})')

# 5. Integrate into map
old_map = 'results=data.results.map(function(r){var id=r&&r.id?r.id:pool[Math.floor(Math.random()*pool.length)];if(blockedColors[id])id=pool[Math.floor(Math.random()*pool.length)];return{id:id};});'
new_map = 'results=data.results.map(function(r, i){var id=r&&r.id?r.id:(getRiggedColor(i)||pool[Math.floor(Math.random()*pool.length)]);if(!getRiggedColor(i) && blockedColors[id])id=pool[Math.floor(Math.random()*pool.length)];return{id:id};});'
text = text.replace(old_map, new_map)

old_map_m = 'results=data.results.map(function(r){var id=r&&r.id?r.id:mpool[Math.floor(Math.random()*mpool.length)];if(blockedColors[id])id=mpool[Math.floor(Math.random()*mpool.length)];return{id:id};});'
new_map_m = 'results=data.results.map(function(r, i){var id=r&&r.id?r.id:(getRiggedColor(i)||mpool[Math.floor(Math.random()*mpool.length)]);if(!getRiggedColor(i) && blockedColors[id])id=mpool[Math.floor(Math.random()*mpool.length)];return{id:id};});'
text = text.replace(old_map_m, new_map_m)

with open(path, 'w', encoding='utf-8') as f:
    f.write(text)

print("Applied patch2 successfully!")
