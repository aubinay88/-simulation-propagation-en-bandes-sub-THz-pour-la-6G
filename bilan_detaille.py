"""Tableaux et figure complémentaires : atténuations spécifiques, bilan de liaison
détaillé, capacité de Shannon, marge vs distance, ouverture d'antenne, nuages/brouillard."""
import os
import numpy as np
import matplotlib.pyplot as plt
import itur
from propagation import fspl_db, gaz_db_km, pluie_db_km
from bilan import PARAMS, bruit_dbm, marge_liaison_db

os.makedirs("rapport/figures", exist_ok=True)
P = PARAMS
T = 28.6                      # °C, moyenne annuelle à Ouagadougou
RHO_MED, RHO_HAUT = 14.1, 21.7
R01, R001 = 18.6, 66.2

# 1. Atténuations spécifiques aux fréquences clés ------------------------------
print("\n== 1. Atténuations spécifiques (dB/km) ==")
print("f(GHz) | gaz 14,1 | gaz 21,7 | pluie 18,6 | pluie 66,2")
for f in (100, 118.75, 140, 183.31, 220, 300):
    print(f"{f:7.2f} | {gaz_db_km(f, rho=RHO_MED, T=T):8.2f} | {gaz_db_km(f, rho=RHO_HAUT, T=T):8.2f} | "
          f"{pluie_db_km(f, R01):10.2f} | {pluie_db_km(f, R001):10.2f}")

# 2. Bilan de liaison détaillé à 500 m -----------------------------------------
d = 0.5
print(f"\n== 2. Bilan de liaison détaillé à d = {d*1000:.0f} m (humidité {RHO_MED} g/m³) ==")
for f in (140, 220, 300):
    g = gaz_db_km(f, rho=RHO_MED, T=T); p = pluie_db_km(f, R01)
    fs = fspl_db(f, d)
    pr_clair = P["Pt_dbm"] + P["Gt_dbi"] + P["Gr_dbi"] - fs - g*d
    pr_pluie = pr_clair - p*d
    N = bruit_dbm(P["B_ghz"], P["NF_db"])
    print(f"f={f} GHz: FSPL={fs:.1f} dB | gaz={g*d:.1f} dB | pluie(18,6)={p*d:.1f} dB | "
          f"Pr clair={pr_clair:.1f} dBm | N={N:.1f} dBm | SNR clair={pr_clair-N:.1f} dB | "
          f"SNR pluie={pr_pluie-N:.1f} dB | marge clair={marge_liaison_db(f,d,g):.1f} dB | "
          f"marge pluie={marge_liaison_db(f,d,g,p):.1f} dB")

# 3. SNR et capacité de Shannon (ciel clair, humidité médiane) -----------------
print("\n== 3. SNR et capacité de Shannon (B = 2 GHz) ==")
N = bruit_dbm(P["B_ghz"], P["NF_db"])
for f in (140, 220):
    g = gaz_db_km(f, rho=RHO_MED, T=T)
    for dm in (100, 200, 500, 1000):
        dk = dm/1000
        pr = P["Pt_dbm"] + P["Gt_dbi"] + P["Gr_dbi"] - fspl_db(f, dk) - g*dk
        snr = pr - N
        C = P["B_ghz"] * np.log2(1 + 10**(snr/10))   # Gbit/s
        print(f"f={f} GHz d={dm:5d} m | SNR={snr:5.1f} dB | C={C:5.1f} Gbit/s")

# 4. Figure 7 : marge de liaison en fonction de la distance --------------------
dk = np.linspace(0.05, 2.0, 400)
plt.figure(figsize=(8, 5))
for f, c in ((140, "tab:blue"), (220, "tab:orange"), (300, "tab:green")):
    g = gaz_db_km(f, rho=RHO_MED, T=T); p = pluie_db_km(f, R01)
    plt.plot(dk*1000, marge_liaison_db(f, dk, g), color=c, label=f"{f} GHz, ciel clair")
    plt.plot(dk*1000, marge_liaison_db(f, dk, g, p), color=c, ls="--", label=f"{f} GHz, pluie 18,6 mm/h")
plt.axhline(0, color="k", lw=1)
plt.xlabel("Distance (m)"); plt.ylabel("Marge de liaison (dB)")
plt.legend(fontsize=8); plt.grid(True)
plt.savefig("rapport/figures/fig7_marge_distance.png", dpi=200)

# 5. Ouverture physique d'un réseau d'antennes de 35 dBi ------------------------
print("\n== 5. Ouverture équivalente pour un gain de 35 dBi (efficacité 100 % puis 60 %) ==")
c0 = 299792458.0
for f in (140, 220, 300):
    lam = c0/(f*1e9)
    for eff in (1.0, 0.6):
        A = (10**(35/10)) * lam**2 / (4*np.pi*eff)
        print(f"f={f} GHz | lambda={lam*1000:.2f} mm | eff={eff:.1f} | A={A*1e4:.1f} cm² | côté carré={np.sqrt(A)*1000:.1f} mm")

# 6. Nuages et brouillard (UIT-R P.840) ----------------------------------------
print("\n== 6. Nuages / brouillard (P.840, Kl à 0 °C, dB/km par g/m³) ==")
u = itur.u
for f in (100, 140, 220, 300):
    Kl = float(np.asarray(getattr(itur.models.itu840.specific_attenuation_coefficients(f*u.GHz, 0*u.deg_C), "value",
                itur.models.itu840.specific_attenuation_coefficients(f*u.GHz, 0*u.deg_C))))
    print(f"f={f} GHz | Kl={Kl:.2f} | brouillard modéré (0,05 g/m³): {0.05*Kl:.2f} dB/km | dense (0,5 g/m³): {0.5*Kl:.2f} dB/km")
