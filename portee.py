import numpy as np
import matplotlib.pyplot as plt
from propagation import gaz_db_km, pluie_db_km
from bilan import portee_km

f = np.linspace(100, 300, 201)

humide = gaz_db_km(f, rho=22, T=30)
sec    = gaz_db_km(f, rho=8,  T=35)
pluie = {R: pluie_db_km(f, R) for R in (25, 50, 100)}   # un peu lent, c'est normal

cas = {
    "Ciel clair, saison sèche":   sec,
    "Ciel clair, saison humide":  humide,
}
for R, pl in pluie.items():
    cas[f"Pluie {R} mm/h (humide)"] = humide + pl

plt.figure(figsize=(8, 5))
for nom, att in cas.items():
    r = [1000 * portee_km(fi, gaz=a) for fi, a in zip(f, att)]  # en mètres
    plt.plot(f, r, label=nom)
plt.yscale("log")
plt.xlabel("Fréquence (GHz)"); plt.ylabel("Portée (m)")
plt.legend(); plt.grid(True, which="both")
plt.savefig("rapport/figures/fig4_portee.png", dpi=200)
print("fig4 OK")
