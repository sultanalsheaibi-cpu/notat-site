"""Notat lexicon icons v2. 64 grid. One body cut from the logo's language (slanted lozenge dots, pen-like curves, sharp ends)
plus ONE lozenge in accent = the place the scent comes from. ic(name): body=currentColor, dot=var(--dot)."""
import math, re
def lz(x,y,r,c='d'): # the logo's dot: a lozenge with slightly uneven sides
    return f'<path class="{c}" d="M{x-r*.02:.1f} {y-r:.1f}L{x+r:.1f} {y+.02*r:.1f}L{x:.1f} {y+r:.1f}L{x-r:.1f} {y-.02*r:.1f}Z"/>'
lo=lambda x,y,r:lz(x,y,r,'')+lz(x,y,r*.56)  # the dot on open ground: olive rim keeps it visible
P=lambda d,o='':f'<path d="{d}"{o}/>'
ro=lambda s,a,x=32,y=32:f'<g transform="rotate({a} {x} {y})">{s}</g>'
fl=lambda s:f'<g transform="translate(64 0) scale(-1 1)">{s}</g>'
E=' fill-rule="evenodd"'
petal=lambda r0,r1,w:f'M32 {32-r0}C{32-w} {32-r0-4} {32-w} {32-r1+6} 32 {32-r1}C{32+w} {32-r1+6} {32+w} {32-r0-4} 32 {32-r0}Z'
def pyr(k):
    L=['M32 5L41.4 21H22.6Z','M20.7 24.4H43.3L50.3 36.6H13.7Z','M11.8 40H52.2L60 54H4Z']
    return ''.join(P(l,'' if i in k else ' opacity=".26"') for i,l in enumerate(L))
