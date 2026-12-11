from pathlib import Path
import csv
import sys
import os
import json
import time
import numpy as np
from multiprocessing import Pool
from scipy.special import ndtr, logsumexp, expit, logit
from scipy.optimize import minimize
from scipy.stats import t as tdist, chi2, norm
from scipy.integrate import quad
from numpy.polynomial.hermite_e import hermegauss
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
DATA, FIG = ROOT/'design_data', ROOT/'figures'
DATA.mkdir(exist_ok=True); FIG.mkdir(exist_ok=True)

SEED = 20261201
PRIORS = (.4, .6)
INTENSITIES = np.array([(.35, .65), (.2, .8), (.05, .95)])
DESIGNS = {'full': dict(intensities=(0, 1, 2), extra=()), 'compact': dict(intensities=(1, 2), extra=()),
           'full_converted': dict(intensities=(0, 1, 2), extra=(1, 2)), 'compact_converted': dict(intensities=(1, 2), extra=(1, 2))}
GRIDS = np.array([(20., 90., 55.), (30., 100., 65.)])
ANNOUNCED_VALUES = (36., 48., 66., 78.)
MARGIN = 3
ALPHA = .025
ALPHA_RULE = .05
LEVEL_TOLERANCE = .035
LEVEL_TOLERANCE_RULE = .065
POWER_TARGET = .8
NODES = (3, 5, 5, 5)
NODES_COARSE = (2, 3, 3, 3)
NEWTON_STEPS = 8
NEWTON_TRIAL = 6
NEWTON_FIT = 8
OUTER_STEPS = 6
TRUE_NOISE_CORR = .3
TRUE_SHIFT = (-1., 1.)
TRUE_BELIEF_SD = .3
REPLICATIONS_H1 = 2000
REPLICATIONS_H2 = 2000
REPLICATIONS_PILOT = 2000
BOOTSTRAP_REPLICATIONS = 1999
BOOTSTRAP_PARTNER = 199
SAMPLE_SIZES = (300, 360, 420, 480, 540, 600)
PROCESSES = int(os.environ.get('PROCESSES', os.cpu_count() or 1))
SQ2PI = np.sqrt(2*np.pi)

SCENARIOS = {'A': dict(label='no neglect', mu_chi=0., pull=0., rule=0., fit_rule=False),
             'B': dict(label='no neglect, pull 0.10', mu_chi=0., pull=.1, rule=0., fit_rule=False),
             'C': dict(label='neglect 0.15', mu_chi=.15, pull=0., rule=0., fit_rule=False),
             'D': dict(label='neglect 0.15, pull 0.10', mu_chi=.15, pull=.1, rule=0., fit_rule=True),
             'E': dict(label='neglect 0.25, averaging rule', mu_chi=.25, pull=0., rule=0., fit_rule=True),
             'F': dict(label='neglect 0.25, dampening rule', mu_chi=.25, pull=0., rule=1., fit_rule=True),
             'G': dict(label='neglect 0.25, pull 0.10, rule weight 0.5', mu_chi=.25, pull=.1, rule=.5, fit_rule=True),
             'H': dict(label='zero mean neglect, dampening rule', mu_chi=0., pull=0., rule=1., fit_rule=False),
             'N': dict(label='neglect 0.15, noise of six points', mu_chi=.15, pull=0., rule=0., fit_rule=False, noise=6.),
             'J': dict(label='no neglect, heavy-tailed errors', mu_chi=0., pull=0., rule=0., fit_rule=False, departure='heavy tails', tails=4.),
             'K': dict(label='neglect 0.15, heavy-tailed errors', mu_chi=.15, pull=0., rule=0., fit_rule=False, departure='heavy tails', tails=4.),
             'L': dict(label='no neglect, lapses to the center of the list', mu_chi=0., pull=0., rule=0., fit_rule=False, departure='lapses', lapse=.1),
             'M': dict(label='neglect 0.15, lapses to the center of the list', mu_chi=.15, pull=0., rule=0., fit_rule=False, departure='lapses', lapse=.1),
             'P': dict(label='no neglect, smaller error in the lists with an announced value', mu_chi=0., pull=0., rule=0., fit_rule=False, departure='unequal error scales', announced_noise=2.),
             'Q': dict(label='neglect 0.15, smaller error in the lists with an announced value', mu_chi=.15, pull=0., rule=0., fit_rule=False, departure='unequal error scales', announced_noise=2.)}

NAMES = ('mu_chi', 'lsd_chi', 'mu_belief', 'lsd_belief', 'acorr', 'w_prior', 'w_evidence', 'attraction', 'attraction_announced', 'lsd_noise', 'anoise', 'mu_shift', 'lsd_shift', 'pull', 'rule')
START = np.array([.1, np.log(.1), 0., np.log(.3), 0., 1., 1., .05, .05, np.log(4.), logit(.2), 0., np.log(1.), .05, 0.])
BOUNDS = [(-.5, 1.5), (np.log(.01), np.log(1.)), (-2, 2), (np.log(.01), np.log(2.)), (-2, 2), (.2, 2.5), (.2, 2.5), (-.3, .8), (-.3, .8),
          (np.log(.5), np.log(15.)), (-5, 2.5), (-10, 10), (np.log(.05), np.log(10.)), (-.5, .9), (-.5, 1.5)]
I_CHI, I_PULL, I_RULE = NAMES.index('mu_chi'), NAMES.index('pull'), NAMES.index('rule')
FREE_H1 = np.array([i for i in range(len(NAMES)) if i != I_RULE])
FREE_NULL = np.array([i for i in range(len(NAMES)) if i not in (I_RULE, I_CHI)])
FREE_RULE = np.arange(len(NAMES))

def csv_out(name, rows):
    with (DATA/name).open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

def conditional(p, a, b): return 30+60*a*p/(a*p+b*(1-p))

def certificates(rng, prior):
    high = rng.random(prior.shape) < prior
    first = rng.random(prior.shape) < .5
    q1 = np.where(first, .7, .6); q2 = np.where(first, .6, .7)
    s1 = rng.random(prior.shape) < np.where(high, q1, 1-q1)
    s2 = rng.random(prior.shape) < np.where(high, q2, 1-q2)
    return np.where(s1, 1., -1.)*np.log(q1/(1-q1)), np.where(s2, 1., -1.)*np.log(q2/(1-q2))

def block(prior, k, llr, fmt):
    ab = INTENSITIES[k]
    return dict(lp0=logit(prior), llr=llr, ev=np.log(ab[..., 0]/ab[..., 1]), a=ab[..., 0], b=ab[..., 1], lo=GRIDS[fmt, 0], hi=GRIDS[fmt, 1], center=GRIDS[fmt, 2])

