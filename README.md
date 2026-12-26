# Propagation en bandes sub-THz (100-300 GHz) : code du projet

Projet tutoré EPO, ICT 2e année, thème 8 : atténuation atmosphérique, portée et bilan de liaison pour la 6G.

Le code calcule, entre 100 et 300 GHz : l'affaiblissement en espace libre, l'absorption par les gaz (UIT-R P.676), l'atténuation par la pluie (UIT-R P.838), puis un bilan de liaison et la portée maximale, d'abord avec des hypothèses génériques, ensuite avec des paramètres climatiques de Ouagadougou.

## 1. Prérequis

- Python 3.9 ou plus récent (testé avec Python 3.14 sous Ubuntu)
- Paquets : `itur`, `numpy`, `scipy`, `matplotlib`

## 2. Installation (Ubuntu)

```bash
sudo apt update
sudo apt install -y python3-venv python3-pip

cd ~/projet-sub-thz
python3 -m venv venv
source venv/bin/activate

pip install --upgrade pip
pip install itur numpy scipy matplotlib
pip freeze > requirements.txt     # pour reproduire l'environnement
```

Pour reproduire l'environnement chez un coéquipier : `pip install -r requirements.txt`.

À chaque nouvelle session de terminal :

```bash
cd ~/projet-sub-thz
source venv/bin/activate
```

## 3. Organisation des fichiers

Tous les scripts doivent être **à la racine du projet, à côté du dossier `venv`** (et non dans `venv`), et lancés depuis cette racine.

```
~/projet-sub-thz/
├── venv/                      environnement Python (ne pas y mettre de scripts)
├── propagation.py             fonctions de calcul (module importé par les autres)
├── bilan.py                   bilan de liaison et portée (module importé)
├── verif.py                   tests de cohérence du modèle
├── courbes.py                 figures 1 à 3
├── portee.py                  figure 4
├── sensibilite.py             figure 5
├── local.py                   paramètres climatiques de Ouagadougou
├── portee_locale.py           figure 6
├── bilan_detaille.py          tableaux du bilan détaillé et figure 7
├── sensibilite_climat.py      figures 8 et 9 (pluie, humidité) et sites par km²
├── rapport/
│   └── figures/               figures produites pour le rapport
└── annexes/
```

## 4. Description des fichiers

### Modules (ne se lancent pas seuls)

**`propagation.py`**