wave=lambda y,h=6:f'M4 {y}C11 {y-h} 17 {y-h} 24 {y}C31 {y+h} 37 {y+h} 44 {y}C50 {y-h} 55 {y-h} 60 {y-1}L58 {y+5}C54 {y+2} 50 {y+2} 45 {y+5.5}C37 {y+11} 30 {y+11} 22 {y+5.5}C16 {y+1.5} 11 {y+2} 6 {y+5}Z'
leaf='M32 60C30 48 12 44 10 28C9 16 18 8 32 3C46 8 55 16 54 28C52 44 34 48 32 60Z'
I={}
# ---------- families
seg=''.join(ro(P('M32 28.4L25.2 12.6C29.6 10.9 34.4 10.9 38.8 12.6Z'),a) for a in range(0,360,45))
I['citrus']=P('M32 3A29 29 0 1 1 31.9 3ZM32 7.6A24.4 24.4 0 1 0 32.1 7.6Z',E)+seg+''
I['citrus']=I['citrus'].replace(ro(P('M32 28.4L25.2 12.6C29.6 10.9 34.4 10.9 38.8 12.6Z'),45),ro('<path class="d" d="M32 28.4L25.2 12.6C29.6 10.9 34.4 10.9 38.8 12.6Z"/>',45))
I['fruit']=P('M32 14C49 14 59 25 59 38C59 52 48 61 32 61C16 61 5 52 5 38C5 25 15 14 32 14ZM15 39C15 48 21 53 29 54L29.6 49.5C23.5 48.5 19.500 45 19.500 39Z',E)+P('M21 2L27 6L32 1L37 6L43 2L40 11.500C35 9.600 29 9.600 24 11.500Z')+lz(38,36,8.5)
I['floral']=''.join(ro(P(petal(9,30,11)),a) for a in range(0,360,72))+lz(32,32,6.5)
I['green']=P('M31 62C29 44 22 26 8 14C24 20 32 32 34 46C36 30 42 14 56 4C50 20 40 38 37 62Z')+P('M24 62C22 50 16 42 5 37C18 38 26 46 29 62Z')+P('M41 62C43 52 49 45 60 41C52 47 47 54 46 62Z')+lo(32,10,8)
I['herbal']=P('M30.6 62C30.6 44 31 24 32 4C33 24 33.4 44 33.4 62Z')+''.join(P(f'M29 {y}C19 {y-1} 11 {y-7} 8 {y-16}C19 {y-15} 27 {y-9} 29 {y}Z')+P(f'M35 {y}C45 {y-1} 53 {y-7} 56 {y-16}C45 {y-15} 37 {y-9} 35 {y}Z') for y in (28,42,56))+lo(32,9,8)
# spice: clove bud
I['spice']=''.join(ro(P('M32 27C27 22 25.500 14 32 2C38.500 14 37 22 32 27Z',E),a) for a in range(0,360,45))+lz(32,32,5.5)
# wood: log cut end with rings, pith is the scent
I['woody']=P('M32 4C48 3 61 15 60 32C61 49 49 61 32 60C15 61 3 49 4 32C3 15 15 3 32 4ZM32 9C18 8.600 8.600 18 9 32C8.600 46 18 55.400 32 55C46 55.400 55.400 46 55 32C55.400 18 46 8.600 32 9Z',E)+P('M33 15C44 14 50 22 49 32C50 43 42 50 32 49C22 50 14 42 15 32C14 24 19 17 26 15.500L27.500 20C22 21.500 19.500 26 19.600 32C19 40 25 45 32 44.500C40 45 45 39 44.500 32C45 25 41 19 33 19.500Z')+lz(32,32,7.5)
# earth: ground cut with roots
I['earthy']=P('M2 22H62L58 34H6Z')+P('M30 19C30 11 27 6 20 2C29 4 33 8 34 13C35.500 9 39 6 45 5C39 9 36.500 13 36 19Z')+P('M28 37H36C37 45 35.500 54 32 62C28.500 54 27 45 28 37Z')+P('M15 37H23C23 45 19 53 10 58C15 51 16 44 15 37Z')+P('M41 37H49C48 44 49 51 54 58C45 53 41 45 41 37Z')+lz(32,28,5)
# resin tear on bark
I['balsamic']=P('M32 3C40 17 52 28 52 41C52 53 43 61 32 61C21 61 12 53 12 41C12 28 24 17 32 3ZM20 41C20 49 25 54 32 54.500L32 50C27.500 50 24.500 46.500 24.500 41Z',E)+lz(38,36,6.5)
# gourmand: vanilla pod, curved, with seeds
I['gourmand']=P('M18.5 3.0L31.5 10.5L31.5 25.5L18.5 33.0L5.5 25.5L5.5 10.5Z')+P('M46.5 3.0L59.5 10.5L59.5 25.5L46.5 33.0L33.5 25.5L33.5 10.5ZM46.5 8.5L54.7 13.2L54.7 22.8L46.5 27.5L38.3 22.8L38.3 13.2Z',E)+P('M32.5 27.0L45.5 34.5L45.5 49.5L32.5 57.0L19.5 49.5L19.5 34.5Z')+lz(32.5,42,7.5)
# smoke over ember
I['smoky']=P('M33 44C22 38 21 30 29 23C35 17 35 11 30 3C42 9 45 18 37 26C31 32 30 37 38 41C38 43 36 44.500 33 44Z')+P('M17 37C12 32 13 26 17 22C20 18 20 15 18 11C25 16 26 22 21 27C18 30 18 33 21 36Z')+P('M8 49H24L32 57L40 49H56L49 61H15Z')+lz(32,48.5,5.5)
# animal: gazelle head with long horns
I['animal']=P('M27 27C20 22 15 13 17 2C21 11 26 17 31 23H33C38 17 43 11 47 2C49 13 44 22 37 27C43 27 50 26 56 22C54 31 47 35 42 36C41 46 37 56 32 62C27 56 23 46 22 36C17 35 10 31 8 22C14 26 21 27 27 27Z')+lz(32,40,5.5)
# marine: wave
I['marine']=P('M3 46C5 25 19 11 37 12C49 13 58 21 59 32C54 25 47 23 41 26C35 29 35 36 40 39C47 43 55 41 61 37L61 47C49 54 34 54 24 48C18 44 10 43 3 46Z')+P('M4 53C14 49 21 51 28 55C38 60 50 60 61 54V60C48 65 36 64 26 59.500C19 56.500 12 56 4 59Z')+lz(46,33,5.5)
# musk: pouch
I['musk']=P('M24 5C28 8 36 8 40 5C40 11 38 15 36 18C48 23 57 33 57 44C57 55 46 61 32 61C18 61 7 55 7 44C7 33 16 23 28 18C26 15 24 11 24 5ZM22 26C16 31 12.500 37 12.500 44H17C17 37 20 32 25 28Z',E)+lz(36,42,8)
# ---------- roles
I['top']=pyr({0})+lz(32,15,4); I['heart']=pyr({1})+lz(32,30.5,4.6); I['base']=pyr({2})+lz(32,47,5.4); I['tophheart']=pyr({0,1})+lz(32,30.5,4.6)
# ---------- extraction
I['distil']=P('M14 23C11 14 16 6 24 6C30 6 33 10 38 14L59 30L56 35L35 21C32 19 30 20 30 23C39 27 43 34 43 42C43 48 40 52 36 55H9C5 52 2 48 2 42C2 34 6 27 14 23Z')+P('M8 59H37V63H8Z')+lo(54,46,8.5)
I['solvent']=P('M24 3H40V8H38V23L55 52C58 57 55 61 50 61H14C9 61 6 57 9 52L26 23V8H24ZM30.500 8V24.500L21 41H43L33.500 24.500V8Z',E)+lz(32,51,6)
I['tincture']=P('M22 3H42V11H22Z')+P('M24 14H40V20C48 22 52 27 52 34V56C52 59.500 50 61 47 61H17C14 61 12 59.500 12 56V34C12 27 16 22 24 20ZM17 36V56H47V36Z',E)+lz(32,46,8)
I['press']=P('M6 4H58V11H6Z')+P('M28 11H36V24H28ZM28 14.500V16.500H36V14.500ZM28 19V21H36V19Z',E)+P('M14 24H50V31H14Z')+P('M12 35C12 46 21 53 32 53C43 53 52 46 52 35ZM18 39H46C44 44 39 48 32 48C25 48 20 44 18 39Z',E)+lz(32,59,4.5)
hexa='M32 3L57.100 17.500V46.500L32 61L6.900 46.500V17.500ZM32 9.500L12.600 20.700V43.300L32 54.500L51.400 43.300V20.700Z'
I['synth']=P(hexa,E)+P('M18.500 25L22.500 25V39H18.500Z')+P('M33.500 48.800L31.500 45.300L43.600 38.300L45.600 41.800Z')+P('M31.500 18.700L33.500 15.200L45.600 22.200L43.600 25.700Z')+lz(32,32,6.5)
I['raw']=P('M14 61L4 47L36 6L41 10L47 3L60 17L54 22L57 27L27 58L21 55ZM13 47L16.500 50.500L42 19L39.500 16.500ZM24.500 50L28 53L48.500 30L45.500 27Z',E)+lz(32,41,0.1)+lz(47,15,5.5)
# ---------- regions
I['arabia']=P('M1 58C15 55 22 42 28 27C30 23 33 21 36 20.500C28 33 28 47 35 58Z')+P('M39.500 21.500C43 24 41.500 29 42.500 33C44.500 42 51 52 63 57V58H40C33 47 33 33 39.500 21.500Z')+lo(53,13,10)
lot=lambda a,h,w:ro(P(f'M32 50C{32-w} 42 {32-w} {h+14} 32 {h}C{32+w} {h+14} {32+w} 42 32 50Z'),a,32,52)
I['sasia']=lot(-72,22,8)+lot(72,22,8)+lot(-38,15,9)+lot(38,15,9)+lot(0,8,10)+P('M10 56C22 60 42 60 54 56C50 62 14 62 10 56Z')+''
I['sasia']+=lz(32,37,5)
I['seasia']=P('M29 47C31 37 31 28 27 20C20 17 13 19 6 27C7 17 14 11 24 13C20 8 14 6 8 7C17 1 27 4 30 11C35 4 44 2 53 8C46 8 41 10 37 14C46 13 54 19 56 29C49 21 42 19 35 21C38 30 37 39 34 47Z')+P(wave(52,4))+lo(51,38,8)
I['easia']=P('M32 2L36 9C44 13 52 14 60 11C58 18 53 21 47 22V29H17V22C11 21 6 18 4 11C12 14 20 13 28 9Z')+P('M17 33H47C52 35 57 35 62 33C60 40 55 43 50 44V61H40V47H24V61H14V44C9 43 4 40 2 33C7 35 12 35 17 33Z')+lz(32,54,6)
I['med']=P('M30 62C31 42 27 22 17 5C30 19 36 40 34.500 62Z')+''.join(ro(P('M0 0C-3 -8 -11 -13 -21 -13C-18 -4 -10 1 0 0Z'),0,0,0).replace('rotate(0 0 0)',f'translate({x} {y}) scale({s} 1)') for x,y,s in ((25,24,1),(29,40,1),(26,20,-1),(31,33,-1),(34,50,-1)))+lo(15,50,8.5)
I['africa']=P('M3 26C8 14 20 8 34 9C48 8 58 15 62 27C54 24 47 24 41 27C38 30 37 36 38 45C39 52 42 57 46 61H20C25 57 28 51 28 44C28 36 26 30 22 27C16 24 10 24 3 26Z')+lo(53,45,8.5)
I['americas']=P('M31 61C30 50 29 41 28 32C21 33 14 30 11 22C10 17 10 13 11 9C14 13 15 18 19 21C22 23 25 24 27.500 24C27 17 28 10 32 3C36 10 37 17 36.500 30C40 30 44 28 46 24C48 21 48 17 50 13C54 18 54 25 51 30C48 35 42 38 36.500 38C36 46 35.500 53 35 61Z')+P('M8 58H56V62H8Z')+lo(14,46,8)
I['sea']=P('M4 26C14 10 32 5 46 13C50 15 52 17 54 19L62 10C61 17 61 24 63 32L53 26C45 37 25 42 4 26Z')+P(wave(48,6))+lz(22,23,5.5)
I['film']=P('M6 8H58C60 8 61 9 61 11V53C61 55 60 56 58 56H6C4 56 3 55 3 53V11C3 9 4 8 6 8ZM8 13V18H13V13ZM18 13V18H23V13ZM41 13V18H46V13ZM51 13V18H56V13ZM8 46V51H13V46ZM18 46V51H23V46ZM41 46V51H46V46ZM51 46V51H56V46ZM8 22V42H56V22Z',E)+lz(32,32,8)

