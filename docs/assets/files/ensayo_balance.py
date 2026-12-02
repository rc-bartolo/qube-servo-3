"""Ensayo complementario del informe. Python con NumPy, SciPy y Matplotlib.
Ejecutar junto al DQN_pesos.mat del directorio ParaEvaluar del repositorio.
"""
from pathlib import Path
import csv
import numpy as np
from scipy.io import loadmat
from scipy.linalg import expm, solve_discrete_are
import matplotlib.pyplot as plt

out = Path(__file__).resolve().parent
P = loadmat(out / 'DQN_pesos.mat')
nominal = dict(Rm=8.4, km=.042, mr=.095, Lr=.085, mp=.024, Lp=.129,
               Dr=.0015, Dp=.0005, g=9.81)
cases = [('nominal', 1., nominal.copy())]
for key, value in nominal.items():
    for scale in [.98, 1.02]:
        cases.append((key, scale, dict(nominal, **{key: value * scale})))

def dynamics(x, u, p):
    theta, alpha, vt, va = x
    rm, km, mr, lr, mp, lp, dr, dp, g = (p[k] for k in nominal)
    sn, cs = np.sin(alpha), np.cos(alpha)
    a = mp*lr**2 + mp*lp**2*sn**2/4 + mr*lr**2/12
    b = -mp*lp*lr*cs/2
    d = mp*lp**2/3
    f = km*(u-km*vt)/rm - dr*vt - mp*lp**2*sn*cs*vt*va/2 - mp*lp*lr*sn*va**2/2
    h = -dp*va + mp*lp**2*cs*sn*vt**2/4 + mp*lp*g*sn/2
    det = a*d-b*b
    return np.array([vt, va, (d*f-b*h)/det, (a*h-b*f)/det])

def lqr_gain():
    eps = 1e-6
    a = np.column_stack([dynamics(z, 0, nominal)/eps for z in eps*np.eye(4)])
    b = dynamics(np.zeros(4), eps, nominal)[:, None]/eps
    aug = np.zeros((5,5))
    aug[:4,:4], aug[:4,4:] = a,b
    discrete = expm(.01*aug)
    a,b = discrete[:4,:4],discrete[:4,4:]
    q,r = np.diag([4.,10.,.05,.1]),np.array([[.02]])
    s = solve_discrete_are(a,b,q,r)
    return np.linalg.solve(r+b.T@s@b,b.T@s@a)

def simulate(p, gain=None):
    dt = .001
    x = np.deg2rad([4., -5., 0., 0.])
    count = 2*np.pi/2048
    prev = np.round(x[:2]/count)*count
    v = np.zeros(2)
    rows=[]
    for k in range(10001):
        pos=np.round(x[:2]/count)*count
        v=(9*v+2000*(pos-prev))/11
        prev=pos
        obs=np.r_[pos,v]
        if k%10==0:
            if gain is None:
                h1=np.maximum(0,P['W1']@obs+P['b1'].ravel())
                h2=np.maximum(0,P['W2']@h1+P['b2'].ravel())
                u=P['A'].ravel()[np.argmax(P['W3']@h2+P['b3'].ravel())]
            else:
                u=float(np.clip(-(gain@obs).item(),-8,8))
        rows.append([k*dt,*np.rad2deg(pos),u])
        if abs(pos[0])>=np.pi/2 or abs(pos[1])>=np.pi/12 or k==10000:
            break
        k1=dynamics(x,u,p)
        k2=dynamics(x+dt*k1/2,u,p)
        k3=dynamics(x+dt*k2/2,u,p)
        k4=dynamics(x+dt*k3,u,p)
        x=x+dt*(k1+2*k2+2*k3+k4)/6
    return np.asarray(rows)

def metrics(z):
    t,th,al,u=z.T
    return [t[-1], np.sqrt(np.mean(al**2)),np.mean(th[t>=t[-1]-1]),
            np.sqrt(np.mean(u[:-1]**2)), int(t[-1]>=10 and max(abs(th[-1])/90,abs(al[-1])/15)<1)]

if __name__=='__main__':
    records=[]
    traces={}
    for key, scale, p in cases:
        z=simulate(p)
        records.append(['DQN',key,scale,*metrics(z)])
        if key=='nominal': traces['DQN']=z
    gain=lqr_gain()
    traces['LQR']=simulate(nominal,gain)
    records.append(['LQR','nominal',1.,*metrics(traces['LQR'])])
    with (out/'resultados.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['politica','parametro','factor','duracion_s','rms_alpha_deg','media_theta_ultimo_s_deg','rms_u_V','completa']);w.writerows(records)
    print('K',gain,'nominal',records[0],records[-1],flush=True)
    for name,z in traces.items():
        np.savetxt(out/(name+'.csv'),z,delimiter=',',header='t_s,theta_deg,alpha_deg,Vm_V',comments='')
    fig,ax=plt.subplots(3,1,figsize=(8,6),sharex=True,layout='constrained')
    for name,z in traces.items():
        for axis,j in zip(ax,[2,1,3]):axis.plot(z[:,0],z[:,j],label=name,alpha=.83,linewidth=1)
    for axis,y in zip(ax,['Péndulo α (°)','Brazo θ (°)','Voltaje (V)']):
        axis.set_ylabel(y);axis.grid(alpha=.2)
    ax[0].legend();ax[-1].set_xlabel('Tiempo (s)')
    fig.savefig(out/'comparacion.png',dpi=150);plt.close(fig)
    fig,ax=plt.subplots(figsize=(8,4),layout='constrained')
    for offset,scale in [(-.12,.98),(.12,1.02)]:
        a=[r[4] for r in records if r[2]==scale]
        ax.scatter(np.arange(9)+offset,a,label=f'{100*(scale-1):+.0f} %')
    ax.axhline(records[0][4],ls='--',color='#444',label='Nominal')
    ax.set_xticks(range(9),list(nominal));ax.set_ylabel('RMS de α (°)');ax.grid(axis='y',alpha=.2);ax.legend()
    fig.savefig(out/'robustez.png',dpi=150);plt.close(fig)
