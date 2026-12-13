"""Regenerate the README figure and the offline tour from the paper index."""
from pathlib import Path
import html
import re
import json
root=Path(__file__).resolve().parents[1]
points={'a':(42,104),'b':(141,58),'c':(141,157),'d':(247,35),'f':(247,99),'g':(247,170),'h':(352,35)}
edges=['ab','ac','bd','bf','cg','dh']
def picture(groups):
    s=''
    for i,(a,b) in enumerate(edges):
        x,y=points[a];u,v=points[b]
        length=((u-x)**2+(v-y)**2)**.5
        dx=(u-x)/length;dy=(v-y)/length
        c=next((k+1 for k,g in enumerate(groups) if a+b in g),0)
        s+=f'<path data-edge="{a+b}" d="M{x+18*dx:.1f} {y+18*dy:.1f} L{u-21*dx:.1f} {v-21*dy:.1f}" stroke="{colors[c]}" stroke-width="{3 if not c else 5}" marker-end="url(#m{c})"/>'
    for a,(x,y) in points.items():
        s+=f'<circle cx="{x}" cy="{y}" r="16" fill="#fff" stroke="#173753" stroke-width="1.6"/><text x="{x}" y="{y+6}" font-size="18" text-anchor="middle">{a}</text>'
    return s
colors=['#9ba9ae','#007461','#ba5428']
defs='<defs>'+''.join(f'<marker id="m{i}" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="13" markerHeight="13" orient="auto"><path d="M0 0L10 5L0 10Z" fill="{c}"/></marker>' for i,c in enumerate(colors))+'</defs>'
starts=[['ab','ac','bd'],['ab','ac','bf'],['ab','ac','cg'],['bd','bf','dh']]
style='font-family="Arial,sans-serif" fill="#173753"'
fig=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 856 303" {style}><title>Two maximal choices on six arrows</title>{defs}<rect width="856" height="303" rx="14" fill="#f3f7f5"/>'
for i,(label,g,caption) in enumerate([('One match',[starts[0]],'ab, ac, bd  ·  no second match fits'),('Two matches',[starts[2],starts[3]],'ab, ac, cg  +  bd, bf, dh')]):
    fig+=f'<g transform="translate({24+424*i},0)"><text x="12" y="39" font-size="23" font-weight="bold">{label}</text><g transform="translate(0,49)">{picture(g)}</g><text x="12" y="276" font-size="18">{caption}</text></g>'
(root/'guide/six.svg').write_text(fig+'<path d="M428 24V279" stroke="#ccd6d2"/></svg>\n')
rows=[]
for l in (root/'papers/audit/README.md').read_text().splitlines():
    if re.match(r'^\| \d+ ',l):
        i,name,classification,note=[v.strip() for v in l.strip('|').split('|')]
        no=int(i)
        paper=3 if no<=11 else 2 if no<=14 else 4
        note=re.sub(r'\[([^]]*)\]\([^)]*\)',r'\1',note).replace('**','')
        rows.append([no,name,classification,note,paper])
assert [r[0] for r in rows]==list(range(1,20))
papers=[p.parent.name for p in sorted((root/'papers').glob('[0-9]*/README.md'))]
assert len(papers)==5
contents=(root/'guide/template.html').read_text().replace('<!--GRAPH-->',defs+picture([])).replace('/*DATA*/',json.dumps([starts,colors,rows,papers],ensure_ascii=False))
(root/'explore.html').write_text(contents)
