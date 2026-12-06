# Souhrnné výsledky (generováno skriptem report.py ze results/summary.csv)

Průměr ± polovina 95% IS přes replikace (n = 30, t-rozdělení). ρ = vytížení z dostupného pracovního času (bez pauz). W = vážený průměr čekání přes všechny objednávky, které obsluhu zahájily do H (pooled). Lq = časově vážená délka fronty. Jednotky: ks, min, ρ jako podíl.

## Hlavní experiment (se střídavými pauzami)

| scénář | λ [obj./h] | B/K | A | D | U | Lq_B | Lq_K | W_B [min] | W_K [min] | ρ_B | ρ_K | max Q_B | max Q_K | T_sys [min] |
|---|---:|:-:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| base_B1K5 | 30 | 1/5 | 238.4 ± 5.9 | 88.7 ± 3.0 | 149.7 ± 7.0 | 74.51 ± 3.18 | 0.00 ± 0.00 | 150.18 | 0.00 | 0.992 ± 0.003 | 0.116 ± 0.005 | 148.9 ± 6.8 | 0.0 ± 0.0 | 156.1 ± 5.5 |
| base_B2K4 | 30 | 2/4 | 238.4 ± 5.9 | 176.3 ± 4.0 | 62.1 ± 7.3 | 30.95 ± 3.35 | 0.00 ± 0.00 | 62.06 | 0.01 | 0.983 ± 0.007 | 0.293 ± 0.008 | 62.2 ± 6.5 | 1.0 ± 0.3 | 69.6 ± 6.4 |
| base_B3K3 (základní) | 30 | 3/3 | 238.4 ± 5.9 | 230.8 ± 4.8 | 7.6 ± 1.9 | 4.72 ± 1.31 | 0.11 ± 0.02 | 9.54 | 0.23 | 0.858 ± 0.026 | 0.511 ± 0.013 | 17.0 ± 2.7 | 3.2 ± 0.4 | 17.6 ± 2.7 |
| base_B4K2 | 30 | 4/2 | 238.4 ± 5.9 | 232.5 ± 5.3 | 5.9 ± 1.1 | 0.76 ± 0.19 | 2.27 ± 0.56 | 1.53 | 4.63 | 0.652 ± 0.022 | 0.773 ± 0.020 | 8.0 ± 1.2 | 11.9 ± 1.7 | 14.0 ± 1.3 |
| base_B5K1 | 30 | 5/1 | 238.4 ± 5.9 | 148.3 ± 2.7 | 90.1 ± 6.4 | 0.18 ± 0.05 | 43.90 ± 2.62 | 0.37 | 89.92 | 0.522 ± 0.018 | 0.981 ± 0.003 | 4.7 ± 0.7 | 88.0 ± 5.8 | 97.9 ± 4.8 |
| high_B1K5 | 39 | 1/5 | 310.4 ± 5.7 | 89.0 ± 3.1 | 221.4 ± 7.0 | 110.23 ± 3.80 | 0.00 ± 0.00 | 170.74 | 0.00 | 0.995 ± 0.002 | 0.117 ± 0.005 | 220.3 ± 7.0 | 0.0 ± 0.0 | 176.3 ± 4.8 |
| high_B2K4 | 39 | 2/4 | 310.4 ± 5.7 | 177.9 ± 4.3 | 132.6 ± 7.5 | 65.52 ± 4.26 | 0.00 ± 0.00 | 101.22 | 0.01 | 0.991 ± 0.003 | 0.296 ± 0.009 | 130.4 ± 7.6 | 1.0 ± 0.3 | 108.0 ± 5.9 |
| high_B3K3 | 39 | 3/3 | 310.4 ± 5.7 | 261.3 ± 4.6 | 49.2 ± 6.7 | 24.11 ± 3.57 | 0.17 ± 0.02 | 36.87 | 0.32 | 0.975 ± 0.009 | 0.578 ± 0.013 | 49.8 ± 6.0 | 3.8 ± 0.4 | 44.8 ± 5.4 |
| high_B4K2 | 39 | 4/2 | 310.4 ± 5.7 | 283.6 ± 4.6 | 26.8 ± 5.3 | 4.46 ± 1.22 | 11.27 ± 2.04 | 6.92 | 17.52 | 0.845 ± 0.021 | 0.939 ± 0.011 | 17.3 ± 2.6 | 28.6 ± 4.1 | 32.5 ± 3.6 |
| high_B5K1 | 39 | 5/1 | 310.4 ± 5.7 | 148.9 ± 2.6 | 161.5 ± 6.4 | 0.75 ± 0.17 | 77.83 ± 3.23 | 1.17 | 122.52 | 0.680 ± 0.017 | 0.985 ± 0.002 | 8.6 ± 1.0 | 157.5 ± 6.3 | 130.7 ± 4.1 |

