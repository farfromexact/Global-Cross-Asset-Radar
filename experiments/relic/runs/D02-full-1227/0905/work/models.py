from math import *
from scipy.special import ndtr
from scipy.optimize import brentq
def b(f,k,t,v,r,cp):
    a=v*sqrt(t/365); d=log(f/k)/a+a/2
    return exp(-r*t/365)*cp*(f*ndtr(cp*d)-k*ndtr(cp*(d-a)))
def model(nm,f,k1,k2,days,v,v2,r=.0435):
    s=1 if k1<k2 else -1
    h=f/1000
    def value(x=f,t=days,dv=0):return b(x,k1,t,v+dv,r,s)-b(x,k2,t,v2+dv,r,s)
    print(nm,'price/delta/gamma/theta/vega',*[round(i,6) for i in [value(),(value(f+h)-value(f-h))/2/h,(value(f+h)-2*value()+value(f-h))/h/h,value(t=days-1)-value(),value(dv=.01)-value()]])
    print('leg deltas',[(b(f+h,k,days,u,r,s)-b(f-h,k,days,u,r,s))/2/h for k,u in [(k1,v),(k2,v2)]])
    print('marks',[(x,round(value(x),3),round(value(x,days*.5),3)) for x in ([5700,5800,5900,5950,6000,6100] if nm.startswith('MO') else [87,88,89,90,92,94,96] if nm.startswith('BR') else [94,98,100,102,106,110] if nm.startswith('AI') else [3600,3708,3800,4000,4200])])
def iv(k,price):
    return brentq(lambda v:b(5911.92,k,21,v,.015,-1)-price,.01,1)
v=iv(5900,165.4);w=iv(5600,70.2);print(v,w)
model('MO_eod',5911.92,5900,5600,21,v,w,.015)
model('MO_reopen',5911.92,5900,5600,18,v,w,.015)
for sig in [.33,.3679,.44]:model('BR'+str(sig),88.22,90,100,14,sig,sig+.02)
for sig in [.5,.6,.7]:model('AI'+str(sig),100*1.56839876/1.55,100,100*1.75/1.55,28,sig,sig)
for sig in [.21,.2559,.30]:model('GC'+str(sig),3708.6,3800,4250,119,sig,sig)
model('UST',105.71875,105,101,45,.11,.11)