# colour: bodies take a brand colour with an olive edge; olive itself is only line and small detail
C={'citrus':(range(1,9),'p'),'fruit':([0],'k'),'floral':(range(0,5),'k'),'green':([0,1,2],'g'),'herbal':(range(1,7),'g'),'spice':(range(0,8),'p'),'woody':([0],'p'),'earthy':([0,1],'b'),'balsamic':([0],'p'),'gourmand':([0,2],'p'),'smoky':([2],'b'),'animal':([0],'b'),'marine':([0],'k'),'musk':([0],'k'),
'distil':([0],'p'),'press':([3],'p'),'solvent':([0],'k'),'tincture':([0,1],'p'),'synth':([0],'k'),'raw':([0],'b'),'arabia':([0,1],'p'),'sasia':(range(0,5),'k'),'seasia':([0],'g'),'easia':([0,1],'k'),'med':(range(1,6),'g'),'africa':([0],'p'),'americas':([0],'g'),'sea':([0],'k'),'film':([0],'k')}
for _k,(_n,_c) in C.items():
    _i=[-1]
    def _f(m):
        if 'class="d"' in m.group(0): return m.group(0)
        _i[0]+=1; return m.group(0).replace('<path ','<path class="c" ',1) if _i[0] in _n else m.group(0)
    I[_k]=re.sub(r'<path [^>]*>',_f,I[_k])