## Srovnání: stejné scénáře bez pauz

| scénář | λ [obj./h] | B/K | A | D | U | Lq_B | Lq_K | W_B [min] | W_K [min] | ρ_B | ρ_K | max Q_B | max Q_K | T_sys [min] |
|---|---:|:-:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nobreak_base_B1K5 | 30 | 1/5 | 238.4 ± 5.9 | 94.7 ± 3.0 | 143.7 ± 6.8 | 70.93 ± 3.23 | 0.00 ± 0.00 | 141.10 | 0.00 | 0.993 ± 0.003 | 0.117 ± 0.004 | 142.5 ± 6.7 | 0.0 ± 0.0 | 147.4 ± 5.6 |
| nobreak_base_B2K4 | 30 | 2/4 | 238.4 ± 5.9 | 188.1 ± 4.3 | 50.3 ± 7.3 | 24.24 ± 3.31 | 0.00 ± 0.00 | 47.89 | 0.00 | 0.983 ± 0.008 | 0.293 ± 0.008 | 50.3 ± 6.4 | 0.6 ± 0.2 | 55.8 ± 6.4 |
| nobreak_base_B3K3 | 30 | 3/3 | 238.4 ± 5.9 | 231.9 ± 5.1 | 6.5 ± 1.5 | 2.15 ± 0.62 | 0.08 ± 0.01 | 4.33 | 0.16 | 0.808 ± 0.026 | 0.481 ± 0.012 | 10.9 ± 1.6 | 3.1 ± 0.3 | 12.3 ± 1.3 |
| nobreak_base_B4K2 | 30 | 4/2 | 238.4 ± 5.9 | 232.5 ± 5.4 | 5.9 ± 1.1 | 0.36 ± 0.07 | 0.96 ± 0.14 | 0.72 | 1.94 | 0.611 ± 0.021 | 0.724 ± 0.019 | 5.8 ± 0.7 | 7.5 ± 0.9 | 10.5 ± 0.4 |
| nobreak_base_B5K1 | 30 | 5/1 | 238.4 ± 5.9 | 157.8 ± 2.9 | 80.6 ± 6.3 | 0.09 ± 0.02 | 38.02 ± 2.64 | 0.18 | 76.47 | 0.490 ± 0.017 | 0.982 ± 0.003 | 3.7 ± 0.5 | 78.3 ± 5.7 | 84.3 ± 4.8 |
| nobreak_high_B1K5 | 39 | 1/5 | 310.4 ± 5.7 | 94.9 ± 3.0 | 215.5 ± 6.8 | 106.65 ± 3.85 | 0.00 ± 0.00 | 162.88 | 0.00 | 0.995 ± 0.002 | 0.117 ± 0.004 | 214.3 ± 6.8 | 0.0 ± 0.0 | 168.8 ± 4.8 |
| nobreak_high_B2K4 | 39 | 2/4 | 310.4 ± 5.7 | 189.5 ± 4.5 | 120.9 ± 7.6 | 58.68 ± 4.34 | 0.00 ± 0.00 | 89.43 | 0.00 | 0.992 ± 0.003 | 0.295 ± 0.008 | 118.9 ± 7.6 | 0.6 ± 0.2 | 96.5 ± 6.1 |
| nobreak_high_B3K3 | 39 | 3/3 | 310.4 ± 5.7 | 277.5 ± 4.8 | 32.9 ± 6.0 | 15.27 ± 3.23 | 0.15 ± 0.02 | 23.13 | 0.26 | 0.969 ± 0.011 | 0.574 ± 0.013 | 33.8 ± 5.5 | 3.7 ± 0.4 | 31.2 ± 5.0 |
| nobreak_high_B4K2 | 39 | 4/2 | 310.4 ± 5.7 | 294.9 ± 5.0 | 15.5 ± 3.9 | 1.74 ± 0.45 | 5.80 ± 1.41 | 2.68 | 8.96 | 0.794 ± 0.020 | 0.916 ± 0.015 | 10.9 ± 1.3 | 17.7 ± 3.0 | 19.5 ± 2.4 |
| nobreak_high_B5K1 | 39 | 5/1 | 310.4 ± 5.7 | 158.6 ± 2.8 | 151.8 ± 6.4 | 0.36 ± 0.08 | 72.25 ± 3.27 | 0.56 | 111.64 | 0.638 ± 0.016 | 0.986 ± 0.002 | 6.6 ± 0.8 | 147.9 ± 6.2 | 119.6 ± 4.1 |

