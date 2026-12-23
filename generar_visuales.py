"""Render deterministically from official transcribed CSV; no chart data hardcoded."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from analizar import ROOT, load, analyze

BG='#101827'; PANEL='#18263a'; WHITE='#f5f7fa'; MUTED='#b8c5d6'; BLUE='#77b8ff'; GOLD='#f5b86b'; GRID='#34455b'
W,H=1400,810

def font(size,bold=False):
    folder=Path('C:/Windows/Fonts')
    paths=[folder/('segoeuib.ttf' if bold else 'segoeui.ttf'),Path('/usr/share/fonts/truetype/dejavu')/('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf')]
    for p in paths:
        if p.exists(): return ImageFont.truetype(str(p),size)
    return ImageFont.truetype('DejaVuSans.ttf',size)

def txt(d,x,y,s,size=24,color=WHITE,bold=False,anchor=None):
    d.text((x,y),str(s),font=font(size,bold),fill=color,anchor=anchor)

def fmt(n): return f'{n:,}'.replace(',','.')

def base(title,subtitle):
    im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
    d.rectangle((0,0,12,H),fill=BLUE)
    txt(d,55,35,'URUGUAY EN DATOS  /  REPORTES Y JUSTICIA',19,BLUE,True)
    txt(d,55,78,title,43,WHITE,True)
    txt(d,55,139,subtitle,24,MUTED)
    return im,d

def panel(d,x,y,w,h,years,values,label,color,max_value,delta):
    d.rounded_rectangle((x,y,x+w,y+h),radius=22,fill=PANEL)
    txt(d,x+30,y+26,label,25,WHITE,True)
    txt(d,x+w-30,y+28,delta,28,color,True,'ra')
    left=x+47; right=x+w-45; top=y+120; bottom=y+h-72
    step=(right-left)/len(values); bw=step*.49
    for frac in (0,.5,1):
        yy=bottom-(bottom-top)*frac;d.line((left,yy,right,yy),fill=GRID,width=2)
    for i,(yr,v) in enumerate(zip(years,values)):
        cx=left+step*(i+.5); ty=bottom-v/max_value*(bottom-top)
        d.rounded_rectangle((cx-bw/2,ty,cx+bw/2,bottom),radius=7,fill=color)
        txt(d,cx,ty-12,fmt(v),24,WHITE,True,'ms')
        txt(d,cx,bottom+18,yr,21,MUTED,False,'ma')

def footer(d,line):
    txt(d,55,713,line,23,WHITE,True)
    txt(d,55,764,'Fuentes: SENACLAFT, Informe estadístico 2021–2025; BCU, Memoria UIAF 2025.',19,MUTED)

def render():
    rows=load(); m=analyze(rows); yrs=[r['year'] for r in rows]; out=ROOT/'assets';out.mkdir(exist_ok=True)
    im,d=base('Más reportes, menos remisiones a Fiscalía','Los dos indicadores se mueven en direcciones opuestas en el quinquenio.')
    panel(d,55,205,632,470,yrs,[r['ros_total'] for r in rows],'Reportes recibidos',BLUE,1200,f"+{m['ros_change_pct']:.1f}%")
    panel(d,713,205,632,470,yrs,[r['referrals'] for r in rows],'Casos remitidos',GOLD,25,f"{m['referrals_change_pct']:.1f}%")
    footer(d,'No sabemos si los casos remitidos provienen de los reportes del mismo año.')
    im.save(out/'01-reportes-remisiones.png')
    im,d=base('Una condena no es un reporte','La estadística judicial cuenta personas; la inteligencia financiera cuenta reportes.')
    panel(d,55,205,1290,470,yrs,[r['persons_convicted'] for r in rows],'Personas condenadas por lavado de activos',BLUE,16,'')
    footer(d,'Las cifras pueden revisarse judicialmente; no miden hechos del mismo año que los ROS.')
    im.save(out/'02-condenas.png')
    im,d=base('Dos cifras oficiales, una distinción importante','La UIAF publica tanto los reportes recibidos como los reportes sumados a investigaciones de oficio.')
    r=rows[-1]
    for x,n,label,color in [(55,r['ros_total'],'Reportes recibidos',BLUE),(493,m['officio_2025'],'Investigaciones de oficio',GOLD),(931,r['ros_and_officio'],'Total combinado',BLUE)]:
        d.rounded_rectangle((x,255,x+414,600),radius=22,fill=PANEL)
        txt(d,x+207,363,fmt(n),80,color,True,'mm');txt(d,x+207,455,label,24,WHITE,True,'mm');txt(d,x+207,520,'2025',22,MUTED,False,'mm')
    footer(d,'Comparar definiciones antes de comparar números: 1.080 + 6 = 1.086.')
    im.save(out/'03-definiciones.png')

if __name__=='__main__': render()
