"""Colour-vision-deficiency approximation (Machado et al. 2009, severity 1.0, linear RGB). An approximation, not a user test."""
from rel_common import *
from r2lib import dE, rgb
M = {'deuteranopia': [[0.367322,0.860646,-0.227968],[0.280085,0.672501,0.047413],[-0.011820,0.042940,0.968881]],
     'protanopia':   [[0.152286,1.052583,-0.204868],[0.114503,0.786281,0.099216],[-0.003882,-0.048116,1.051998]],
     'tritanopia':   [[1.255528,-0.076749,-0.178779],[-0.078411,0.930809,0.147602],[0.004733,0.691367,0.303900]]}
def _lin(v): v/=255; return v/12.92 if v<=0.04045 else ((v+0.055)/1.055)**2.4
def _enc(v): v=max(0,min(1,v)); v = 12.92*v if v<=0.0031308 else 1.055*v**(1/2.4)-0.055; return round(v*255)
def sim(h, kind):
    l=[_lin(c) for c in rgb(h)]; m=M[kind]
    return '#%02X%02X%02X' % tuple(_enc(sum(m[i][j]*l[j] for j in range(3))) for i in range(3))
def dE_cvd(a, b, kind): return dE(sim(a,kind), sim(b,kind))
if __name__=='__main__':
    P={k:PCOL[k] for k in PCOL}
    for n,c in (('olive','#68760F'),('amber','#B45309'),('ochre','#8A6A00')):
        print(n)
        for kind in ('deuteranopia','protanopia'):
            print(' ',kind,{o:round(dE_cvd(c,P[o],kind)) for o in ('people','accord','connect','procurement')},'warn-icon',round(dE_cvd(c,STATUS['warning']['c'],kind)),'warn-text',round(dE_cvd(c,STATUS['warning']['tx'],kind)),'success',round(dE_cvd(c,STATUS['success']['c'],kind)),'error',round(dE_cvd(c,STATUS['error']['c'],kind)))
        print('  normal',{o:round(dE(c,P[o])) for o in ('people','accord','connect','procurement')},'hue',{o:round(hdist(c,P[o])) for o in ('people','accord','connect','procurement')})