## Citlivost: exponenciální doby obsluhy (s pauzami)

| scénář | λ [obj./h] | B/K | A | D | U | Lq_B | Lq_K | W_B [min] | W_K [min] | ρ_B | ρ_K | max Q_B | max Q_K | T_sys [min] |
|---|---:|:-:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| sens-exponential_base_B3K3 | 30 | 3/3 | 238.4 ± 5.9 | 227.1 ± 4.9 | 11.3 ± 3.5 | 5.89 ± 1.44 | 0.24 ± 0.05 | 11.69 | 0.51 | 0.862 ± 0.019 | 0.492 ± 0.018 | 19.9 ± 3.2 | 4.8 ± 0.6 | 20.2 ± 2.8 |
| sens-exponential_base_B4K2 | 30 | 4/2 | 238.4 ± 5.9 | 232.0 ± 5.2 | 6.4 ± 1.5 | 1.13 ± 0.37 | 2.68 ± 0.58 | 2.26 | 5.47 | 0.664 ± 0.019 | 0.753 ± 0.025 | 9.2 ± 1.5 | 13.6 ± 2.3 | 15.7 ± 1.6 |
| sens-exponential_high_B3K3 | 39 | 3/3 | 310.4 ± 5.7 | 254.1 ± 5.2 | 56.4 ± 6.6 | 26.57 ± 3.25 | 0.37 ± 0.06 | 40.49 | 0.69 | 0.967 ± 0.008 | 0.553 ± 0.022 | 56.8 ± 6.1 | 5.9 ± 0.6 | 48.6 ± 4.9 |
| sens-exponential_high_B4K2 | 39 | 4/2 | 310.4 ± 5.7 | 280.4 ± 6.5 | 30.1 ± 5.7 | 5.92 ± 1.72 | 10.93 ± 2.10 | 9.05 | 17.16 | 0.853 ± 0.016 | 0.915 ± 0.018 | 21.4 ± 3.7 | 30.6 ± 4.3 | 34.4 ± 3.7 |

## Rozpad nedokončených objednávek v čase H (průměr)

| scénář | U | fronta balení | v balení | fronta kontroly | v kontrole | doběh po H [min] |
|---|---:|---:|---:|---:|---:|---:|
| base_B1K5 | 149.7 | 148.0 | 1.0 | 0.0 | 0.7 | 743.8 |
| base_B2K4 | 62.1 | 58.6 | 2.0 | 0.0 | 1.5 | 156.8 |
| base_B3K3 | 7.6 | 3.6 | 2.4 | 0.1 | 1.5 | 15.8 |
| base_B4K2 | 5.9 | 0.5 | 2.6 | 1.3 | 1.6 | 11.0 |
| base_B5K1 | 90.1 | 0.2 | 2.6 | 86.4 | 1.0 | 268.6 |
| high_B1K5 | 221.4 | 219.8 | 1.0 | 0.0 | 0.6 | 1099.7 |
| high_B2K4 | 132.6 | 129.0 | 2.0 | 0.0 | 1.5 | 330.8 |
| high_B3K3 | 49.2 | 43.8 | 3.0 | 0.4 | 1.9 | 82.2 |
| high_B4K2 | 26.8 | 2.6 | 3.3 | 19.0 | 2.0 | 40.1 |
| high_B5K1 | 161.5 | 0.4 | 3.4 | 156.8 | 1.0 | 478.1 |

