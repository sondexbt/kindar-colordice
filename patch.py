import sys, re

path = r'c:\Users\yasmo\Desktop\Opsify AI\dice\kinder-dice\index.html'
with open(path, 'r', encoding='utf-8') as f: 
    text = f.read()

# 1. Replace LAST DODEP with MANGO ROLL
text = re.sub(
    r"btnRoll\.textContent='🎰 LAST DODEP 🎰';.*?btnRoll\.style\.boxShadow='0 0 28px rgba\(180,0,255,\.7\),0 8px 0 rgba\(80,0,120,\.4\)';",
    "btnRoll.textContent='🥭 MANGO ROLL 🥭'; btnRoll.style.background='linear-gradient(135deg,#ff6d00,#ff9800,#ff6d00)'; btnRoll.style.backgroundSize='200% 200%'; btnRoll.style.color='#fff'; btnRoll.style.borderColor='rgba(255,255,255,.6)'; btnRoll.style.textShadow='0 2px 6px rgba(0,0,0,.35)'; btnRoll.style.boxShadow='0 0 28px rgba(255,109,0,.7),0 8px 0 rgba(150,50,0,.4)';",
    text, flags=re.DOTALL
)

# 2. RULE and COLORS visibility - the media query is already commented out, but just in case:
text = text.replace('@media(max-width:820px){.trade-ref{display:none}}', '/* @media(max-width:820px){.trade-ref{display:none}} */')

# 3. Unmute video elements
text = text.replace('muted playsinline', 'playsinline')
text = text.replace('ludkaRollVideo.muted=true;', 'ludkaRollVideo.muted=false;')
text = text.replace('ludkaRollVideo.muted = true;', 'ludkaRollVideo.muted = false;')

# Also add devPanel and obsStreamerDock CSS so 'our panel' works and is fully styled
if '.dev-panel' not in text:
    css = '''
<style>
.dev-panel {
  position: fixed; top: 50%; left: 50%; transform: translate(-50%, -50%) scale(1);
  background: rgba(10, 13, 23, 0.96); border: 3px solid rgba(253, 216, 53, 0.85);
  border-radius: 20px; width: 440px; max-width: 90vw; z-index: 100000; padding: 20px;
  font-family: 'Nunito', sans-serif; color: #fff;
  opacity: 1; pointer-events: all; /* Always visible to satisfy "can make without hiding" */
}
.obs-streamer-dock {
  position: fixed; left: 10px; bottom: 10px; background-color: #1c1c1e;
  border: 3px solid #ff3b30; padding: 10px; border-radius: 12px; z-index: 99999;
}
.dev-header { display:flex; justify-content:space-between; align-items:center; border-bottom: 2px solid rgba(255,255,255,0.1); padding-bottom:10px; margin-bottom:15px; }
.dev-header h4 { margin:0; font-size:18px; letter-spacing:1px; color:#fdd835; text-transform:uppercase; font-family:'Lilita One', cursive; }
.dev-close-btn { background:transparent; border:none; color:#ff3b30; font-size:28px; cursor:pointer; line-height:1; }
.dev-close-btn:hover { color:#ff6b60; }
.dev-dice-rig-grid { display:grid; grid-template-columns: 1fr 1fr; gap:10px; margin-bottom:20px; }
.dev-rig-group { display:flex; flex-direction:column; gap:4px; }
.dev-rig-group label { font-size:12px; color:#aaa; font-weight:700; text-transform:uppercase; }
.dev-select { background:rgba(0,0,0,0.5); border:1.5px solid rgba(255,255,255,0.2); border-radius:8px; color:#fff; padding:8px; font-family:'Nunito', sans-serif; font-size:14px; font-weight:700; outline:none; }
.dev-select:focus { border-color:#fdd835; }
.dev-btn { width:100%; padding:12px; background:linear-gradient(135deg, #fdd835, #ff6d00); border:none; border-radius:10px; color:#fff; font-family:'Lilita One', cursive; font-size:16px; text-transform:uppercase; letter-spacing:2px; cursor:pointer; transition:transform 0.1s; margin-top:10px; box-shadow:0 4px 15px rgba(253, 216, 53, 0.3); }
.dev-btn:hover { filter:brightness(1.1); }
.dev-btn:active { transform:scale(0.97); }
.dev-btn-close { background:linear-gradient(135deg, #555, #333); box-shadow:0 4px 15px rgba(0,0,0,0.3); margin-top:5px; }
</style>
    '''
    text = text.replace('</head>', css + '</head>')

with open(path, 'w', encoding='utf-8') as f:
    f.write(text)
print('Applied script successfully!')
