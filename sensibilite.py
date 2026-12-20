import os
import numpy as np
import matplotlib.pyplot as plt
from propagation import gaz_db_km
from bilan import portee_km, PARAMS

os.makedirs("rapport/figures", exist_ok=True)

f = np.linspace(100, 300, 201)
att = gaz_db_km(f, rho=22, T=30)          # ciel clair, saison humide

variantes = {
    "Référence":   {},
    "Pt = 20 dBm": {"Pt_dbm": 20},
    "G = 40 dBi":  {"Gt_dbi": 40, "Gr_dbi": 40},
    "B = 10 GHz":  {"B_ghz": 10},
}

plt.figure(figsize=(8, 5))
for nom, modif in variantes.items():
    P = {**PARAMS, **modif}
    r = np.array([1000 * portee_km(fi, gaz=a, P=P) for fi, a in zip(f, att)])
    plt.plot(f, r, label=nom)
    i = [np.argmin(abs(f - x)) for x in (140, 220, 300)]
    print(f"{nom:12s} | 140 GHz: {r[i[0]]:6.0f} m | 220 GHz: {r[i[1]]:6.0f} m | 300 GHz: {r[i[2]]:6.0f} m")

plt.yscale("log")
plt.xlabel("Fréquence (GHz)"); plt.ylabel("Portée (m)")
plt.legend(); plt.grid(True, which="both")
plt.savefig("rapport/figures/fig5_sensibilite.png", dpi=200)
