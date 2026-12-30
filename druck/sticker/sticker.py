"""Sticker (weiß und navy) als SVG/PNG/PDF erzeugen: python3 druck/sticker/sticker.py"""
import sys, os
HIER=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HIER, '..', '..', 'quelle'))
os.chdir(HIER)
from logo import text, NAVY, GREY
import subprocess
W,H=1000,530
def logo_g(x,y,scale,cm,cs,ca):
    d1,w1,_=text('gelasio',600,'Apollo',62,0,62)
    x2=w1+24
    d2,w2,_=text('mont',600,'FACILITY',15.5,x2,37,tracking=0.2)
    d3,w3,_=text('mont',600,'MANAGEMENT',15.5,x2,60,tracking=0.2)
    lw=x2+max(w2,w3)
    return lw, lambda X: (f'<g transform="translate({X:.1f} {y}) scale({scale})"><path d="{d1}" fill="{cm}"/>'
        f'<rect x="{w1+12:.2f}" y="14" width="2" height="54" fill="{ca}"/><path d="{d2}" fill="{cs}"/><path d="{d3}" fill="{cs}"/></g>')
def center(key,wght,txt,size,y,col,tr=0.0):
    _,w,_=text(key,wght,txt,size,0,0,tracking=tr)
    d,_,_=text(key,wght,txt,size,(W-w)/2,y,tracking=tr)
    return f'<path d="{d}" fill="{col}"/>'
def sticker(bg,cm,cs,ca,ct,fn):
    lw0,_=logo_g(0,0,1,cm,cs,ca)
    sc=800/lw0
    lw,g=logo_g(0,62,sc,cm,cs,ca)
    lw*=sc
    body=f'<rect width="{W}" height="{H}" rx="36" fill="{bg}"/>'+g((W-lw)/2)
    body+=f'<rect x="{W/2-40}" y="292" width="80" height="3" fill="{ca}"/>'
    body+=center('mont',600,'IHRE GEBÄUDEREINIGUNG',34,365,cm,0.12)
    body+=center('mont',500,'info@apollo-fm.de   ·   0203 79908304',30,452,ct,0.02)
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{body}</svg>'
    open(fn+'.svg','w').write(s)
    subprocess.run(['rsvg-convert','-w','3000',fn+'.svg','-o',fn+'.png'],check=True)
    subprocess.run(['rsvg-convert','-f','pdf',fn+'.svg','-o',fn+'.pdf'],check=True)
sticker('#FFFFFF',NAVY,GREY,NAVY,NAVY,'apollo-sticker-weiss')
sticker(NAVY,'#FFFFFF','#C9D4E6','#FFFFFF','#FFFFFF','apollo-sticker-navy')
