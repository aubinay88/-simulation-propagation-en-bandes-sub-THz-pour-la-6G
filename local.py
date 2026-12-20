import numpy as np
import itur

lat, lon = 12.37, -1.52          # Ouagadougou

def val(x):
    return float(np.asarray(getattr(x, "value", x)))

alt = val(itur.models.itu1511.topographic_altitude(lat, lon))
T_K = val(itur.models.itu1510.surface_mean_temperature(lat, lon))
print(f"Altitude : {alt*1000:.0f} m | T moyenne annuelle : {T_K-273.15:.1f} °C")

print("\nIntensité de pluie dépassée pendant p % du temps (P.837) :")
for p in (1, 0.1, 0.01):
    R = val(itur.models.itu837.rainfall_rate(lat, lon, p))
    print(f"  p = {p:>5} % : R = {R:6.1f} mm/h")

print("\nDensité de vapeur d'eau en surface dépassée p % du temps (P.836) :")
for p in (50, 10, 1):
    rho = val(itur.models.itu836.surface_water_vapour_density(lat, lon, p, alt))
    print(f"  p = {p:>3} % : rho = {rho:5.1f} g/m³")