| Fonction | Rôle |
|---|---|
| `fspl_db(f_ghz, d_km)` | Affaiblissement en espace libre : 92,45 + 20·log10(f) + 20·log10(d), en dB |
| `gaz_db_km(f_ghz, p, rho, T)` | Atténuation spécifique des gaz, UIT-R P.676, en dB/km. `p` en hPa, `rho` (vapeur d'eau) en g/m³, **`T` en °C** (convertie en kelvins dans la fonction) |
| `pluie_db_km(f_ghz, R_mmh, elev, pol)` | Atténuation spécifique de la pluie, UIT-R P.838, en dB/km. `R_mmh` en mm/h, `pol` : 0 = horizontale, 90 = verticale. Calculée fréquence par fréquence |

**`bilan.py`**

| Élément | Rôle |
|---|---|
| `PARAMS` | Hypothèses de bilan par défaut (voir section 6) |
| `bruit_dbm(B_ghz, NF_db)` | Puissance de bruit : −174 + 10·log10(B) + NF, en dBm |
| `marge_liaison_db(f_ghz, d_km, gaz, pluie, P)` | Marge de liaison : SNR obtenu − SNR minimal − marge. `gaz` et `pluie` en dB/km |
| `portee_km(f_ghz, gaz, pluie, P)` | Distance maximale où la marge reste positive (recherche par `brentq`). Renvoie 0 si la liaison est impossible, 100 km au plus |

### Scripts exécutables

| Script | Commande | Produit |
|---|---|---|
| `verif.py` | `python verif.py` | Messages « OK » dans le terminal ; une erreur `AssertionError` signale un problème |
| `courbes.py` | `python courbes.py` | `fig1_fspl.png`, `fig2_gaz.png`, `fig3_pluie.png` (écrites dans le dossier courant) |
| `portee.py` | `python portee.py` | `rapport/figures/fig4_portee.png` |
| `sensibilite.py` | `python sensibilite.py` | `rapport/figures/fig5_sensibilite.png` et un tableau de portées dans le terminal |
| `local.py` | `python local.py` | Altitude, température, intensités de pluie et densités de vapeur d'eau pour Ouagadougou (terminal) |
| `portee_locale.py` | `python portee_locale.py` | `rapport/figures/fig6_portee_ouagadougou.png` et un tableau de portées dans le terminal |
| `bilan_detaille.py` | `python bilan_detaille.py` | `rapport/figures/fig7_marge_distance.png` ; dans le terminal : atténuations aux fréquences clés, bilan à 500 m, SNR et capacité de Shannon, ouvertures d'antenne, nuages et brouillard (P.840) |
| `sensibilite_climat.py` | `python sensibilite_climat.py` | `rapport/figures/fig8_portee_pluie.png`, `fig9_portee_humidite.png` ; dans le terminal : portées selon la pluie et l'humidité, sites par km² |

## 5. Ordre d'exécution

```bash
cd ~/projet-sub-thz
source venv/bin/activate

python verif.py                      # 1. le modèle est cohérent
python courbes.py                    # 2. figures 1 à 3
mv fig*.png rapport/figures/         #    les ranger pour le rapport
python portee.py                     # 3. figure 4
python sensibilite.py                # 4. figure 5
python local.py                      # 5. valeurs de Ouagadougou
python portee_locale.py              # 6. figure 6
python bilan_detaille.py             # 7. bilan détaillé et figure 7
python sensibilite_climat.py         # 8. figures 8 et 9
```

## 6. Hypothèses du bilan de liaison

Valeurs par défaut de `bilan.PARAMS` :

| Paramètre | Clé | Valeur |
|---|---|---|
| Puissance d'émission | `Pt_dbm` | 10 dBm |
| Gain d'antenne à l'émission | `Gt_dbi` | 35 dBi |
| Gain d'antenne à la réception | `Gr_dbi` | 35 dBi |
| Bande passante | `B_ghz` | 2 GHz |
| Facteur de bruit | `NF_db` | 10 dB |
| SNR minimal | `snr_min_db` | 10 dB |
| Marge | `marge_db` | 3 dB |

Ce sont des valeurs de départ plausibles, à justifier par des références dans le rapport. Pour tester une variante, copier le dictionnaire en changeant une valeur :

```python
from bilan import PARAMS, portee_km
P = {**PARAMS, "Pt_dbm": 20}
portee_km(140, gaz=0.8, P=P)
```

Modèle : `Pr = Pt + Gt + Gr − FSPL − (γ_gaz + γ_pluie)·d`, `N = −174 + 10·log10(B) + NF`, `Marge = Pr − N − SNR_min − M`.

## 7. Résultats de référence (pour vérifier votre installation)

`sensibilite.py` (ciel clair, 22 g/m³ à 30 °C) :

| Cas | 140 GHz | 220 GHz | 300 GHz |
|---|---|---|---|
| Référence | 976 m | 533 m | 335 m |
| Pt = 20 dBm | 2114 m | 1054 m | 619 m |
| Gt = Gr = 40 dBi | 2114 m | 1054 m | 619 m |
| B = 10 GHz | 510 m | 295 m | 195 m |

`portee_locale.py` (Ouagadougou) :

| Scénario | 140 GHz | 220 GHz | 300 GHz |
|---|---|---|---|
| Ciel clair, 14,1 g/m³ | 1097 m | 624 m | 406 m |
| Ciel clair, 21,7 g/m³ | 976 m | 533 m | 335 m |
| Pluie 18,6 mm/h, 21,7 g/m³ | 565 m | 383 m | 273 m |
| Pluie 66,2 mm/h, 21,7 g/m³ | 395 m | 295 m | 227 m |

Si vous obtenez les mêmes valeurs, le code et l'environnement sont corrects.

## 8. Dépannage

| Symptôme | Cause et solution |
|---|---|
| `externally-managed-environment` | Utiliser un environnement virtuel (section 2) |
| `ModuleNotFoundError: propagation` | Lancer depuis `~/projet-sub-thz`, avec les scripts à la racine (vérifier avec `pwd` et `ls`) |
| `FileNotFoundError: rapport/figures/...` | Même cause : mauvais dossier courant, ou dossier manquant (`mkdir -p rapport/figures`) |
| `ValueError: too many values to unpack` dans la pluie | Version de `pluie_db_km` non vectorisée ; utiliser celle de ce dépôt (calcul point par point) |
| Courbes absurdes : atténuation négative, plateau à 100 km | Température passée en °C directement à `itur`, qui attend des kelvins. `gaz_db_km` fait la conversion : lui passer `T` en °C et ne pas appeler `itur` directement |
| `plt.show()` ne s'affiche pas (serveur, WSL) | Utiliser `plt.savefig(...)` comme dans les scripts |
| Calcul de pluie lent | Normal : un appel à `itur` par fréquence ; réduire le nombre de points de `np.linspace` |

## 9. Limites du modèle

- Liaison en visibilité directe, sans obstacle ni trajets multiples.
- Pluie supposée uniforme sur le trajet, acceptable pour des liens de moins de 2 km.
- Nuages, brouillard et poussière non modélisés.
- Statistiques climatiques UIT-R annuelles, non saisonnières.
- Hypothèses de bilan typiques, non issues d'un équipement réel.

## 10. Références

- UIT-R, Recommandations P.676 (gaz), P.838 (pluie), P.837 (intensité de pluie), P.836 (vapeur d'eau), P.1510 (température), P.1511 (topographie).
- ITU-Rpy, paquet Python `itur`, version 0.4.0.
