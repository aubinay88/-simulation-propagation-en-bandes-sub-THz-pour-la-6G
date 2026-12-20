import numpy as np
import matplotlib.pyplot as plt
from propagation import fspl_db, gaz_db_km, pluie_db_km

f = np.linspace(100, 300, 1001)

#Hypothèsesà justifier dans le rapport (à vérifier avec des données locales)
scenarios = {
    "Saison sèche (rho=8 g/m³, 35 °C)":  dict(rho=8,  T=35),
    "Saison des pluies (rho=22 g/m³, 30 °C)": dict(rho=22, T=30),
}

# Figure 1 : espace libre à 100 m, 500 m, 1 km
plt.figure()
for d in (0.1, 0.5, 1):
    plt.plot(f, fspl_db(f, d), label=f"{d*1000:.0f} m")
plt.xlabel("Fréquence (GHz)"); plt.ylabel("FSPL (dB)"); plt.legend(); plt.grid(True)
plt.savefig("fig1_fspl.png", dpi=200)

# Figure 2 : gaz, sec vs humide
plt.figure()
for nom, kw in scenarios.items():
    plt.plot(f, gaz_db_km(f, **kw), label=nom)
plt.yscale("log"); plt.xlabel("Fréquence (GHz)"); plt.ylabel("Gaz (dB/km)")
plt.legend(); plt.grid(True, which="both")
plt.savefig("fig2_gaz.png", dpi=200)

# Figure 3 : pluie
plt.figure()
fp = np.linspace(100, 300, 201)
for R in (10, 25, 50, 100):
    plt.plot(fp, pluie_db_km(fp, R), label=f"{R} mm/h")
plt.xlabel("Fréquence (GHz)"); plt.ylabel("Pluie (dB/km)")
plt.legend(); plt.grid(True)
plt.savefig("fig3_pluie.png", dpi=200)
