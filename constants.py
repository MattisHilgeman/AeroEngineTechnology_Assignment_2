import numpy as np

# Geometric combustor parameters [SI units]
r_inlet =  0.25 
r_exit = 0.26 
l_combustor = 0.25 
V_can = 0.02        # 

# Gas properties
cp_air = 1000 # [J/(kg*K)] 
cp_gas = 1150 # [J/(kg*K)] 
k_air = 1.4 # [-]
k_gas = 1.33 # [-]
R_air = cp_air * (1 - 1 / k_air)
R_gas = cp_gas * (1 - 1 / k_gas)

# Molar masses [g/mol]
M_C = 12.00
M_H = 1.008
M_O = 16.00
M_N = 14.01
M_ker = 12 * M_C + 23 * M_H
M_oxy = 2 * M_O
M_CO2 = M_C + 2.0 * M_O
M_H2O = 2.0 * M_H + M_O

# Percentage mass of pxygen in air (Engineering Toolbox)
f_O2_in_air = 0.2314 

# Flow fraction of m_HPC
Xi = 0.12 ##################################################################### PLACEHOLDER!!!!!!!
X2 = 0.1

# Enthalpy of formation [J/mol]
dh_ker = -280e3
dh_oxy = 0
dh_car = -393e3       
dh_co = -110.5e3
dh_wat = -242e3       # H2O (g)
dh_wat_liq = -285.5e3 # H2O (l)
dh_ch4 = -74.5e3
dh_SAF = -340e3

# The 3 ICAO LTO thrust settings. For the array indices:
# 0 -> approach,    1 -> climb,     2 -> take-off
thrust_fractions = np.array([0.30, 0.85, 1.00])

# =============================================================================
# Engine data provided by assignment (Note that the max thrust displayed in the
# graph of W3 is higher than the one for P3, T3 and T4. The thrust for P3, T3 
# and T4 is selected as the max thrust)
# =============================================================================
thrust_w3 = np.array([
    19.75, 23.73, 28.30, 33.35, 39.33, 45.87, 53.30, 61.64,
    70.50, 79.93, 89.54, 99.06, 108.90, 118.05, 125.39])
    
W3 = np.array([
    10.15, 11.62, 13.24, 14.93, 16.86, 18.99, 21.29, 23.84,
    26.49, 29.14, 31.69, 34.08, 36.52, 38.87, 41.03
])  # [kg/s]

thrust_P3_T3_T4 = np.array([
    20.53, 24.50, 28.97, 33.91, 39.48, 45.68, 52.41, 60.00,
    68.13, 76.41, 85.15, 94.45, 104.16, 114.19, 122.48
])  # [kN]

P3 = np.array([
    647.2, 747.1, 856.8, 990.0, 1128.0, 1290.8, 1471.5, 1660.7,
    1869.0, 2077.4, 2284.3, 2499.0, 2730.9, 2985.3, 3254.4
])  # [kPa]

T3 = np.array([
    534.2, 552.9, 571.3, 590.1, 610.6, 632.0, 653.6, 675.1,
    696.1, 714.8, 733.8, 752.8, 774.3, 799.4, 828.6
])  # [K]

T4 = np.array([
    1149.7, 1164.9, 1181.8, 1203.1, 1232.1, 1264.5, 1298.0, 1333.9,
    1369.6, 1403.8, 1442.5, 1486.4, 1535.2, 1588.8, 1650.5
])  # [K]

# Thrust values at the different settings. For the array indices:
# 0 -> approach,    1 -> climb,     2 -> take-off
Fmax = thrust_P3_T3_T4[-1]
F = Fmax * thrust_fractions