for _k,_a in (('top','0'),('heart','1'),('base','2'),('tophheart','01')):
    _i=[-1]
    def _g(m):
        _i[0]+=1
        return re.sub(r' opacity="[^"]*"','',m.group(0)).replace('<path ',f'<path class="{"kpb"[_i[0]]+"l" if str(_i[0]) in _a else "off"}" ',1)
    I[_k]=re.sub(r'<path [^>]*>',_g,re.sub(r'<path class="d".*?>','',I[_k]))
def ic(k,line=False,cls=''): return f'<svg class="i c-{C[k][1] if k in C else "r"} {cls}" viewBox="-1 -1 66 66" fill="currentColor" aria-hidden="true">{I[k]}</svg>'
CSS=".i{display:block;flex:none;color:#353524;--c:#F2A97E;--dot:#F4EDE4}.i .c,.i .kl,.i .pl,.i .bl{fill:var(--c);stroke:currentColor;stroke-width:2.6;stroke-linejoin:round}.i .d{fill:var(--dot);stroke:currentColor;stroke-width:2}.i.c-k{--c:#E7B7C2;--dot:#F2A97E}.i.c-b{--c:#BAB5A0;--dot:#F2A97E}.i.c-g{--c:#B7BA86;--dot:#F2A97E}.i .kl{fill:#E7B7C2}.i .pl{fill:#F2A97E}.i .bl{fill:#BAB5A0}.i .off{fill:none;stroke:currentColor;stroke-width:1.6;opacity:.38}"
