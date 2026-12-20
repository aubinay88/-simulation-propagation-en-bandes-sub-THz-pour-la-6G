import numpy as np
import itur

def _val(x):
    """Retire les unités astropy si présentes."""
    return np.asarray(getattr(x, "value", x), dtype=float)

def fspl_db(f_ghz, d_km):
    """Affaiblissement en espace libre (dB)."""
    return 92.45 + 20*np.log10(f_ghz) + 20*np.log10(d_km)

def gaz_db_km(f_ghz, p=1013.25, rho=7.5, T=15):
    """Atténuation spécifique des gaz, P.676 (dB/km).
    p en hPa, rho (vapeur d'eau) en g/m3, T en °C (converti en K ici)."""
    f = np.asarray(f_ghz, dtype=float)
    TK = T + 273.15
    return (_val(itur.models.itu676.gamma0_exact(f, p, rho, TK))
            + _val(itur.models.itu676.gammaw_exact(f, p, rho, TK)))

def pluie_db_km(f_ghz, R_mmh, elev=0, pol=0):
    """Atténuation spécifique de la pluie, P.838 (dB/km).
    pol : 0 = horizontale, 90 = verticale.
    Calculée point par point (itur ne vectorise pas bien les coefficients)."""
    f = np.atleast_1d(np.asarray(f_ghz, dtype=float))
    out = np.array([
        float(_val(itur.models.itu838.rain_specific_attenuation(
            R_mmh, float(fi), elev, pol)))
        for fi in f
    ])
    return out if np.ndim(f_ghz) else out[0]
