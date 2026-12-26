"""Portée en fonction de l'intensité de pluie et de la densité de vapeur d'eau (Ouagadougou)."""
import os
import numpy as np
import matplotlib.pyplot as plt
from propagation import gaz_db_km, pluie_db_km
from bilan import portee_km

os.makedirs("rapport/figures", exist_ok=True)
T = 28.6                       # °C, moyenne annuelle (P.1510)
FREQS = ((140, "tab:blue"), (220, "tab:orange"), (300, "tab:green"))

# Figure 8 : portée en fonction de l'intensité de pluie (humidité élevée 21,7 g/m³)
R = np.linspace(0, 100, 41)
plt.figure(figsize=(8, 5))
print("== Portée (m) selon l'intensité de pluie (21,7 g/m³) ==")
print("R (mm/h) | 140 GHz | 220 GHz | 300 GHz")
courbes = {}
for f, c in FREQS:
    g = gaz_db_km(f, rho=21.7, T=T)
    r = np.array([1000 * portee_km(f, gaz=g, pluie=(pluie_db_km(f, x) if x > 0 else 0.0)) for x in R])
    courbes[f] = r
    plt.plot(R, r, color=c, label=f"{f} GHz")
for x, txt in ((18.6, "0,1 % du temps"), (66.2, "0,01 % du temps")):
    plt.axvline(x, color="gray", ls="--", lw=1)
    plt.text(x + 1, plt.ylim()[1] * 0.92, txt, rotation=90, va="top", fontsize=8, color="gray")
plt.xlabel("Intensité de pluie (mm/h)"); plt.ylabel("Portée (m)")
plt.legend(); plt.grid(True)
plt.savefig("rapport/figures/fig8_portee_pluie.png", dpi=200)
for x in (0, 10, 18.6, 30, 66.2, 100):
    vals = []
    for f, _ in FREQS:
        g = gaz_db_km(f, rho=21.7, T=T)
        p = pluie_db_km(f, x) if x > 0 else 0.0
        vals.append(1000 * portee_km(f, gaz=g, pluie=p))
    print(f"{x:8.1f} | {vals[0]:7.0f}  | {vals[1]:7.0f}  | {vals[2]:7.0f}")

# Figure 9 : portée en fonction de la densité de vapeur d'eau (ciel clair)
rho = np.linspace(2, 25, 24)
plt.figure(figsize=(8, 5))
print("\n== Portée (m) selon la densité de vapeur d'eau (ciel clair) ==")
print("rho (g/m³) | 140 GHz | 220 GHz | 300 GHz")
for f, c in FREQS:
    r = [1000 * portee_km(f, gaz=gaz_db_km(f, rho=x, T=T)) for x in rho]
    plt.plot(rho, r, color=c, label=f"{f} GHz")
for x, txt in ((14.1, "médiane"), (21.7, "1 % du temps")):
    plt.axvline(x, color="gray", ls="--", lw=1)
    plt.text(x + 0.2, plt.ylim()[1] * 0.97, txt, rotation=90, va="top", fontsize=8, color="gray")
plt.xlabel("Densité de vapeur d'eau (g/m³)"); plt.ylabel("Portée (m)")
plt.legend(); plt.grid(True)
plt.savefig("rapport/figures/fig9_portee_humidite.png", dpi=200)
for x in (5, 8, 14.1, 21.7):
    vals = [1000 * portee_km(f, gaz=gaz_db_km(f, rho=x, T=T)) for f, _ in FREQS]
    print(f"{x:10.1f} | {vals[0]:7.0f}  | {vals[1]:7.0f}  | {vals[2]:7.0f}")

# Nombre indicatif de sites par km² pour des cellules hexagonales de rayon R
print("\n== Sites par km² (cellules hexagonales de rayon = portée) ==")
for r in (1097, 976, 565, 395, 406, 273, 227):
    aire_km2 = (3 * np.sqrt(3) / 2) * (r / 1000) ** 2
    print(f"R = {r:5d} m | aire = {aire_km2:5.2f} km² | {1/aire_km2:5.1f} sites/km²")
