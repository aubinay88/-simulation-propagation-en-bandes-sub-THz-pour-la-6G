import os
import numpy as np
import matplotlib.pyplot as plt
from propagation import gaz_db_km, pluie_db_km
from bilan import portee_km

os.makedirs("rapport/figures", exist_ok=True)

f = np.linspace(100, 300, 201)
T = 28.6                                   # °C, moyenne annuelle (P.1510)

median = gaz_db_km(f, rho=14.1, T=T)       # P.836, 50 % du temps
humide = gaz_db_km(f, rho=21.7, T=T)       # P.836, dépassé 1 % du temps
R01    = pluie_db_km(f, 18.6)              # P.837, 0,1 % du temps
R001   = pluie_db_km(f, 66.2)              # P.837, 0,01 % du temps

cas = {
    "Ciel clair, humidité médiane (14,1 g/m³)":          median,
    "Ciel clair, humidité élevée (21,7 g/m³)":           humide,
    "Pluie 18,6 mm/h (99,9 %), humidité élevée":         humide + R01,
    "Pluie 66,2 mm/h (99,99 %), humidité élevée":        humide + R001,
}

plt.figure(figsize=(8, 5))
for nom, att in cas.items():
    r = np.array([1000 * portee_km(fi, gaz=a) for fi, a in zip(f, att)])
    plt.plot(f, r, label=nom)
    i = [np.argmin(abs(f - x)) for x in (140, 220, 300)]
    print(f"{nom:46s} | 140 GHz: {r[i[0]]:5.0f} m | 220 GHz: {r[i[1]]:5.0f} m | 300 GHz: {r[i[2]]:5.0f} m")
plt.yscale("log")
plt.xlabel("Fréquence (GHz)"); plt.ylabel("Portée (m)")
plt.legend(); plt.grid(True, which="both")
plt.savefig("rapport/figures/fig6_portee_ouagadougou.png", dpi=200)
