import json,sys,re
from PIL import Image
import numpy as np
OUT=sys.argv[1]; jobs=json.load(open(OUT+'/jobs.json'))
def lin(c):
    c=c/255.0; return np.where(c<=.03928,c/12.92,((c+.055)/1.055)**2.4)
def lum(rgb): return .2126*lin(rgb[...,0])+.7152*lin(rgb[...,1])+.0722*lin(rgb[...,2])
def parse(c):
    m=re.findall(r'[\d.]+',c); v=[float(x) for x in m]; return v[:3], (v[3] if len(v)>3 else 1.0)
worst={}; n=0
for j in jobs:
    im=np.asarray(Image.open(j['file']).convert('RGB')).astype(float)
    for e in j['els']:
        tc,ta=parse(e['c']); bgc,bga=parse(e['bg'])
        if bga>.5: continue   # element paints its own opaque background (buttons): measured analytically elsewhere
        x0,y0=max(0,int(e['x'])),max(0,int(e['y'])); x1,y1=min(im.shape[1],int(e['x']+e['w'])+1),min(im.shape[0],int(e['y']+e['h'])+1)
        if x1-x0<2 or y1-y0<2: continue
        reg=im[y0:y1,x0:x1]; L=lum(reg).ravel(); lb=np.percentile(L,99.5)   # brightest 0.5% behind the text
        # blend text colour over that bright pixel if it has alpha
        idx=np.argmin(abs(L-lb)); bgpix=reg.reshape(-1,3)[idx]
        tcol=np.array(tc)*ta+bgpix*(1-ta)
        lt=float(lum(tcol)); lbv=float(lb)
        cr=(max(lt,lbv)+.05)/(min(lt,lbv)+.05)
        large=(e['fs']>=24 or (e['fs']>=18.66 and int(e['fw'])>=700))
        need=3.0 if large else 4.5
        key=(e['n'],e['t'])
        if key not in worst or cr<worst[key][0]: worst[key]=(cr,need,j['state'],e['fs'])
        n+=1
bad=[(k,v) for k,v in worst.items() if v[0]<v[1]]
print(f'{n} element samples over {len(jobs)} states ({len(worst)} distinct text elements)')
allmin=min(v[0] for v in worst.values()); print('lowest measured contrast: %.2f'%allmin)
for k,v in sorted(worst.items(), key=lambda kv: kv[1][0]-kv[1][1])[:10]: print('  %.2f (need %.1f) %s | %s | %dpx'%(v[0],v[1],k[1][:26],v[2],v[3]))
print('FAILURES:',len(bad))
for k,v in bad: print('  FAIL %.2f<%.1f %s %s'%(v[0],v[1],k[1][:30],v[2]))