def generate(rng, n, design, window):
    spec = DESIGNS[design]
    cells = [(p, k) for p in PRIORS for k in spec['intensities']]
    single = cells+[(p, k) for p in PRIORS for k in spec['extra']]
    J = 2*len(cells); S = len(single); h = S//2; P = n//2
    def seen(l1, l2, moment): return np.where(moment == 1, l1, 0.) if window else l1+l2
    pj = np.tile(np.repeat([c[0] for c in cells], 2), (n, 1)); kj = np.tile(np.repeat([c[1] for c in cells], 2), (n, 1))
    l1, l2 = certificates(rng, pj)
    lj = seen(l1, l2, np.tile(np.tile([0, 1], len(cells)), (n, 1)))
    fj = rng.permuted(np.tile([0, 1]*(J//2), (n, 1)), axis=1)
    ps = np.tile([c[0] for c in single], (P, 1)); ks = np.tile([c[1] for c in single], (P, 1))
    l1, l2 = certificates(rng, ps)
    ls = seen(l1, l2, rng.permuted(np.tile([0, 1]*h, (P, 1)), axis=1))
    order = np.argsort(rng.permuted(np.tile([0, 1]*h, (P, 1)), axis=1), axis=1, kind='stable')
    t0, t1 = order[:, :h], order[:, h:]
    def alone(x, first, second):
        out = np.empty((n, h), dtype=x.dtype)
        out[0::2] = np.take_along_axis(x, first, 1); out[1::2] = np.take_along_axis(x, second, 1)
        return out
    fa = rng.permuted(np.tile([0, 1]*h, (n, 1)), axis=1)
    u = block(np.concatenate([pj, alone(ps, t0, t1)], 1), np.concatenate([kj, alone(ks, t0, t1)], 1), np.concatenate([lj, alone(ls, t0, t1)], 1), np.concatenate([fj, fa[:, :h]], 1))
    s = block(np.concatenate([pj, alone(ps, t1, t0)], 1), np.concatenate([kj, alone(ks, t1, t0)], 1), np.concatenate([lj, alone(ls, t1, t0)], 1), np.concatenate([fj, fa[:, h:]], 1))
    s['joint'] = np.tile(np.concatenate([np.ones(J), np.zeros(h)]), (n, 1))
    tasks = [(v, g) for v in ANNOUNCED_VALUES for g in (0, 1)]
    value = np.tile(np.repeat([t[0] for t in tasks], 2), (n, 1)); fc = np.tile(np.repeat([t[1] for t in tasks], 2), (n, 1))
    c = dict(value=value, lo=GRIDS[fc, 0], hi=GRIDS[fc, 1], center=GRIDS[fc, 2])
    return dict(n=n, J=J, h=h, u=u, s=s, c=c)

def latent(D, alpha, chi, w0, w1, pull, rule):
    u, s = D['u'], D['s']
    latu = 30+60*expit(alpha+w0*u['lp0']+w1*u['llr'])
    eta = alpha+w0*s['lp0']+w1*s['llr']
    pt = expit(eta); p1 = expit(eta+s['ev'])
    ls = 30+60*((1-rule)*(p1+chi*(pt-p1))+rule*expit(eta+(1-chi)*s['ev']))
    return latu, ls+pull*s['joint']*(30+60*pt-ls)

def censor(b, y):
    k = np.floor(y)
    b['L'] = np.where(y < b['lo'], -np.inf, np.where(y >= b['hi'], b['hi'], k))
    b['R'] = np.where(y < b['lo'], b['lo'], np.where(y >= b['hi'], np.inf, k+1))
    b['T'] = np.clip(k, b['lo'], b['hi'])

def observe(rng, D, latu, lats, z, zc, sigma, corr, shift, tails=None, lapse=0., sigma_announced=None):
    n, J = D['n'], D['J']
    eu = rng.standard_normal(latu.shape); es = rng.standard_normal(lats.shape); ec = rng.standard_normal(D['c']['value'].shape)
    cj = rng.standard_normal((n, J)); ct = rng.standard_normal((n, ec.shape[1]//2))
    eu[:, :J] = np.sqrt(corr)*cj+np.sqrt(1-corr)*eu[:, :J]; es[:, :J] = np.sqrt(corr)*cj+np.sqrt(1-corr)*es[:, :J]
    ec = np.sqrt(corr)*np.repeat(ct, 2, axis=1)+np.sqrt(1-corr)*ec
    if tails:
        def scale(shape): return np.sqrt((tails-2)/rng.chisquare(tails, shape))
        common = scale((n, J))
        eu[:, :J] *= common; es[:, :J] *= common
        eu[:, J:] *= scale(eu[:, J:].shape); es[:, J:] *= scale(es[:, J:].shape)
        ec = ec*np.repeat(scale(ct.shape), 2, axis=1)
    yu = (1-z)*latu+z*D['u']['center']+shift+sigma*eu
    ys = (1-z)*lats+z*D['s']['center']+shift+sigma*es
    yc = (1-zc)*D['c']['value']+zc*D['c']['center']+shift+(sigma if sigma_announced is None else sigma_announced)*ec
    if lapse:
        yu = np.where(rng.random(yu.shape) < lapse, D['u']['center'], yu)
        ys = np.where(rng.random(ys.shape) < lapse, D['s']['center'], ys)
        yc = np.where(rng.random(yc.shape) < lapse, D['c']['center'], yc)
    censor(D['u'], yu); censor(D['s'], ys); censor(D['c'], yc)
    return ys

def simulate_sample(rng, n, design, sc, z, sigma_e, sigma_chi, window=True, zc=None):
    D = generate(rng, n, design, window)
    alpha = rng.normal(0, TRUE_BELIEF_SD, (n, 1))
    chi = sc['mu_chi']+sigma_chi*rng.standard_normal((n, 1))
    shift = rng.normal(TRUE_SHIFT[0], TRUE_SHIFT[1], (n, 1))
    latu, lats = latent(D, alpha, chi, 1., 1., sc['pull'], sc['rule'])
    observe(rng, D, latu, lats, z, z if zc is None else zc, sigma_e, TRUE_NOISE_CORR, shift, sc.get('tails'), sc.get('lapse', 0.), sc.get('announced_noise'))
    return D

def hermite(k):
    x, w = hermegauss(k)
    return x, np.log(w/w.sum())+.5*x*x

def unpack(th):
    return th[0], np.exp(th[1]), th[2], np.exp(th[3]), np.tanh(th[4]), th[5], th[6], th[7], th[8], np.exp(th[9]), expit(th[10]), th[11], np.exp(th[12]), th[13], th[14]

def interval(m, L, R, sd):
    zr = (R-m)/sd; zl = (L-m)/sd
    flip = zl > 0
    pr = np.maximum(ndtr(np.where(flip, -zl, zr))-ndtr(np.where(flip, -zr, zl)), 1e-300)
    fr = np.exp(-.5*zr*zr)/SQ2PI; fl = np.exp(-.5*zl*zl)/SQ2PI
    A = (fl-fr)/(sd*pr)
    B = (np.where(np.isfinite(zl), zl, 0.)*fl-np.where(np.isfinite(zr), zr, 0.)*fr)/pr
    return np.log(pr), A, B

def curvature(A, B, sd): return np.maximum(A*A-B/sd**2, 0.)

def combine(w, c, lp1, A1, B1, lp2, A2, B2):
    comb = w+lp1+lp2
    top = comb.max(-1, keepdims=True)
    r = np.exp(comb-top); total = r.sum(-1, keepdims=True); r = r/total
    return top[..., 0]+np.log(total[..., 0]), (r*A1).sum(-1), (r*A2).sum(-1), (r*(B1+B2)).sum(-1), (r*c*(A1+A2)).sum(-1), r

def common_mode(m1, L1, R1, m2, L2, R2, lam, sd):
    c = np.zeros_like(m1)
    for _ in range(NEWTON_TRIAL):
        _, A1, B1 = interval(m1+lam*c, L1, R1, sd); _, A2, B2 = interval(m2+lam*c, L2, R2, sd)
        H = 1+lam*lam*(curvature(A1, B1, sd)+curvature(A2, B2, sd))
        c = c+np.clip((lam*(A1+A2)-c)/H, -2., 2.)
    return c, 1/np.sqrt(H)

def trial_grid(c0, s0, k=None):
    x, l = hermite(k or NODES[3])
    c = c0[..., None]+s0[..., None]*x
    return c, l-.5*c*c+np.log(s0)[..., None]

def selective(eta, chi, ev, joint, pull, rule):
    pt = expit(eta); p1 = expit(eta+ev); ql = expit(eta+(1-chi)*ev)
    qn = p1+chi*(pt-p1)
    us = 30+60*pt; s = 30+60*((1-rule)*qn+rule*ql)
    dpt = pt*(1-pt); dp1 = p1*(1-p1); dql = ql*(1-ql)
    keep = 1-pull*joint
    lat = s+pull*joint*(us-s)
    lat_eta = keep*60*((1-rule)*(dp1+chi*(dpt-dp1))+rule*dql)+pull*joint*60*dpt
    lat_chi = keep*60*((1-rule)*(pt-p1)-rule*ev*dql)
    return lat, lat_eta, lat_chi, joint*(us-s), keep*60*(ql-qn)

def means(th, D, g):
    mu_c, sd_c, mu_a, sd_a, rho, w0, w1, z, zc, sd_e, rho_e, mu_s, sd_s, pull, rule = unpack(th)
    root = np.sqrt(1-rho*rho)
    t, u, v = g[:, 0:1], g[:, 1:2], g[:, 2:3]
    shift = mu_s+sd_s*t; alpha = mu_a+sd_a*u; chi = mu_c+sd_c*(rho*u+root*v)
    c, bu, bs = D['c'], D['u'], D['s']
    ptu = expit(alpha+w0*bu['lp0']+w1*bu['llr'])
    lat, lat_eta, lat_chi, _, _ = selective(alpha+w0*bs['lp0']+w1*bs['llr'], chi, bs['ev'], bs['joint'], pull, rule)
    mc = (1-zc)*c['value']+zc*c['center']+shift
    mu = (1-z)*(30+60*ptu)+z*bu['center']+shift
    ms = (1-z)*lat+z*bs['center']+shift
    du = (1-z)*60*ptu*(1-ptu)*sd_a
    ds_u = (1-z)*(lat_eta*sd_a+lat_chi*sd_c*rho); ds_v = (1-z)*lat_chi*sd_c*root
    return mc, mu, ms, du, ds_u, ds_v, sd_e*np.sqrt(rho_e), sd_e*np.sqrt(1-rho_e), sd_e, sd_s

def trial_modes(th, D, g):
    mc, mu, ms, _, _, _, lam, sd, _, _ = means(th, D, g)
    J = D['J']; c, bu, bs = D['c'], D['u'], D['s']
    cj, sj = common_mode(mu[:, :J], bu['L'][:, :J], bu['R'][:, :J], ms[:, :J], bs['L'][:, :J], bs['R'][:, :J], lam, sd)
    cv, sv = common_mode(mc[:, 0::2], c['L'][:, 0::2], c['R'][:, 0::2], mc[:, 1::2], c['L'][:, 1::2], c['R'][:, 1::2], lam, sd)
    return cj, sj, cv, sv

def pair_point(m1, L1, R1, m2, L2, R2, lam, sd):
    c0, s0 = common_mode(m1, L1, R1, m2, L2, R2, lam, sd)
    c, w = trial_grid(c0, s0)
    lp1, A1, B1 = interval(m1[..., None]+lam*c, L1[..., None], R1[..., None], sd)
    lp2, A2, B2 = interval(m2[..., None]+lam*c, L2[..., None], R2[..., None], sd)
    lp, a1, a2, _, _, r = combine(w, c, lp1, A1, B1, lp2, A2, B2)
    m11 = (r*curvature(A1, B1, sd)).sum(-1)-((r*A1*A1).sum(-1)-a1*a1)
    m22 = (r*curvature(A2, B2, sd)).sum(-1)-((r*A2*A2).sum(-1)-a2*a2)
    m12 = -((r*A1*A2).sum(-1)-a1*a2)
    return lp, a1, a2, m11, m22, m12

def point(th, D, g):
    mc, mu, ms, du, ds_u, ds_v, lam, sd, sd_e, sd_s = means(th, D, g)
    J = D['J']; c, bu, bs = D['c'], D['u'], D['s']
    lpv, av1, av2, v11, v22, v12 = pair_point(mc[:, 0::2], c['L'][:, 0::2], c['R'][:, 0::2], mc[:, 1::2], c['L'][:, 1::2], c['R'][:, 1::2], lam, sd)
    lpj, a1, a2, m11, m22, m12 = pair_point(mu[:, :J], bu['L'][:, :J], bu['R'][:, :J], ms[:, :J], bs['L'][:, :J], bs['R'][:, :J], lam, sd)
    lpu, Au, Bu = interval(mu[:, J:], bu['L'][:, J:], bu['R'][:, J:], sd_e)
    lps, As, Bs = interval(ms[:, J:], bs['L'][:, J:], bs['R'][:, J:], sd_e)
    ku = curvature(Au, Bu, sd_e); ks = curvature(As, Bs, sd_e)
    val = lpv.sum(1)+lpj.sum(1)+lpu.sum(1)+lps.sum(1)-.5*(g*g).sum(1)
    uj, ua = du[:, :J], du[:, J:]; sju, sau = ds_u[:, :J], ds_u[:, J:]; sjv, sav = ds_v[:, :J], ds_v[:, J:]
    grad = np.stack([sd_s*(av1.sum(1)+av2.sum(1)+a1.sum(1)+a2.sum(1)+Au.sum(1)+As.sum(1)),
                     (a1*uj).sum(1)+(a2*sju).sum(1)+(Au*ua).sum(1)+(As*sau).sum(1), (a2*sjv).sum(1)+(As*sav).sum(1)], 1)-g
    def assemble(m11, m22, m12, v11, v22, v12):
        H = np.empty((D['n'], 3, 3))
        H[:, 0, 0] = 1+sd_s**2*((v11+v22+2*v12).sum(1)+ku.sum(1)+ks.sum(1)+(m11+m22+2*m12).sum(1))
        H[:, 0, 1] = H[:, 1, 0] = sd_s*((ku*ua).sum(1)+(ks*sau).sum(1)+(m11*uj+m22*sju+m12*(uj+sju)).sum(1))
        H[:, 0, 2] = H[:, 2, 0] = sd_s*((ks*sav).sum(1)+((m22+m12)*sjv).sum(1))
        H[:, 1, 1] = 1+(ku*ua*ua).sum(1)+(ks*sau*sau).sum(1)+(m11*uj*uj+m22*sju*sju+2*m12*uj*sju).sum(1)
        H[:, 1, 2] = H[:, 2, 1] = (ks*sau*sav).sum(1)+(m22*sju*sjv+m12*uj*sjv).sum(1)
        H[:, 2, 2] = 1+(ks*sav*sav).sum(1)+(m22*sjv*sjv).sum(1)
        return H
    H = assemble(m11, m22, m12, v11, v22, v12)
    bad = np.linalg.eigvalsh(H)[:, 0] < .5
    if bad.any(): H[bad] = assemble(np.maximum(m11, 0.), np.maximum(m22, 0.), 0.*m12, np.maximum(v11, 0.), np.maximum(v22, 0.), 0.*v12)[bad]
    return val, grad, H

def adapt(th, D, g0=None, nodes=None):
    n = D['n']
    g = np.zeros((n, 3)) if g0 is None else g0.copy()
    val, grad, H = point(th, D, g)
    for _ in range(NEWTON_STEPS):
        step = np.linalg.solve(H, grad[..., None])[..., 0]
        scale = np.ones(n)
        for _ in range(8):
            cand = g+scale[:, None]*step
            val2, grad2, H2 = point(th, D, cand)
            ok = val2 >= val-1e-9
            if ok.all(): break
            scale = np.where(ok, scale, .5*scale)
        g, val, grad, H = cand, val2, grad2, H2
        if np.abs(scale[:, None]*step).max() < 1e-7: break
    C = np.linalg.cholesky(np.linalg.inv(H))
    ka, kb, kc, kq = nodes or NODES
    (xa, la), (xb, lb), (xc, lc) = hermite(ka), hermite(kb), hermite(kc)
    t = g[:, 0, None]+C[:, 0, 0, None]*xa
    u = g[:, 1, None, None]+C[:, 1, 0, None, None]*xa[:, None]+C[:, 1, 1, None, None]*xb
    v = g[:, 2, None, None, None]+C[:, 2, 0, None, None, None]*xa[:, None, None]+C[:, 2, 1, None, None, None]*xb[:, None]+C[:, 2, 2, None, None, None]*xc
    lw = (la[:, None, None]+lb[:, None]+lc)[None]-.5*(t*t)[:, :, None, None]-.5*(u*u)[..., None]-.5*v*v+np.log(C[:, 0, 0]*C[:, 1, 1]*C[:, 2, 2])[:, None, None, None]
    cj0, sj0, cv0, sv0 = trial_modes(th, D, g)
    cj, wj = trial_grid(cj0, sj0, kq); cv, wv = trial_grid(cv0, sv0, kq)
    return dict(t=t, u=u, v=v, lw=lw, cj=cj, wj=wj, cv=cv, wv=wv), g

def objective(free, base, idx, D, G):
    th = base.copy(); th[idx] = free
    mu_c, sd_c, mu_a, sd_a, rho, w0, w1, z, zc, sd_e, rho_e, mu_s, sd_s, pull, rule = unpack(th)
    root = np.sqrt(1-rho*rho); lam = sd_e*np.sqrt(rho_e); sd = sd_e*np.sqrt(1-rho_e)
    n, J = D['n'], D['J']
    t, u, v = G['t'], G['u'], G['v']
    c, bu, bs = D['c'], D['u'], D['s']
    S1, S2, S3 = (slice(None), None), (slice(None), None, None), (slice(None), None, None, None)
    shift = mu_s+sd_s*t; alpha = mu_a+sd_a*u
    dev = rho*u[..., None]+root*v
    chi = (mu_c+sd_c*dev)[..., None]
    cv, wv, cj, wj = G['cv'], G['wv'], G['cj'], G['wj']
    mv = ((1-zc)*c['value']+zc*c['center'])[:, 0::2][S1]+shift[..., None]
    arg = mv[..., None]+lam*cv[S1]
    lp1, A1, B1 = interval(arg, c['L'][:, 0::2][S1][..., None], c['R'][:, 0::2][S1][..., None], sd)
    lp2, A2, B2 = interval(arg, c['L'][:, 1::2][S1][..., None], c['R'][:, 1::2][S1][..., None], sd)
    lpv, av1, av2, Bv, Lv, _ = combine(wv[S1], cv[S1], lp1, A1, B1, lp2, A2, B2)
    ptu = expit(alpha[..., None]+(w0*bu['lp0']+w1*bu['llr'])[S2])
    latu = 30+60*ptu
    mu = (1-z)*latu+(z*bu['center'])[S2]+shift[:, :, None, None]
    lpua, Aua, Bua = interval(mu[..., J:], bu['L'][:, J:][S2], bu['R'][:, J:][S2], sd_e)
    lpuj, Auj, Buj = interval(mu[..., :J, None]+lam*cj[S2], bu['L'][:, :J][S2][..., None], bu['R'][:, :J][S2][..., None], sd)
    lat, lat_eta, lat_chi, lat_pull, lat_rule = selective(alpha[..., None, None]+(w0*bs['lp0']+w1*bs['llr'])[S3], chi, bs['ev'][S3], bs['joint'][S3], pull, rule)
    ms = (1-z)*lat+(z*bs['center'])[S3]+shift[:, :, None, None, None]
    lpsa, Asa, Bsa = interval(ms[..., J:], bs['L'][:, J:][S3], bs['R'][:, J:][S3], sd_e)
    lpsj, Asj, Bsj = interval(ms[..., :J, None]+lam*cj[S3], bs['L'][:, :J][S3][..., None], bs['R'][:, :J][S3][..., None], sd)
    lpj, auj, asj, Bj, Lj, _ = combine(wj[S3], cj[S3], lpuj[:, :, :, None], Auj[:, :, :, None], Buj[:, :, :, None], lpsj, Asj, Bsj)
    ll = G['lw']+lpv.sum(-1)[:, :, None, None]+lpua.sum(-1)[..., None]+lpsa.sum(-1)+lpj.sum(-1)
    tot = logsumexp(ll.reshape(n, -1), axis=1)
    W = np.exp(ll-tot[:, None, None, None]); Wab = W.sum(3); Wa = Wab.sum(2)
    SS = W[..., None]*np.concatenate([asj, Asa], -1)
    SU = np.concatenate([(W[..., None]*auj).sum(3), Wab[..., None]*Aua], -1)
    SC = Wa[..., None]*(av1+av2)
    Es = SS*(1-z)*lat_eta; Eu = SU*(1-z)*60*ptu*(1-ptu)
    E = Es.sum((3, 4))+Eu.sum(3)
    Cs = (SS*(1-z)*lat_chi).sum(-1)
    T = SS.sum((2, 3, 4))+SU.sum((2, 3))+SC.sum(2)
    def P(x): return x.reshape(n, -1).sum(1)
    PB = P(W*Bj.sum(-1))+P(Wa*Bv.sum(-1)); PL = P(W*Lj.sum(-1))+P(Wa*Lv.sum(-1))
    g = np.zeros((n, len(NAMES)))
    g[:, 0] = P(Cs); g[:, 1] = sd_c*P(Cs*dev); g[:, 4] = sd_c*(1-rho*rho)*P(Cs*(u[..., None]-rho/root*v))
    g[:, 2] = P(E); g[:, 3] = sd_a*P(E*u)
    g[:, 5] = np.einsum('iabcm,im->i', Es, bs['lp0'])+np.einsum('iabm,im->i', Eu, bu['lp0'])
    g[:, 6] = np.einsum('iabcm,im->i', Es, bs['llr'])+np.einsum('iabm,im->i', Eu, bu['llr'])
    g[:, 7] = P(SS*(bs['center'][S3]-lat))+P(SU*(bu['center'][S2]-latu))
    g[:, 8] = P(SC*(c['center']-c['value'])[:, 0::2][S1])
    g[:, 9] = lam*PL+PB+P(W*Bsa.sum(-1))+P(Wab*Bua.sum(-1))
    g[:, 10] = .5*lam*(1-rho_e)*PL-.5*rho_e*PB
    g[:, 11] = P(T); g[:, 12] = sd_s*P(T*t)
    g[:, 13] = P(SS*(1-z)*lat_pull); g[:, 14] = P(SS*(1-z)*lat_rule)
    return -tot.sum(), -g[:, idx].sum(0)

def hessian(x, base, idx, D, G, h=1e-4):
    g0 = objective(x, base, idx, D, G)[1]
    H = np.empty((len(x), len(x)))
    for i in range(len(x)):
        e = np.zeros(len(x)); e[i] = h
        H[i] = (objective(x+e, base, idx, D, G)[1]-g0)/h
    return .5*(H+H.T)

def newton(x, base, idx, D, G, H, lower, upper):
    f, grad = objective(x, base, idx, D, G)
    for _ in range(NEWTON_FIT):
        free = ~(((x <= lower) & (grad > 0)) | ((x >= upper) & (grad < 0)))
        step = np.zeros(len(x))
        try: step[free] = -np.linalg.solve(H[np.ix_(free, free)], grad[free])
        except np.linalg.LinAlgError: return x, f, H, False
        decrement = -grad@step
        if not np.isfinite(decrement) or decrement < 0: return x, f, H, False
        if decrement < 1e-6: return x, f, H, True
        a = 1.
        while a > 1e-3:
            x2 = np.clip(x+a*step, lower, upper)
            f2, grad2 = objective(x2, base, idx, D, G)
            if f2 <= f-1e-4*a*decrement: break
            a *= .5
        else: return x, f, H, False
        d = x2-x; y = grad2-grad
        if y@d > 1e-10:
            Hd = H@d
            H = H-np.outer(Hd, Hd)/(d@Hd)+np.outer(y, y)/(y@d)
        x, f, grad = x2, f2, grad2
    return x, f, H, False

def fit(base, idx, D, g0=None):
    th = base.copy()
    bounds = [BOUNDS[i] for i in idx]; lower = np.array([b[0] for b in bounds]); upper = np.array([b[1] for b in bounds])
    G, g = adapt(th, D, g0, NODES_COARSE)
    th[idx] = minimize(objective, th[idx], args=(th, idx, D, G), jac=True, method='L-BFGS-B', bounds=bounds).x
    G, g = adapt(th, D, g, NODES_COARSE)
    H = hessian(th[idx], th, idx, D, G)
    for nodes, steps in ((NODES_COARSE, 2), (NODES, OUTER_STEPS)):
        G, g = adapt(th, D, g, nodes)
        for _ in range(steps):
            x, value, H, done = newton(th[idx], th, idx, D, G, H, lower, upper)
            if not done:
                res = minimize(objective, x, args=(th, idx, D, G), jac=True, method='L-BFGS-B', bounds=bounds)
                x, value = res.x, res.fun
            th[idx] = x
            G, g = adapt(th, D, g, nodes)
            f = objective(th[idx], th, idx, D, G)[0]
            if abs(f-value) < 1e-4: break
    return th, f, g

def estimate(D, fit_rule=False):
    th1, f1, g1 = fit(START.copy(), FREE_H1, D)
    base0 = th1.copy(); base0[I_CHI] = 0.
    th0, f0, _ = fit(base0, FREE_NULL, D, g1)
    out = dict(theta=th1, centers=g1, lr_h1=2*(f0-f1), lr_rule=np.nan, theta_rule=None)
    if fit_rule:
        best = None
        for r0 in (0., 1.):
            b = th1.copy(); b[I_RULE] = r0
            th3, f3, _ = fit(b, FREE_RULE, D, g1)
            if best is None or f3 < best[1]: best = (th3, f3)
        out.update(lr_rule=2*(f1-best[1]), theta_rule=best[0])
    return out

def pull_check(D):
    J, h = D['J'], D['h']
    Tu, Ts = D['u']['T'], D['s']['T']
    within = (Tu[:, :J]-Ts[:, :J]).mean(1).reshape(-1, 2).mean(1)
    across = (Tu[:, J:].sum(1)-Ts[:, J:].sum(1)).reshape(-1, 2).sum(1)/(2*h)
    diff = across-within
    tstat = diff.mean()/(diff.std(ddof=1)/np.sqrt(len(diff)))
    return float(diff.mean()), float(tstat), bool(tstat > tdist.ppf(.95, len(diff)-1))

def partner_check(D, rng):
    n, J = D['n'], D['J']; P = n//2
    bu, bs, c = D['u'], D['s'], D['c']
    res = np.concatenate([np.clip(bu['T'], 30, 90)+.5-(30+60*expit(bu['lp0']+bu['llr'])), np.clip(bs['T'], 30, 90)+.5-conditional(expit(bs['lp0']+bs['llr']), bs['a'], bs['b'])], 1).reshape(P, -1)
    cen = np.concatenate([bu['center'], bs['center']], 1).reshape(P, -1)
    y = (c['T']+.5-c['value']).reshape(P, -1); x = (c['center']-c['value']).reshape(P, -1)
    partner = np.arange(n).reshape(-1, 2)[:, ::-1].ravel()
    T1, c1 = bu['T'][:, J:].reshape(P, -1), bu['center'][:, J:].reshape(P, -1)
    T2, c2, a, b = (bs[k][partner][:, J:].reshape(P, -1) for k in ('T', 'center', 'a', 'b'))
    def stat(sel):
        r, ce = res[sel], cen[sel]
        high = ce == 65
        zh = ((r*high).sum((-1, -2))/high.sum((-1, -2))-(r*~high).sum((-1, -2))/(~high).sum((-1, -2)))/10
        sh = (y[sel]-zh[..., None, None]*x[sel]).mean((-1, -2))
        zz = zh[..., None, None]; ss = sh[..., None, None]
        ph = np.clip(((T1[sel]+.5-zz*c1[sel]-ss)/(1-zz)-30)/60, .005, .995)
        return ((T2[sel]+.5-zz*c2[sel]-ss)/(1-zz)-conditional(ph, a[sel], b[sel])).mean((-1, -2)), zh
    est, zh = stat(np.arange(P)[None])
    boot, _ = stat(rng.integers(0, P, (BOOTSTRAP_PARTNER, P)))
    ratio = float(est[0]/boot.std(ddof=1))
    return float(est[0]), ratio, bool(ratio > norm.ppf(1-ALPHA)), float(zh[0])

def replicate_h1(arg):
    seed, n, design, key, z, sigma_e, sigma_chi = arg
    sc = SCENARIOS[key]
    rng = np.random.default_rng(seed)
    start = time.time()
    D = simulate_sample(rng, n, design, sc, z, sigma_e, sigma_chi)
    est = estimate(D, sc['fit_rule'])
    th = est['theta']; thr = est['theta_rule'] if sc['fit_rule'] else np.full(len(NAMES), np.nan)
    gap, gap_t, gap_rej = pull_check(D); partner, partner_t, partner_rej, zf = partner_check(D, rng)
    return dict(mu_chi=th[0], sd_chi=np.exp(th[1]), sd_belief=np.exp(th[3]), attraction=th[7], attraction_announced=th[8], noise=np.exp(th[9]), noise_correlation=expit(th[10]), mu_shift=th[11], pull=th[I_PULL], lr_h1=est['lr_h1'],
                rule=thr[I_RULE], lr_rule=est['lr_rule'], mu_chi_rule=thr[0], pull_rule=thr[I_PULL], gap_difference=gap, gap_t=gap_t, gap_rejection=int(gap_rej),
                partner_statistic=partner, partner_t=partner_t, partner_rejection=int(partner_rej), partner_attraction=zf, seconds=time.time()-start)

def run_pool(function, args, chunksize=1, label=''):
    out = []
    start = time.time()
    with Pool(PROCESSES) as pool:
        for i, o in enumerate(pool.imap(function, args, chunksize=chunksize), 1):
            out.append(o)
            if label and (i % max(1, len(args)//10) == 0 or i == len(args)): print(f'{label}: {i}/{len(args)} after {time.time()-start:.0f} s', flush=True)
    return out

def scenario_h1(key, n, design, reps, seed, z=.1, sigma_chi=.15):
    seeds = np.random.SeedSequence(seed).spawn(reps)
    out = run_pool(replicate_h1, [(sq, n, design, key, z, SCENARIOS[key].get('noise', 4.), sigma_chi) for sq in seeds], label=f'H1 {design} {key}')
    csv_out(f'replications_H1_{design}_{key}.csv', [dict(replication=i, **{k: (v if isinstance(v, int) else round(float(v), 6)) for k, v in o.items()}) for i, o in enumerate(out)])
    return summarize_h1(key, design, read_replications(design, key), n)

def rate(x):
    p = float(np.mean(x)); se = np.sqrt(p*(1-p)/len(x))
    return round(p, 4), round(max(0, p-1.96*se), 4), round(min(1, p+1.96*se), 4)

def column(out, k): return np.array([o[k] for o in out], float)

def one_sided_threshold(estimate, lr, alpha):
    share = np.mean(estimate > 0)
    return float(np.quantile(lr[estimate > 0], 1-alpha/share)) if share > alpha else 0.

def summarize_h1(key, design, out, n=100, c_h1=chi2.ppf(1-2*ALPHA, 1), c_rule=chi2.ppf(1-2*ALPHA_RULE, 1), c_partner=norm.ppf(1-ALPHA)):
    sc = SCENARIOS[key]
    est = column(out, 'mu_chi'); rej = (est > 0) & (column(out, 'lr_h1') > c_h1)
    p, lo, hi = rate(rej)
    pp, plo, phi = rate(column(out, 'partner_t') > c_partner if 'partner_t' in out[0] else column(out, 'partner_rejection'))
    row = dict(scenario=key, label=sc['label'], design=design, subjects_S=n, replications=len(out), true_neglect=sc['mu_chi'], true_pull=sc['pull'], true_rule=sc['rule'], true_noise=sc.get('noise', 4.),
               h1_threshold=round(float(c_h1), 4), h1_rejection=p, h1_lower=lo, h1_upper=hi,
               mean_neglect=round(float(est.mean()), 4), rmse_neglect=round(float(np.sqrt(((est-sc['mu_chi'])**2).mean())), 4),
               mean_sd_neglect=round(float(column(out, 'sd_chi').mean()), 4), mean_sd_belief=round(float(column(out, 'sd_belief').mean()), 4),
               mean_pull=round(float(column(out, 'pull').mean()), 4), sd_pull=round(float(column(out, 'pull').std()), 4),
               mean_attraction=round(float(column(out, 'attraction').mean()), 4), mean_attraction_announced=round(float(column(out, 'attraction_announced').mean()), 4),
               mean_noise=round(float(column(out, 'noise').mean()), 4), mean_noise_correlation=round(float(column(out, 'noise_correlation').mean()), 4), mean_shift=round(float(column(out, 'mu_shift').mean()), 4),
               gap_difference=round(float(column(out, 'gap_difference').mean()), 3), gap_rejection=rate(column(out, 'gap_rejection'))[0],
               partner_statistic=round(float(column(out, 'partner_statistic').mean()), 3), partner_threshold=round(float(c_partner), 4), partner_rejection=pp, partner_lower=plo, partner_upper=phi,
               mean_seconds=round(float(column(out, 'seconds').mean()), 2))
    if sc['fit_rule']:
        rule = column(out, 'rule'); rej3 = (rule > 0) & (column(out, 'lr_rule') > c_rule)
        p3, lo3, hi3 = rate(rej3); pj, loj, hij = rate(rej3 & rej)
        row.update(rule_threshold=round(float(c_rule), 4), rule_rejection=p3, rule_lower=lo3, rule_upper=hi3, rule_rejection_after_h1=pj, rule_after_h1_lower=loj, rule_after_h1_upper=hij,
                   mean_rule=round(float(rule.mean()), 4), sd_rule=round(float(rule.std()), 4), mean_neglect_rule_fit=round(float(column(out, 'mu_chi_rule').mean()), 4),
                   mean_pull_rule_fit=round(float(column(out, 'pull_rule').mean()), 4))
    if sc.get('departure'): row.update(departure=sc['departure'], tails=sc.get('tails', ''), lapse=sc.get('lapse', ''), announced_noise=sc.get('announced_noise', ''))
    return row

def read_replications(design, key):
    f = DATA/f'replications_H1_{design}_{key}.csv'
    if not f.exists(): return None
    return [{k: (float(v) if v not in ('', 'nan') else np.nan) for k, v in r.items()} for r in csv.DictReader(f.open())]

def calibrate(design):
    null = read_replications(design, 'A')
    if null is None: return None
    c_null = one_sided_threshold(column(null, 'mu_chi'), column(null, 'lr_h1'), ALPHA)
    c_h1 = c_null; source = 'scenario A'
    damp = read_replications(design, 'H')
    if damp is not None:
        upper = rate((column(damp, 'mu_chi') > 0) & (column(damp, 'lr_h1') > c_null))[2]
        if upper > LEVEL_TOLERANCE:
            c_h1 = max(c_null, one_sided_threshold(column(damp, 'mu_chi'), column(damp, 'lr_h1'), ALPHA)); source = 'less favorable of scenarios A and H'
    lin = read_replications(design, 'E')
    c_rule = one_sided_threshold(column(lin, 'rule'), column(lin, 'lr_rule'), ALPHA_RULE) if lin is not None else float(chi2.ppf(1-2*ALPHA_RULE, 1))
    source_rule = 'scenario E' if lin is not None else 'chi-square approximation'
    pulled = read_replications(design, 'D')
    if lin is not None and pulled is not None:
        upper = rate((column(pulled, 'rule') > 0) & (column(pulled, 'lr_rule') > c_rule))[2]
        if upper > LEVEL_TOLERANCE_RULE:
            c_rule = max(c_rule, one_sided_threshold(column(pulled, 'rule'), column(pulled, 'lr_rule'), ALPHA_RULE)); source_rule = 'less favorable of scenarios E and D'
    c_partner = float(norm.ppf(1-ALPHA)); source_partner = 'normal approximation'
    if 'partner_t' in null[0]:
        c_partner = float(np.quantile(column(null, 'partner_t'), 1-ALPHA)); source_partner = 'scenario A'
        if damp is not None and 'partner_t' in damp[0] and rate(column(damp, 'partner_t') > c_partner)[2] > LEVEL_TOLERANCE:
            c_partner = max(c_partner, float(np.quantile(column(damp, 'partner_t'), 1-ALPHA))); source_partner = 'less favorable of scenarios A and H'
    rows = []; departures = []
    for key in SCENARIOS:
        out = read_replications(design, key)
        if out is not None: (departures if SCENARIOS[key].get('departure') else rows).append(summarize_h1(key, design, out, 100, c_h1, c_rule, c_partner))
    fields = list(dict.fromkeys(k for r in rows for k in r))
    csv_out(f'calibrated_H1_{design}.csv', [{k: r.get(k, '') for k in fields} for r in rows])
    if departures: csv_out(f'departures_H1_{design}.csv', departures)
    return c_h1, c_rule, rows, (source, source_rule, source_partner), departures

def subset(D, idx):
    return dict(n=len(idx), J=D['J'], h=D['h'], **{k: {f: a[idx] for f, a in D[k].items()} for k in ('u', 's', 'c')})

BOOT = {}

def init_boot(D, g):
    BOOT.update(D=D, g=g)

def replicate_boot(arg):
    seed, theta = arg
    rng = np.random.default_rng(seed)
    pairs = np.arange(BOOT['D']['n']).reshape(-1, 2)
    idx = pairs[rng.integers(0, len(pairs), len(pairs))].ravel()
    return fit(theta, FREE_H1, subset(BOOT['D'], idx), BOOT['g'][idx])[0][I_CHI]

def pair_bootstrap(n, design, key, seed, z=.1, sigma_e=4., sigma_chi=.15):
    D = simulate_sample(np.random.default_rng(seed), n, design, SCENARIOS[key], z, sigma_e, sigma_chi)
    est = estimate(D); theta = est['theta']
    seeds = np.random.SeedSequence(seed+1).spawn(BOOTSTRAP_REPLICATIONS)
    start = time.time()
    with Pool(PROCESSES, initializer=init_boot, initargs=(D, est['centers'])) as pool: draws = np.array(pool.map(replicate_boot, [(sq, theta) for sq in seeds], chunksize=1))
    return dict(scenario=key, design=design, point_estimate=round(float(theta[0]), 4), lr_h1=round(float(est['lr_h1']), 3), bootstrap_replications=BOOTSTRAP_REPLICATIONS,
                sd_bootstrap=round(float(draws.std(ddof=1)), 4), basic_lower_bound=round(float(np.quantile(2*theta[0]-draws, ALPHA)), 4),
                percentile_lower_bound=round(float(np.quantile(draws, ALPHA)), 4), seconds=round(time.time()-start, 1))

def statistic_h2(rng, n, delta, z, sigma_e, sigma_chi, mu_chi, sigma_pair, protocol_r, design):
    D = generate(rng, n, design, False)
    alpha = rng.normal(0, TRUE_BELIEF_SD, (n, 1)); chi = mu_chi+sigma_chi*rng.standard_normal((n, 1))
    latu, lats = latent(D, alpha, chi, 1., 1., 0., 0.)
    shift = rng.normal(TRUE_SHIFT[0], TRUE_SHIFT[1], (n, 1))+np.repeat(rng.normal(0, sigma_pair, n//2), 2)[:, None]
    ys = observe(rng, D, latu, lats+(delta if protocol_r else 0.)*D['s']['joint'], z, z, sigma_e, TRUE_NOISE_CORR, shift)
    J = D['J']; s = D['s']
    return (np.clip(np.floor(ys[:, :J]), 30, 90)-conditional(expit(s['lp0']+s['llr']), s['a'], s['b'])[:, :J]).mean(1)

def replicate_h2(arg):
    seed, delta, N, z, sigma_e, sigma_chi, mu_chi, sigma_pair, design = arg
    rng = np.random.default_rng(seed)
    n_arm = N//3; n_pairs = n_arm//2; n_sessions = N//30
    yF = statistic_h2(rng, n_arm, delta, z, sigma_e, sigma_chi, mu_chi, sigma_pair, False, design)
    yR = statistic_h2(rng, n_arm, delta, z, sigma_e, sigma_chi, mu_chi, sigma_pair, True, design)
    dF = yF.reshape(-1, 2).mean(1); dR = yR.reshape(-1, 2).mean(1)
    sess = np.tile(np.arange(n_sessions), n_pairs//n_sessions+1)[:n_pairs]
    eff = rng.normal(0, 1, n_sessions)
    y = np.concatenate([dF+eff[sess], dR+eff[sess]])
    X = np.column_stack([np.concatenate([np.zeros(n_pairs), np.ones(n_pairs)])]+[np.concatenate([sess == j, sess == j]).astype(float) for j in range(n_sessions)])
    beta = np.linalg.lstsq(X, y, rcond=None)[0]
    resid = y-X@beta; df = len(y)-X.shape[1]
    se = np.sqrt(resid@resid/df*np.linalg.inv(X.T@X)[0, 0])
    crit = tdist.ppf(1-ALPHA, df)
    yy = np.concatenate([yF, yR]).reshape(-1, 2)
    return bool(((beta[0]+MARGIN)/se > crit) and ((MARGIN-beta[0])/se > crit)), float(yy.std(ddof=1)), float(np.corrcoef(yy[:, 0], yy[:, 1])[0, 1])

def scenario_h2(delta, N, reps, seed, design, z=.1, sigma_e=4., sigma_chi=.15, mu_chi=.15, sigma_pair=2.):
    seeds = np.random.SeedSequence(seed).spawn(reps)
    out = run_pool(replicate_h2, [(sq, delta, N, z, sigma_e, sigma_chi, mu_chi, sigma_pair, design) for sq in seeds], chunksize=20)
    p, lo, hi = rate([o[0] for o in out])
    return dict(true_difference=delta, N=N, subjects_per_protocol=N//3, replications=reps, power=p, mc_lower=lo, mc_upper=hi,
                implied_individual_sd=round(float(np.mean([o[1] for o in out])), 3), implied_pair_correlation=round(float(np.mean([o[2] for o in out])), 3))

def analytic_tost_power(sd, n, icc=.2, delta=0.):
    df = n-2; se = sd*np.sqrt(2*(1+icc)/n); crit = tdist.ppf(1-ALPHA, df)
    def f(v):
        half = crit*np.sqrt(v/df)
        return max(0., norm.cdf((MARGIN-delta)/se-half)-norm.cdf((-MARGIN-delta)/se+half))*chi2.pdf(v, df)
    return quad(f, chi2.ppf(1e-10, df), chi2.ppf(1-1e-10, df), epsabs=1e-9)[0]

def pilot_rule(reps, seed, design, z=.1, sigma_e=4., sigma_chi=.15, mu_chi=.15, sigma_pair=2.):
    rng = np.random.default_rng(seed)
    true_sd = np.concatenate([statistic_h2(rng, 2000, 0., z, sigma_e, sigma_chi, mu_chi, sigma_pair, False, design) for _ in range(3)]).std(ddof=1)
    choices = []; powers = []
    for _ in range(reps):
        pilot = np.concatenate([statistic_h2(rng, 12, 0., z, sigma_e, sigma_chi, mu_chi, sigma_pair, k == 2, design) for k in range(3)])
        N = next((c for c in SAMPLE_SIZES if analytic_tost_power(pilot.std(ddof=1), c//3) >= POWER_TARGET), 0)
        choices.append(N); powers.append(analytic_tost_power(true_sd, (N or SAMPLE_SIZES[-1])//3))
    choices = np.array(choices); powers = np.array(powers)
    rows = [dict(chosen_N=int(c), frequency=round(float((choices == c).mean()), 4), mean_realized_power=round(float(powers[choices == c].mean()) if (choices == c).any() else 0., 4)) for c in list(SAMPLE_SIZES)+[0]]
    return dict(design=design, true_sd=round(float(true_sd), 3), replications=reps, rule=rows, mean_realized_power=round(float(powers.mean()), 4))

def criteria(design):
    outcomes = []
    def add(text, value, threshold, direction):
        outcomes.append(dict(criterion=text, value=value, threshold=threshold, direction=direction, passed=bool(value <= threshold if direction == 'maximum' else value >= threshold)))
    cal = calibrate(design)
    if cal is not None:
        c_h1, c_rule, rows, sources, departures = cal
        print(f"H1 threshold {c_h1:.3f} calibrated on {sources[0]}")
        print(f"rule threshold {c_rule:.3f} calibrated on {sources[1]}")
        print(f"threshold of the comparison between partners {rows[0]['partner_threshold']:.3f} calibrated on {sources[2]}")
        for r in rows:
            if r['true_neglect'] == 0.: add(f"H1 level at threshold {c_h1:.3f}, scenario {r['scenario']} ({r['label']})", r['h1_upper'], LEVEL_TOLERANCE, 'maximum')
            if abs(r['true_neglect']-.15) < 1e-9: add(f"H1 power at 0.15 at threshold {c_h1:.3f}, scenario {r['scenario']} ({r['label']})", r['h1_lower'], POWER_TARGET, 'minimum')
            if r.get('rule_rejection', '') != '' and r['true_rule'] == 0.: add(f"rule test level at threshold {c_rule:.3f}, scenario {r['scenario']} ({r['label']})", r['rule_upper'], LEVEL_TOLERANCE_RULE, 'maximum')
            if r.get('rule_rejection', '') != '' and r['true_rule'] == 1.: add(f"rule test power after H1, scenario {r['scenario']} ({r['label']})", r['rule_after_h1_lower'], POWER_TARGET, 'minimum')
            if r['true_neglect'] == 0.: add(f"comparison between partners, level, scenario {r['scenario']} ({r['label']})", r['partner_upper'], LEVEL_TOLERANCE, 'maximum')
    f = DATA/f'simulation_H2_{design}.csv'
    if f.exists():
        h2 = list(csv.DictReader(f.open()))
        for sc in sorted(set(r['scenario'] for r in h2)):
            for N in SAMPLE_SIZES:
                r0 = [r for r in h2 if r['scenario'] == sc and int(r['N']) == N and float(r['true_difference']) == 0.]
                r1 = [r for r in h2 if r['scenario'] == sc and int(r['N']) == N and float(r['true_difference']) == 1.]
                if r0 and r1:
                    a0, a1 = float(r0[0]['mc_lower']), float(r1[0]['mc_lower'])
                    add(f"H2 {sc}, N={N}: zero {a0:.3f} and one point {a1:.3f}", round(min(a0/POWER_TARGET, a1/.6), 4), 1., 'minimum')
    if outcomes: csv_out(f'criteria_{design}.csv', outcomes)
    for e in outcomes: print(('PASSED ' if e['passed'] else 'NOT PASSED ')+e['criterion'])
    power = [e for e in outcomes if e['criterion'].startswith('rule test power')]; level = [e for e in outcomes if e['criterion'].startswith('rule test level')]
    if power: print('Status of the third hypothesis: '+('preregistered hypothesis' if all(e['passed'] for e in power+level) else 'estimate reported with its confidence interval'))
    if cal is not None:
        for r in departures: print(f"departure from the model, scenario {r['scenario']} ({r['label']}): H1 rejection {r['h1_rejection']:.4f} [{r['h1_lower']:.4f}, {r['h1_upper']:.4f}], mean estimate {r['mean_neglect']:.4f}, comparison between partners {r['partner_rejection']:.4f}")

def figure(design):
    cal = calibrate(design)
    if cal is None: return
    c_h1, c_rule, rows, _, _ = cal
    plain = [summarize_h1(r['scenario'], design, read_replications(design, r['scenario'])) for r in rows]
    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    x = np.arange(len(rows)); w = .38
    ax[0].bar(x-w/2, [r['h1_rejection'] for r in plain], w, color='#b8b8b8', label='asymptotic threshold')
    ax[0].bar(x+w/2, [r['h1_rejection'] for r in rows], w, color='#3a3a3a', label='calibrated threshold')
    ax[0].axhline(ALPHA, color='k', lw=.8, ls='--'); ax[0].axhline(POWER_TARGET, color='k', lw=.8, ls=':')
    ax[0].set_xticks(x); ax[0].set_xticklabels([r['scenario'] for r in rows])
    ax[0].set_ylabel('rejection rate of the first hypothesis'); ax[0].set_ylim(0, 1.05); ax[0].legend(fontsize=8, ncol=2, loc='lower center', bbox_to_anchor=(.5, 1.))
    rr = [r for r in rows if r.get('rule_rejection', '') != '']
    xr = np.arange(len(rr))
    ax[1].bar(xr, [r['rule_rejection_after_h1'] for r in rr], .6, color='#6f6f6f')
    ax[1].axhline(ALPHA_RULE, color='k', lw=.8, ls='--'); ax[1].axhline(POWER_TARGET, color='k', lw=.8, ls=':')
    ax[1].set_xticks(xr); ax[1].set_xticklabels([r['scenario'] for r in rr])
    ax[1].set_ylabel('rejection rate of the averaging rule\nafter the first hypothesis'); ax[1].set_ylim(0, 1.05)
    fig.text(.5, .01, 'Simulation of the analysis procedure. No experimental data.', ha='center', fontsize=8)
    fig.tight_layout(rect=(0, .03, 1, 1)); fig.savefig(FIG/f'simulation_{design}.png', dpi=160); plt.close(fig)

def check():
    rng = np.random.default_rng(SEED)
    D = simulate_sample(rng, 20, 'full', SCENARIOS['G'], .1, 4., .15)
    th = START.copy(); th[I_RULE] = .4; th[I_PULL] = .08; th[11] = -.5; th[4] = .3; th[10] = -.6
    G, g = adapt(th, D)
    f, grad = objective(th, th, FREE_RULE, D, G)
    num = np.zeros(len(th))
    for i in range(len(th)):
        e = np.zeros(len(th)); e[i] = 1e-5
        num[i] = (objective(th+e, th, FREE_RULE, D, G)[0]-objective(th-e, th, FREE_RULE, D, G)[0])/2e-5
    print('lists per participant:', {k: D[k]['lo'].shape[1] for k in ('u', 's', 'c')})
    print(f'largest relative error of the analytic gradient: {np.max(np.abs(grad-num)/(np.abs(num)+1e-6)):.2e}')
    for nodes in (NODES_COARSE, NODES, (5, 5, 5, 7), (7, 7, 7, 9), (11, 11, 11, 15)):
        G, _ = adapt(th, D, g, nodes)
        print(f'log-likelihood with {nodes} adaptive nodes: {-objective(th, th, FREE_RULE, D, G)[0]:.6f}')

if __name__ == '__main__':
    part = sys.argv[1] if len(sys.argv) > 1 else 'all'
    reps = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2] != '-' else None
    keys = list(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3] != '-' else list(SCENARIOS)
    design = sys.argv[4] if len(sys.argv) > 4 else 'full'
    offset = 1000*list(DESIGNS).index(design)
    if part == 'check':
        check()
    if part in ('h1', 'all'):
        for key in keys:
            row = scenario_h1(key, 100, design, reps or REPLICATIONS_H1, SEED+offset+ord(key))
            csv_out(f'simulation_H1_{design}_{key}.csv', [row]); print(json.dumps(row, indent=1), flush=True)
    if part == 'summary':
        for key in keys:
            out = read_replications(design, key)
            if out is not None: csv_out(f'simulation_H1_{design}_{key}.csv', [summarize_h1(key, design, out, 100)])
    if part in ('boot', 'all'):
        if reps: BOOTSTRAP_REPLICATIONS = reps
        b = pair_bootstrap(100, design, 'C', SEED+offset+9)
        csv_out(f'bootstrap_H1_{design}.csv', [b]); print(json.dumps(b, indent=1), flush=True)
    if part in ('h2', 'all'):
        rows = []
        for name, se, sdp in (('baseline', 4., 2.), ('high dispersion', 6., 3.)):
            for delta in (0., 1.):
                for N in SAMPLE_SIZES:
                    r = scenario_h2(delta, N, reps or REPLICATIONS_H2, SEED+offset+100+int(10*delta)+N+int(se), design, sigma_e=se, sigma_pair=sdp)
                    rows.append(dict(scenario=name, sigma_noise=se, sigma_pair=sdp, **r))
        csv_out(f'simulation_H2_{design}.csv', rows); print(json.dumps(rows, indent=1), flush=True)
        pilot = pilot_rule(reps or REPLICATIONS_PILOT, SEED+offset+200, design)
        with (DATA/f'simulation_pilot_{design}.json').open('w') as f: json.dump(pilot, f, indent=1)
        print(json.dumps(pilot, indent=1), flush=True)
    if part in ('figure', 'all'):
        figure(design)
    if part in ('criteria', 'all'):
        criteria(design)
