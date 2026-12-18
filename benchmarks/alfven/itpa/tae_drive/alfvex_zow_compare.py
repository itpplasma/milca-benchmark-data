import numpy as np, alfvex, sys
d='/home/ert/proj/milca-benchmark-data/benchmarks/alfven/itpa/'
geo=alfvex.read_boozmn(d+'boozmn_itpa201.nc')
rho=2e19*1.00727647*1.66053906660e-27
h=np.array([[m,6] for m in range(5,17)],float)
e=alfvex.eigenmodes(geo,h,rho,target_hz=65.7e3,count=1,parity='single',ntheta=64,nzeta=4)
f=float(np.asarray(e.frequencies_hz)[0]); om=2*np.pi*f
phi=np.asarray(e.structures)[0]
print('f_kHz',f/1e3, 'phi shape', phi.shape)
s=np.asarray(geo.s); r=np.sqrt(s)
c0,c1,c2,c3=0.49123,0.298228,0.198739,0.521298
dens=1.44131e17*c3*np.exp(-(c2/c1)*np.tanh((r-c0)/c2))
for T in [100,400]:
    ions=alfvex.FastIons(dens,T*1e3)
    out=[]
    for sb in [3,8]:
        gp=alfvex.growth_rate(om,phi,geo,h,ions,rho,helical=0,nzeta=1,sidebands=sb)
        gm=alfvex.growth_rate(om,np.conj(phi),geo,-h,ions,rho,helical=0,nzeta=1,sidebands=sb)
        out.append((float(gp),float(gm)))
    print(T,'(m,n), (-m,-n) for sidebands 3 and 8 [1e3/s]:',[(round(a/1e3,3),round(b/1e3,3)) for a,b in out])
with open('/tmp/itae/alfvex/alfvex_tae.tab','w') as fo:
    fo.write('%.16e\n%d\n%s\n'%(f/1e3,12,' '.join(str(m) for m in range(5,17))))
    for k in range(len(s)):
        fo.write('%.10f '%s[k]+' '.join('%.9e %.9e'%(phi[k,a].real,phi[k,a].imag) for a in range(12))+'\n')
print('table written')
