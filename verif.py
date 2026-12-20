import numpy as np
from propagation import fspl_db, gaz_db_km, pluie_db_km

f = np.linspace(100, 300, 2001)

# --- Espace libre : valeurs exactes
assert abs(fspl_db(100, 1) - 132.45) < 0.01
assert abs(fspl_db(300, 1) - 141.99) < 0.01
assert abs((fspl_db(140, 2) - fspl_db(140, 1)) - 6.02) < 0.01   # distance x2 = +6 dB
print("FSPL OK")

# --- Gaz : raies aux bonnes fréquences
g = gaz_db_km(f, rho=8, T=35)
for centre, fen in ((118.75, 5), (183.31, 5)):
    m = (f > centre - fen) & (f < centre + fen)
    pic = f[m][np.argmax(g[m])]
    assert abs(pic - centre) < 1.5, (centre, pic)
print("Raies O2 (118,75) et H2O (183,31) OK")

# --- Gaz : plus humide = plus d'atténuation
sec = gaz_db_km(f, rho=8, T=35)
hum = gaz_db_km(f, rho=22, T=30)
assert np.all(hum >= sec * 0.999)
print("Humide >= sec OK")

# --- Pluie : croît avec l'intensité
p = [pluie_db_km(140, R) for R in (10, 25, 50, 100)]
assert all(np.diff(np.ravel(p)) > 0)
print("Pluie croissante OK")

# --- Fenêtres : l'atténuation y est bien plus faible qu'aux raies
i140 = np.argmin(abs(f - 140)); i183 = np.argmin(abs(f - 183.31))
assert g[i140] < g[i183]
print("Fenêtre 140 GHz < raie 183 GHz OK")
