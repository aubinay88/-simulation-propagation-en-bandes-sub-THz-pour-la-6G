import numpy as np
from scipy.optimize import brentq
from propagation import fspl_db

PARAMS = dict(Pt_dbm=10, Gt_dbi=35, Gr_dbi=35,
              B_ghz=2.0, NF_db=10, snr_min_db=10, marge_db=3)

def bruit_dbm(B_ghz, NF_db):
    """Puissance de bruit au récepteur (dBm) : -174 dBm/Hz + 10log(B) + NF."""
    return -174 + 10*np.log10(B_ghz*1e9) + NF_db

def marge_liaison_db(f_ghz, d_km, gaz=0.0, pluie=0.0, P=PARAMS):
    """Marge de liaison (dB) : SNR obtenu - SNR minimal - marge.
    gaz et pluie : atténuations spécifiques en dB/km (déjà calculées pour f)."""
    pr = (P["Pt_dbm"] + P["Gt_dbi"] + P["Gr_dbi"]
          - fspl_db(f_ghz, d_km) - (gaz + pluie) * d_km)
    snr = pr - bruit_dbm(P["B_ghz"], P["NF_db"])
    return snr - P["snr_min_db"] - P["marge_db"]

def portee_km(f_ghz, gaz=0.0, pluie=0.0, P=PARAMS, dmin=1e-3, dmax=100.0):
    """Distance maximale (km) où la marge de liaison reste >= 0."""
    g = lambda d: marge_liaison_db(f_ghz, d, gaz, pluie, P)
    if g(dmin) < 0:
        return 0.0
    if g(dmax) > 0:
        return dmax
    return brentq(g, dmin, dmax)