## Párové rozdíly vůči referenci (stejné seedy = stejné vstupy)

| varianta | reference | ukazatel | rozdíl průměru | 95% IS rozdílu | rel. změna | významné |
|---|---|---|---:|---|---:|:-:|
| base_B1K5 | base_B3K3 | D | -142.13 | [-147.97; -136.30] | -61.6 % | ano |
| base_B1K5 | base_B3K3 | U | 142.13 | [136.30; 147.97] | +1870.2 % | ano |
| base_B1K5 | base_B3K3 | W_B_mean | 141.35 | [136.06; 146.65] | +1496.1 % | ano |
| base_B1K5 | base_B3K3 | W_K_mean | -0.23 | [-0.26; -0.20] | -100.0 % | ano |
| base_B1K5 | base_B3K3 | Lq_B_mean | 69.79 | [67.18; 72.40] | +1478.5 % | ano |
| base_B1K5 | base_B3K3 | Lq_K_mean | -0.11 | [-0.13; -0.10] | -100.0 % | ano |
| base_B1K5 | base_B3K3 | rho_B | 0.13 | [0.11; 0.16] | +15.7 % | ano |
| base_B1K5 | base_B3K3 | rho_K | -0.39 | [-0.41; -0.38] | -77.2 % | ano |
| base_B2K4 | base_B3K3 | D | -54.50 | [-60.68; -48.32] | -23.6 % | ano |
| base_B2K4 | base_B3K3 | U | 54.50 | [48.32; 60.68] | +717.1 % | ano |
| base_B2K4 | base_B3K3 | W_B_mean | 53.31 | [48.41; 58.22] | +564.3 % | ano |
| base_B2K4 | base_B3K3 | W_K_mean | -0.22 | [-0.25; -0.19] | -95.2 % | ano |
| base_B2K4 | base_B3K3 | Lq_B_mean | 26.23 | [23.73; 28.72] | +555.6 % | ano |
| base_B2K4 | base_B3K3 | Lq_K_mean | -0.11 | [-0.12; -0.09] | -96.4 % | ano |
| base_B2K4 | base_B3K3 | rho_B | 0.13 | [0.10; 0.15] | +14.6 % | ano |
| base_B2K4 | base_B3K3 | rho_K | -0.22 | [-0.23; -0.20] | -42.6 % | ano |
| base_B4K2 | base_B3K3 | D | 1.67 | [0.16; 3.17] | +0.7 % | ano |
| base_B4K2 | base_B3K3 | U | -1.67 | [-3.17; -0.16] | -21.9 % | ano |
| base_B4K2 | base_B3K3 | W_B_mean | -7.93 | [-10.24; -5.62] | -84.0 % | ano |
| base_B4K2 | base_B3K3 | W_K_mean | 4.34 | [3.26; 5.42] | +1876.5 % | ano |
| base_B4K2 | base_B3K3 | Lq_B_mean | -3.96 | [-5.11; -2.81] | -83.9 % | ano |
| base_B4K2 | base_B3K3 | Lq_K_mean | 2.16 | [1.60; 2.71] | +1912.6 % | ano |
| base_B4K2 | base_B3K3 | rho_B | -0.21 | [-0.21; -0.20] | -24.0 % | ano |
| base_B4K2 | base_B3K3 | rho_K | 0.26 | [0.25; 0.27] | +51.2 % | ano |
| base_B5K1 | base_B3K3 | D | -82.50 | [-87.90; -77.10] | -35.7 % | ano |
| base_B5K1 | base_B3K3 | U | 82.50 | [77.10; 87.90] | +1085.5 % | ano |
| base_B5K1 | base_B3K3 | W_B_mean | -9.08 | [-11.63; -6.54] | -96.1 % | ano |
| base_B5K1 | base_B3K3 | W_K_mean | 89.88 | [85.12; 94.64] | +38871.1 % | ano |
| base_B5K1 | base_B3K3 | Lq_B_mean | -4.54 | [-5.81; -3.26] | -96.1 % | ano |
| base_B5K1 | base_B3K3 | Lq_K_mean | 43.79 | [41.18; 46.40] | +38859.7 % | ano |
| base_B5K1 | base_B3K3 | rho_B | -0.34 | [-0.34; -0.33] | -39.1 % | ano |
| base_B5K1 | base_B3K3 | rho_K | 0.47 | [0.46; 0.48] | +92.0 % | ano |
| high_B1K5 | high_B3K3 | D | -172.23 | [-175.99; -168.48] | -65.9 % | ano |
| high_B1K5 | high_B3K3 | U | 172.23 | [168.48; 175.99] | +350.3 % | ano |
| high_B1K5 | high_B3K3 | W_B_mean | 133.98 | [128.54; 139.42] | +359.9 % | ano |
| high_B1K5 | high_B3K3 | W_K_mean | -0.31 | [-0.36; -0.27] | -100.0 % | ano |
| high_B1K5 | high_B3K3 | Lq_B_mean | 86.12 | [84.03; 88.22] | +357.3 % | ano |
| high_B1K5 | high_B3K3 | Lq_K_mean | -0.17 | [-0.20; -0.15] | -100.0 % | ano |
| high_B1K5 | high_B3K3 | rho_B | 0.02 | [0.01; 0.03] | +2.0 % | ano |
| high_B1K5 | high_B3K3 | rho_K | -0.46 | [-0.47; -0.45] | -79.8 % | ano |
| high_B2K4 | high_B3K3 | D | -83.40 | [-86.71; -80.09] | -31.9 % | ano |
| high_B2K4 | high_B3K3 | U | 83.40 | [80.09; 86.71] | +169.6 % | ano |
| high_B2K4 | high_B3K3 | W_B_mean | 64.70 | [61.67; 67.74] | +173.8 % | ano |
| high_B2K4 | high_B3K3 | W_K_mean | -0.30 | [-0.35; -0.26] | -96.8 % | ano |
| high_B2K4 | high_B3K3 | Lq_B_mean | 41.42 | [39.70; 43.13] | +171.8 % | ano |
| high_B2K4 | high_B3K3 | Lq_K_mean | -0.17 | [-0.19; -0.15] | -97.8 % | ano |
| high_B2K4 | high_B3K3 | rho_B | 0.02 | [0.01; 0.02] | +1.7 % | ano |
| high_B2K4 | high_B3K3 | rho_K | -0.28 | [-0.29; -0.27] | -48.8 % | ano |
| high_B4K2 | high_B3K3 | D | 22.37 | [17.03; 27.70] | +8.6 % | ano |
| high_B4K2 | high_B3K3 | U | -22.37 | [-27.70; -17.03] | -45.5 % | ano |
| high_B4K2 | high_B3K3 | W_B_mean | -30.40 | [-34.67; -26.13] | -81.7 % | ano |
| high_B4K2 | high_B3K3 | W_K_mean | 17.27 | [14.29; 20.26] | +5494.3 % | ano |
| high_B4K2 | high_B3K3 | Lq_B_mean | -19.64 | [-22.38; -16.90] | -81.5 % | ano |
| high_B4K2 | high_B3K3 | Lq_K_mean | 11.09 | [9.07; 13.12] | +6356.6 % | ano |
| high_B4K2 | high_B3K3 | rho_B | -0.13 | [-0.15; -0.11] | -13.3 % | ano |
| high_B4K2 | high_B3K3 | rho_K | 0.36 | [0.35; 0.37] | +62.5 % | ano |
| high_B5K1 | high_B3K3 | D | -112.33 | [-117.24; -107.43] | -43.0 % | ano |
| high_B5K1 | high_B3K3 | U | 112.33 | [107.43; 117.24] | +228.5 % | ano |
| high_B5K1 | high_B3K3 | W_B_mean | -36.08 | [-41.34; -30.81] | -96.9 % | ano |
| high_B5K1 | high_B3K3 | W_K_mean | 122.36 | [118.24; 126.47] | +38916.5 % | ano |
| high_B5K1 | high_B3K3 | Lq_B_mean | -23.35 | [-26.80; -19.90] | -96.9 % | ano |
| high_B5K1 | high_B3K3 | Lq_K_mean | 77.66 | [74.43; 80.88] | +44493.6 % | ano |
| high_B5K1 | high_B3K3 | rho_B | -0.29 | [-0.31; -0.28] | -30.2 % | ano |
| high_B5K1 | high_B3K3 | rho_K | 0.41 | [0.39; 0.42] | +70.6 % | ano |
| high_B1K5 | base_B1K5 | D | 0.37 | [0.06; 0.67] | +0.4 % | ano |
| high_B1K5 | base_B1K5 | U | 71.67 | [68.95; 74.38] | +47.9 % | ano |
| high_B1K5 | base_B1K5 | W_B_mean | 20.41 | [19.46; 21.36] | +13.5 % | ano |
| high_B1K5 | base_B1K5 | W_K_mean | 0.00 | [0.00; 0.00] |  | ne |
| high_B2K4 | base_B2K4 | D | 1.57 | [0.51; 2.62] | +0.9 % | ano |
| high_B2K4 | base_B2K4 | U | 70.47 | [67.54; 73.39] | +113.5 % | ano |
| high_B2K4 | base_B2K4 | W_B_mean | 39.17 | [37.78; 40.56] | +62.4 % | ano |
| high_B2K4 | base_B2K4 | W_K_mean | -0.00 | [-0.00; 0.00] | -8.7 % | ne |
| high_B3K3 | base_B3K3 | D | 30.47 | [25.04; 35.89] | +13.2 % | ano |
| high_B3K3 | base_B3K3 | U | 41.57 | [36.05; 47.08] | +546.9 % | ano |
| high_B3K3 | base_B3K3 | W_B_mean | 27.78 | [24.18; 31.38] | +294.0 % | ano |
| high_B3K3 | base_B3K3 | W_K_mean | 0.08 | [0.06; 0.11] | +36.0 % | ano |
| high_B4K2 | base_B4K2 | D | 51.17 | [46.80; 55.53] | +22.0 % | ano |
| high_B4K2 | base_B4K2 | U | 20.87 | [15.92; 25.81] | +351.7 % | ano |
| high_B4K2 | base_B4K2 | W_B_mean | 5.31 | [3.74; 6.88] | +350.9 % | ano |
| high_B4K2 | base_B4K2 | W_K_mean | 13.02 | [10.73; 15.31] | +284.9 % | ano |
| high_B5K1 | base_B5K1 | D | 0.63 | [0.32; 0.95] | +0.4 % | ano |
| high_B5K1 | base_B5K1 | U | 71.40 | [68.65; 74.15] | +79.2 % | ano |
| high_B5K1 | base_B5K1 | W_B_mean | 0.79 | [0.58; 0.99] | +215.8 % | ano |
| high_B5K1 | base_B5K1 | W_K_mean | 32.56 | [31.48; 33.65] | +36.1 % | ano |
| base_B1K5 | nobreak_base_B1K5 | D | -6.07 | [-6.65; -5.49] | -6.4 % | ano |
| base_B1K5 | nobreak_base_B1K5 | U | 6.07 | [5.49; 6.65] | +4.2 % | ano |
| base_B1K5 | nobreak_base_B1K5 | W_B_mean | 9.01 | [7.62; 10.40] | +6.4 % | ano |
| base_B1K5 | nobreak_base_B1K5 | W_K_mean | 0.00 | [0.00; 0.00] |  | ne |
| base_B1K5 | nobreak_base_B1K5 | Lq_B_mean | 3.58 | [3.43; 3.73] | +5.0 % | ano |
| base_B1K5 | nobreak_base_B1K5 | Lq_K_mean | 0.00 | [0.00; 0.00] |  | ne |
| base_B2K4 | nobreak_base_B2K4 | D | -11.80 | [-12.83; -10.77] | -6.3 % | ano |
| base_B2K4 | nobreak_base_B2K4 | U | 11.80 | [10.77; 12.83] | +23.5 % | ano |
| base_B2K4 | nobreak_base_B2K4 | W_B_mean | 14.19 | [13.37; 15.01] | +29.2 % | ano |
| base_B2K4 | nobreak_base_B2K4 | W_K_mean | 0.01 | [0.00; 0.01] | +162.0 % | ano |
| base_B2K4 | nobreak_base_B2K4 | Lq_B_mean | 6.71 | [6.39; 7.02] | +27.7 % | ano |
| base_B2K4 | nobreak_base_B2K4 | Lq_K_mean | 0.00 | [0.00; 0.00] | +144.8 % | ano |
| base_B3K3 | nobreak_base_B3K3 | D | -1.13 | [-2.18; -0.09] | -0.5 % | ano |
| base_B3K3 | nobreak_base_B3K3 | U | 1.13 | [0.09; 2.18] | +17.5 % | ano |
| base_B3K3 | nobreak_base_B3K3 | W_B_mean | 5.18 | [3.59; 6.77] | +121.4 % | ano |
| base_B3K3 | nobreak_base_B3K3 | W_K_mean | 0.07 | [0.05; 0.09] | +42.2 % | ano |
| base_B3K3 | nobreak_base_B3K3 | Lq_B_mean | 2.57 | [1.77; 3.36] | +119.1 % | ano |
| base_B3K3 | nobreak_base_B3K3 | Lq_K_mean | 0.03 | [0.02; 0.04] | +42.0 % | ano |
| base_B4K2 | nobreak_base_B4K2 | D | -0.03 | [-0.10; 0.03] | -0.0 % | ne |
| base_B4K2 | nobreak_base_B4K2 | U | 0.03 | [-0.03; 0.10] | +0.6 % | ne |
| base_B4K2 | nobreak_base_B4K2 | W_B_mean | 0.80 | [0.54; 1.07] | +113.3 % | ano |
| base_B4K2 | nobreak_base_B4K2 | W_K_mean | 2.64 | [1.67; 3.61] | +137.1 % | ano |
| base_B4K2 | nobreak_base_B4K2 | Lq_B_mean | 0.40 | [0.27; 0.54] | +112.6 % | ano |
| base_B4K2 | nobreak_base_B4K2 | Lq_K_mean | 1.31 | [0.82; 1.80] | +137.1 % | ano |
| base_B5K1 | nobreak_base_B5K1 | D | -9.47 | [-10.28; -8.65] | -6.0 % | ano |
| base_B5K1 | nobreak_base_B5K1 | U | 9.47 | [8.65; 10.28] | +11.7 % | ano |
| base_B5K1 | nobreak_base_B5K1 | W_B_mean | 0.18 | [0.13; 0.24] | +100.6 % | ano |
| base_B5K1 | nobreak_base_B5K1 | W_K_mean | 13.47 | [12.87; 14.07] | +17.6 % | ano |
| base_B5K1 | nobreak_base_B5K1 | Lq_B_mean | 0.09 | [0.06; 0.12] | +99.9 % | ano |
| base_B5K1 | nobreak_base_B5K1 | Lq_K_mean | 5.89 | [5.75; 6.02] | +15.5 % | ano |
| high_B1K5 | nobreak_high_B1K5 | D | -5.90 | [-6.42; -5.38] | -6.2 % | ano |
| high_B1K5 | nobreak_high_B1K5 | U | 5.90 | [5.38; 6.42] | +2.7 % | ano |
| high_B1K5 | nobreak_high_B1K5 | W_B_mean | 7.77 | [6.37; 9.16] | +4.8 % | ano |
| high_B1K5 | nobreak_high_B1K5 | W_K_mean | 0.00 | [0.00; 0.00] |  | ne |
| high_B1K5 | nobreak_high_B1K5 | Lq_B_mean | 3.58 | [3.43; 3.73] | +3.4 % | ano |
| high_B1K5 | nobreak_high_B1K5 | Lq_K_mean | 0.00 | [0.00; 0.00] |  | ne |
| high_B2K4 | nobreak_high_B2K4 | D | -11.63 | [-12.58; -10.69] | -6.1 % | ano |
| high_B2K4 | nobreak_high_B2K4 | U | 11.63 | [10.69; 12.58] | +9.6 % | ano |
| high_B2K4 | nobreak_high_B2K4 | W_B_mean | 11.77 | [11.09; 12.45] | +13.1 % | ano |
| high_B2K4 | nobreak_high_B2K4 | W_K_mean | 0.01 | [0.00; 0.01] | +136.6 % | ano |
| high_B2K4 | nobreak_high_B2K4 | Lq_B_mean | 6.85 | [6.67; 7.02] | +11.7 % | ano |
| high_B2K4 | nobreak_high_B2K4 | Lq_K_mean | 0.00 | [0.00; 0.00] | +119.3 % | ano |
| high_B3K3 | nobreak_high_B3K3 | D | -16.27 | [-18.07; -14.46] | -5.9 % | ano |
| high_B3K3 | nobreak_high_B3K3 | U | 16.27 | [14.46; 18.07] | +49.4 % | ano |
| high_B3K3 | nobreak_high_B3K3 | W_B_mean | 13.85 | [12.91; 14.78] | +59.2 % | ano |
| high_B3K3 | nobreak_high_B3K3 | W_K_mean | 0.05 | [0.03; 0.08] | +20.9 % | ano |
| high_B3K3 | nobreak_high_B3K3 | Lq_B_mean | 8.84 | [8.21; 9.47] | +57.9 % | ano |
| high_B3K3 | nobreak_high_B3K3 | Lq_K_mean | 0.02 | [0.01; 0.03] | +14.2 % | ano |
| high_B4K2 | nobreak_high_B4K2 | D | -11.30 | [-13.77; -8.83] | -3.8 % | ano |
| high_B4K2 | nobreak_high_B4K2 | U | 11.30 | [8.83; 13.77] | +72.9 % | ano |
| high_B4K2 | nobreak_high_B4K2 | W_B_mean | 4.18 | [2.80; 5.56] | +157.6 % | ano |
| high_B4K2 | nobreak_high_B4K2 | W_K_mean | 8.66 | [6.99; 10.33] | +97.1 % | ano |
| high_B4K2 | nobreak_high_B4K2 | Lq_B_mean | 2.72 | [1.81; 3.64] | +156.6 % | ano |
| high_B4K2 | nobreak_high_B4K2 | Lq_K_mean | 5.47 | [4.41; 6.53] | +94.4 % | ano |
| high_B5K1 | nobreak_high_B5K1 | D | -9.70 | [-10.39; -9.01] | -6.1 % | ano |
| high_B5K1 | nobreak_high_B5K1 | U | 9.70 | [9.01; 10.39] | +6.4 % | ano |
| high_B5K1 | nobreak_high_B5K1 | W_B_mean | 0.59 | [0.39; 0.79] | +106.9 % | ano |
| high_B5K1 | nobreak_high_B5K1 | W_K_mean | 10.90 | [10.32; 11.47] | +9.7 % | ano |
| high_B5K1 | nobreak_high_B5K1 | Lq_B_mean | 0.39 | [0.26; 0.52] | +106.9 % | ano |
| high_B5K1 | nobreak_high_B5K1 | Lq_K_mean | 5.58 | [5.39; 5.76] | +7.7 % | ano |
