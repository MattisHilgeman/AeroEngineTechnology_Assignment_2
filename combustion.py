from rich.console import Console
from rich.table import Table
from scipy.interpolate import interp1d
import constants as c

# =============================================================================
# For the array indices:
# 0 -> approach,    1 -> climb,     2 -> take-off
# =============================================================================

fuel = "SAF"  

if fuel == "kerosene":
    n_C, n_H = 12, 23
    dh_fuel = c.dh_ker        
elif fuel == "SAF":
    n_C, n_H = 11, 24
    dh_fuel = c.dh_SAF    
else:
    raise ValueError(f"Unknown fuel: {fuel}")

# Linearly interpolate the datapoints on the provided graphs
get_W3 = interp1d(c.thrust_w3, c.W3)
get_P3 = interp1d(c.thrust_P3_T3_T4, c.P3)
get_T3 = interp1d(c.thrust_P3_T3_T4, c.T3)
get_T4 = interp1d(c.thrust_P3_T3_T4, c.T4)

# Get combustion data for different thrust settings
m3 = get_W3(c.F)
P3 = get_P3(c.F)
T3 = get_T3(c.F)
T4 = get_T4(c.F)

# Calculate stoichiometric ratios
nu_O2 = n_C + n_H / 4.0
nu_CO2 = n_C
nu_H2O = n_H / 2.0
M_fuel = n_C * c.M_C + n_H * c.M_H

# Calculate LHV
dh = (dh_fuel + nu_O2 * c.dh_oxy) - (nu_CO2 * c.dh_car + nu_H2O * c.dh_wat) # [J/mol]
LHV = dh / M_fuel * 1000 # [J/kg] CHECK WHETHER THIS IS THE SAME AS THE CALORIFIC VALUE
# THEY SEEM TO BE THE SAME THING

# Calculate the kerosine to oxygen mass ratio
f_fuel_to_O2 = M_fuel / (nu_O2 * c.M_oxy)

# Calculate the fuel mass flow. Introduce intermediate variable alpha.
alpha = c.cp_gas * (T4 - T3)
m_f = m3 * alpha / (LHV - alpha)

# Calculate the total air inflow in the primary region and the air inflow 
# fractions X1 and X3
m_O2_pri = m_f / f_fuel_to_O2
m_air_pri = m_O2_pri / c.f_O2_in_air
X1 = (m_air_pri - m3 * c.Xi) / m3
X3 = 1 - (c.Xi + X1 + c.X2)

# Calculate the mass inflow for X1 and X2 and the massflow leaving the engine
# regions.
m_pri = m3 * (c.Xi + X1) + m_f
m_sec = m_pri + m3 * c.X2
m_dil = m_sec + m3 * X3

# Assume complete combustion in the primary region. Calculate the temperature
# at the end of each of the stages.
T_pri = (m_f / m_air_pri) * (LHV / c.cp_gas) + T3
T_sec = T3 + (T_pri - T3) * c.cp_gas * m_pri / (c.cp_air * m3 * c.X2 + c.cp_gas * m_pri)
T_dil = T3 + (T_sec - T3) * c.cp_gas * m_sec / (c.cp_air * m3 * X3 + c.cp_gas * m_sec)

# Calculate the residence time. To do this an assumption is made with regards
# to the density. It is evaluated using P3 (isobaric process) and the a average
# between T3 and T4. It uses the R for hot gas
T_avg = (T3 + T4) / 2
rho_avg = P3 / (c.R_gas * T_avg)
V_com = 12 * c.V_can
t_res = V_com * rho_avg / m_dil

# Calculate the heat density HD and HDP 
HD = LHV * m_f / V_com * 1e-6 # [MW/m^3]
HDP = HD / P3 * 1e3 # [MW/m^3/bar]

# Calculate the generation rate of the reaction products
m_CO2 = m_f * (nu_CO2 * c.M_CO2) / M_fuel
m_H2O = m_f * (nu_H2O * c.M_H2O) / M_fuel
m_prod_total = m_CO2 + m_H2O  


labels = ("Approach", "Climb", "Take-off")
stage_colors = ("cyan", "yellow", "green")

console = Console()
table = Table(title=f"Combustor Results ({fuel}) — LHV: {LHV * 1e-6:.3f} MJ/kg")

table.add_column("Quantity", style="bold")
table.add_column("Unit", style="dim")
for stage, col in zip(labels, stage_colors):
    table.add_column(f"[{col}]{stage}[/{col}]", justify="right")

rows = [
    ("m_f", "kg/s", m_f, ".4f", 1.0),
    ("m_CO2", "kg/s", m_CO2, ".4f", 1.0),
    ("m_H2O", "kg/s", m_H2O, ".4f", 1.0),
    ("m_prod_total", "kg/s", m_prod_total, ".4f", 1.0),
    ("X1", "%", X1, ".2f", 100.0),
    ("X3", "%", X3, ".2f", 100.0),
    ("T_pri", "K", T_pri, ".1f", 1.0),
    ("T_sec", "K", T_sec, ".1f", 1.0),
    ("T_dil", "K", T_dil, ".1f", 1.0),
    ("t_res", "ms", t_res, ".3f", 1e3),
    ("HD", "MW/m³", HD, ".2f", 1.0),
    ("HDP", "MW/m³/bar", HDP, ".3f", 1.0),
]

for name, unit, arr, fmt, scale in rows:
    table.add_row(name, unit, *[f"{v * scale:{fmt}}" for v in arr])

console.print(table)