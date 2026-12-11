# Génère banner.svg (bandeau terminal animé)
lines = [("$ whoami", "#7ee787"), ("Wally, étudiant à EPITECH Montpellier", "#e6edf3"),
         ("$ cat objectif.txt", "#7ee787"), ("Cybersécurité & IA, en recherche d'alternance", "#79c0ff")]
CW, t, out = 10.8, 0.4, []
for i, (txt, col) in enumerate(lines):
    y, w, d = 80 + i*34, len(txt)*CW, len(txt)*0.05
    out.append(f'<clipPath id="c{i}"><rect x="30" y="{y-20}" height="28" width="{w}">'
      f'<animate attributeName="width" values="0;0;{w}" keyTimes="0;{t/(t+d):.3f};1" dur="{t+d:.2f}s" fill="freeze"/></rect></clipPath>'
      f'<text x="30" y="{y}" fill="{col}" textLength="{w}" lengthAdjust="spacingAndGlyphs" clip-path="url(#c{i})">{txt.replace("&","&amp;")}</text>')
    t += d + 0.4
open("banner.svg","w").write(f'''<svg xmlns="http://www.w3.org/2000/svg" width="800" height="230" viewBox="0 0 800 230" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="18">
<rect x="1" y="1" width="798" height="228" rx="12" fill="#0d1117" stroke="#30363d" stroke-width="2"/>
<circle cx="26" cy="26" r="7" fill="#ff5f56"/><circle cx="50" cy="26" r="7" fill="#ffbd2e"/><circle cx="74" cy="26" r="7" fill="#27c93f"/>
<line x1="1" y1="46" x2="799" y2="46" stroke="#30363d"/>
{"".join(out)}
<rect x="30" y="200" width="11" height="20" fill="#7ee787" opacity="0"><set attributeName="opacity" to="1" begin="{t:.2f}s"/><animate attributeName="opacity" values="1;0" calcMode="discrete" dur="1s" begin="{t:.2f}s" repeatCount="indefinite"/></rect>
</svg>''')
