from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
f=TTFont('poppins-bi.ttf'); gs=f.getGlyphSet(); cmap=f.getBestCmap(); hmtx=f['hmtx']
cap=f['OS/2'].sCapHeight
base=192; x0=205; s=86/cap
pen=SVGPathPen(gs); x=x0
text='Fiore 24h'
for ch in text:
    g=cmap[ord(ch)]
    if ch==' ':
        x+=hmtx[g][0]*s*0.75; continue
    tp=TransformPen(pen,(s,0,0,-s,x,base)); gs[g].draw(tp); x+=hmtx[g][0]*s - 2
d=pen.getCommands()
bolt='M85 38H138L118 100H165L45 268L85 145H48Z'
W=int(x)+20
for name,col in [('fiore-logo.svg','#ED1E2B'),('fiore-logo-blanco.svg','#FFFFFF')]:
    open(name,'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="30 28 {W-30} 250" fill="{col}"><path d="{bolt}"/><path d="{d}"/></svg>\n')
mark=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="30 28 150 250" fill="#ED1E2B"><path d="{bolt}"/></svg>\n'
open('fiore-rayo.svg','w').write(mark)
print(W)
