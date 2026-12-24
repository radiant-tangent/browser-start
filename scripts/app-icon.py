"""Generate the installable-app icon (a grid of service glyphs).

Run from the repo root:
  python3 scripts/app-icon.py
Requires rsvg-convert (brew install librsvg).
"""
import os, subprocess
# 24x24 stroke glyphs, one per kind of service on the start page
G = {
 'mail':   '<rect x="3" y="5.5" width="18" height="13" rx="2"/><path d="M3.5 7l8.5 6 8.5-6"/>',
 'cal':    '<rect x="3.5" y="5" width="17" height="15" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4"/>',
 'play':   '<path d="M8 5.5v13l10.5-6.5z" fill="#fff"/>',
 'book':   '<path d="M12 6.5C10 5 7 4.5 3.5 5v13c3.5-.5 6.5 0 8.5 1.5 2-1.5 5-2 8.5-1.5V5C17 4.5 14 5 12 6.5zM12 6.5v13"/>',
 'check':  '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
 'cloud':  '<path d="M7 18.5h10a4 4 0 0 0 .4-8 5.5 5.5 0 0 0-10.6 1.2A3.4 3.4 0 0 0 7 18.5z"/>',
 'photo':  '<rect x="3.5" y="5" width="17" height="14" rx="2"/><path d="M4 17l5-5.5 4 4 2.5-2.5L20 17.5"/><circle cx="15.5" cy="9" r="1.3" fill="#fff"/>',
 'down':   '<path d="M12 4v11M7 10.5l5 5 5-5M5 19.5h14"/>',
 'audio':  '<path d="M4.5 16v-3a7.5 7.5 0 0 1 15 0v3"/><rect x="3.5" y="14" width="4" height="6" rx="1.5" fill="#fff"/><rect x="16.5" y="14" width="4" height="6" rx="1.5" fill="#fff"/>',
}
ORDER = [('mail','#e5484d'),('cal','#0090ff'),('play','#f76b15'),
         ('book','#30a46c'),('check','#d6409f'),('cloud','#12a594'),
         ('photo','#8e4ec6'),('down','#3e63dd'),('audio','#e5a000')]
def svg(grid, bg_rounded):
    S=512; gap=grid*0.06; t=(grid-2*gap)/3; o=(S-grid)/2
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{S}" height="{S}" viewBox="0 0 {S} {S}">']
    if bg_rounded: out.append(f'<rect width="{S}" height="{S}" rx="{S*0.22}" fill="#f5f4f0"/>')
    else: out.append(f'<rect width="{S}" height="{S}" fill="#f5f4f0"/>')
    for i,(g,c) in enumerate(ORDER):
        x=o+(i%3)*(t+gap); y=o+(i//3)*(t+gap); s=t/24*0.62; p=(t-24*s)/2
        out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{t:.1f}" height="{t:.1f}" rx="{t*0.24:.1f}" fill="{c}"/>')
        out.append(f'<g transform="translate({x+p:.2f} {y+p:.2f}) scale({s:.3f})" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{G[g]}</g>')
    out.append('</svg>'); return '\n'.join(out)
OUT = 'icons/app'
os.makedirs(OUT, exist_ok=True)
open(f'{OUT}/icon.svg','w').write(svg(400,True))
mask = svg(340,False)  # content kept inside the maskable safe zone
def png(src, w, name):
    subprocess.run(['rsvg-convert','-w',str(w),'-o',f'{OUT}/{name}'], input=src.encode(), check=True)
png(svg(400,True), 192, 'icon-192.png')
png(svg(400,True), 512, 'icon-512.png')
png(mask, 512, 'maskable-512.png')
png(mask, 180, 'apple-touch-icon.png')
