# Campaign results

Completed 1776/1776 configured runs; failures: 0.

Intervals are mean +/- 1.96 sample SD / sqrt(n), using independent repetitions. For n=1 no interval is reported. Missing/failed runs are counted in summary.csv. These are finite-horizon results; empirical growth does not establish asymptotic exponents.

All rewards use fixed distributions across horizons. Horizon runs are independent. Within each horizon/repetition, per-arm observations are paired across algorithms.

## Assumption audit

- **Z_a3_s1**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **Z_a3_s10**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **Z_a3_s100**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **Z_a3_s1000**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **Z_a1p5_s1**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=0.4 has a finite raw moment on every arm.
- **Z_a1p5_s100**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=0.4 has a finite raw moment on every arm.
- **Z_a1p5_s1000**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=0.4 has a finite raw moment on every arm.
- **Z_a1p5_s10000**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=0.4 has a finite raw moment on every arm.
- **P_a3_b0**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **P_a3_b1**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **P_a3_b5**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **P_a3_b10**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **P_a3_b50**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **P_a1p5_b0**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=0.4 has a finite raw moment on every arm.
- **P_a1p5_b2**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=0.4 has a finite raw moment on every arm.
- **P_a1p5_b10**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=0.4 has a finite raw moment on every arm.
- **S_df3_mum0p25**: established; Symmetric unimodal density shifted to nonpositive location has f(-x)>=f(x), x>0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **S_df3_mu0p5**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **S_df3_mu2**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **S_df3_mu5**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **S_df3_mu10**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **S_df1p5_mum0p25**: established; Symmetric unimodal density shifted to nonpositive location has f(-x)>=f(x), x>0. Unique optimum: True. The supplied epsilon=0.4 has a finite raw moment on every arm.
- **S_df1p5_mu0p5**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=0.4 has a finite raw moment on every arm.
- **S_df1p5_mu2**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=0.4 has a finite raw moment on every arm.
- **S_df1p5_mu5**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=0.4 has a finite raw moment on every arm.
- **S_df1p5_mu10**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=0.4 has a finite raw moment on every arm.
- **R_p0p2_b0**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **R_p0p2_b2**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **R_p0p2_b10**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **R_p0p5_b0**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **R_p0p5_b2**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **R_p0p5_b10**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **P_K3_zero**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **P_K4_zero**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **D_best2**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **D_best11**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **D_best101**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.

## Results at T=50,000

| Instance | Algorithm | Successful / expected | Regret mean [95% CI] | Optimal-pull fraction |
|---|---|---:|---:|---:|
| Z_a3_s1 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 1681.50 [1681.50, 1681.50] | 0.978 |
| Z_a3_s1 | AdaR-ETC order-free (theoretical) | 6 / 6 | 1681.50 [1681.50, 1681.50] | 0.978 |
| Z_a3_s1 | AdaR-UCB | 6 / 6 | 74466.00 [74466.00, 74466.00] | 0.007 |
| Z_a3_s1 | uniINF | 6 / 6 | 38.25 [30.05, 46.45] | 0.999 |
| Z_a3_s10 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 16815.00 [16815.00, 16815.00] | 0.978 |
| Z_a3_s10 | AdaR-ETC order-free (theoretical) | 6 / 6 | 16815.00 [16815.00, 16815.00] | 0.978 |
| Z_a3_s10 | AdaR-UCB | 6 / 6 | 744660.00 [744660.00, 744660.00] | 0.007 |
| Z_a3_s10 | uniINF | 6 / 6 | 17080.00 [16721.96, 17438.04] | 0.977 |
| Z_a3_s100 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 168150.00 [168150.00, 168150.00] | 0.978 |
| Z_a3_s100 | AdaR-ETC order-free (theoretical) | 6 / 6 | 168150.00 [168150.00, 168150.00] | 0.978 |
| Z_a3_s100 | AdaR-UCB | 6 / 6 | 7446600.00 [7446600.00, 7446600.00] | 0.007 |
| Z_a3_s100 | uniINF | 6 / 6 | 415350.00 [409059.04, 421640.96] | 0.945 |
| Z_a3_s1000 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 1681500.00 [1681500.00, 1681500.00] | 0.978 |
| Z_a3_s1000 | AdaR-ETC order-free (theoretical) | 6 / 6 | 1681500.00 [1681500.00, 1681500.00] | 0.978 |
| Z_a3_s1000 | AdaR-UCB | 6 / 6 | 74466000.00 [74466000.00, 74466000.00] | 0.007 |
| Z_a3_s1000 | uniINF | 6 / 6 | 6475750.00 [6382400.43, 6569099.57] | 0.914 |
| Z_a1p5_s1 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 8700.00 [8700.00, 8700.00] | 0.942 |
| Z_a1p5_s1 | AdaR-ETC order-free (theoretical) | 6 / 6 | 3363.00 [3363.00, 3363.00] | 0.978 |
| Z_a1p5_s1 | AdaR-UCB | 6 / 6 | 148932.00 [148932.00, 148932.00] | 0.007 |
| Z_a1p5_s1 | uniINF | 6 / 6 | 74.00 [60.28, 87.72] | 1.000 |
| Z_a1p5_s100 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 870000.00 [870000.00, 870000.00] | 0.942 |
| Z_a1p5_s100 | AdaR-ETC order-free (theoretical) | 6 / 6 | 336300.00 [336300.00, 336300.00] | 0.978 |
| Z_a1p5_s100 | AdaR-UCB | 6 / 6 | 14893200.00 [14893200.00, 14893200.00] | 0.007 |
| Z_a1p5_s100 | uniINF | 6 / 6 | 824300.00 [806074.74, 842525.26] | 0.945 |
| Z_a1p5_s1000 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 8700000.00 [8700000.00, 8700000.00] | 0.942 |
| Z_a1p5_s1000 | AdaR-ETC order-free (theoretical) | 6 / 6 | 3363000.00 [3363000.00, 3363000.00] | 0.978 |
| Z_a1p5_s1000 | AdaR-UCB | 6 / 6 | 148932000.00 [148932000.00, 148932000.00] | 0.007 |
| Z_a1p5_s1000 | uniINF | 6 / 6 | 13026000.00 [12822548.60, 13229451.40] | 0.913 |
| Z_a1p5_s10000 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 87000000.00 [87000000.00, 87000000.00] | 0.942 |
| Z_a1p5_s10000 | AdaR-ETC order-free (theoretical) | 6 / 6 | 33630000.00 [33630000.00, 33630000.00] | 0.978 |
| Z_a1p5_s10000 | AdaR-UCB | 6 / 6 | 1489320000.00 [1489320000.00, 1489320000.00] | 0.007 |
| Z_a1p5_s10000 | uniINF | 6 / 6 | 177465000.00 [175982606.25, 178947393.75] | 0.882 |
| P_a3_b0 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 560.50 [560.50, 560.50] | 0.978 |
| P_a3_b0 | AdaR-ETC order-free (theoretical) | 6 / 6 | 560.50 [560.50, 560.50] | 0.978 |
| P_a3_b0 | AdaR-UCB | 6 / 6 | 840.33 [836.88, 843.79] | 0.966 |
| P_a3_b0 | uniINF | 6 / 6 | 20822.75 [12676.50, 28969.00] | 0.167 |
| P_a3_b1 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 560.50 [560.50, 560.50] | 0.978 |
| P_a3_b1 | AdaR-ETC order-free (theoretical) | 6 / 6 | 560.50 [560.50, 560.50] | 0.978 |
| P_a3_b1 | AdaR-UCB | 6 / 6 | 2369.33 [2348.01, 2390.65] | 0.905 |
| P_a3_b1 | uniINF | 6 / 6 | 24990.08 [24988.49, 24991.67] | 0.000 |
| P_a3_b5 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 560.50 [560.50, 560.50] | 0.978 |
| P_a3_b5 | AdaR-ETC order-free (theoretical) | 6 / 6 | 560.50 [560.50, 560.50] | 0.978 |
| P_a3_b5 | AdaR-UCB | 6 / 6 | 6770.67 [6735.85, 6805.49] | 0.729 |
| P_a3_b5 | uniINF | 6 / 6 | 24801.08 [24796.70, 24805.46] | 0.008 |
| P_a3_b10 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 560.50 [560.50, 560.50] | 0.978 |
| P_a3_b10 | AdaR-ETC order-free (theoretical) | 6 / 6 | 560.50 [560.50, 560.50] | 0.978 |
| P_a3_b10 | AdaR-UCB | 6 / 6 | 9077.83 [9038.97, 9116.70] | 0.637 |
| P_a3_b10 | uniINF | 6 / 6 | 16560.00 [6476.99, 26643.01] | 0.338 |
| P_a3_b50 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 560.50 [560.50, 560.50] | 0.978 |
| P_a3_b50 | AdaR-ETC order-free (theoretical) | 6 / 6 | 560.50 [560.50, 560.50] | 0.978 |
| P_a3_b50 | AdaR-UCB | 6 / 6 | 11714.33 [11708.25, 11720.42] | 0.531 |
| P_a3_b50 | uniINF | 6 / 6 | 20451.00 [12660.39, 28241.61] | 0.182 |
| P_a1p5_b0 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 4350.00 [4350.00, 4350.00] | 0.942 |
| P_a1p5_b0 | AdaR-ETC order-free (theoretical) | 6 / 6 | 1681.50 [1681.50, 1681.50] | 0.978 |
| P_a1p5_b0 | AdaR-UCB | 6 / 6 | 6343.00 [5292.36, 7393.64] | 0.915 |
| P_a1p5_b0 | uniINF | 6 / 6 | 49979.00 [19016.10, 80941.90] | 0.334 |
| P_a1p5_b2 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 4350.00 [4350.00, 4350.00] | 0.942 |
| P_a1p5_b2 | AdaR-ETC order-free (theoretical) | 6 / 6 | 1681.50 [1681.50, 1681.50] | 0.978 |
| P_a1p5_b2 | AdaR-UCB | 6 / 6 | 3407.50 [3314.87, 3500.13] | 0.955 |
| P_a1p5_b2 | uniINF | 6 / 6 | 251.75 [235.51, 267.99] | 0.997 |
| P_a1p5_b10 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 4350.00 [4350.00, 4350.00] | 0.942 |
| P_a1p5_b10 | AdaR-ETC order-free (theoretical) | 6 / 6 | 1681.50 [1681.50, 1681.50] | 0.978 |
| P_a1p5_b10 | AdaR-UCB | 6 / 6 | 14176.00 [13847.34, 14504.66] | 0.811 |
| P_a1p5_b10 | uniINF | 6 / 6 | 917.50 [889.79, 945.21] | 0.988 |
| S_df3_mum0p25 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 560.50 [560.50, 560.50] | 0.978 |
| S_df3_mum0p25 | AdaR-ETC order-free (theoretical) | 6 / 6 | 560.50 [560.50, 560.50] | 0.978 |
| S_df3_mum0p25 | AdaR-UCB | 6 / 6 | 1877.83 [384.82, 3370.85] | 0.925 |
| S_df3_mum0p25 | uniINF | 6 / 6 | 433.00 [407.81, 458.19] | 0.983 |
| S_df3_mu0p5 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 560.50 [560.50, 560.50] | 0.978 |
| S_df3_mu0p5 | AdaR-ETC order-free (theoretical) | 6 / 6 | 560.50 [560.50, 560.50] | 0.978 |
| S_df3_mu0p5 | AdaR-UCB | 6 / 6 | 12500.00 [1699.29, 23300.71] | 0.500 |
| S_df3_mu0p5 | uniINF | 6 / 6 | 70.50 [26.85, 114.15] | 0.997 |
| S_df3_mu2 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 560.50 [560.50, 560.50] | 0.978 |
| S_df3_mu2 | AdaR-ETC order-free (theoretical) | 6 / 6 | 560.50 [560.50, 560.50] | 0.978 |
| S_df3_mu2 | AdaR-UCB | 6 / 6 | 8392.67 [-1790.34, 18575.67] | 0.664 |
| S_df3_mu2 | uniINF | 6 / 6 | 12499.75 [1555.95, 23443.55] | 0.500 |
| S_df3_mu5 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 560.50 [560.50, 560.50] | 0.978 |
| S_df3_mu5 | AdaR-ETC order-free (theoretical) | 6 / 6 | 560.50 [560.50, 560.50] | 0.978 |
| S_df3_mu5 | AdaR-UCB | 6 / 6 | 16607.33 [6424.33, 26790.34] | 0.336 |
| S_df3_mu5 | uniINF | 6 / 6 | 12503.58 [1564.60, 23442.57] | 0.500 |
| S_df3_mu10 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 560.50 [560.50, 560.50] | 0.978 |
| S_df3_mu10 | AdaR-ETC order-free (theoretical) | 6 / 6 | 560.50 [560.50, 560.50] | 0.978 |
| S_df3_mu10 | AdaR-UCB | 6 / 6 | 4285.33 [-3765.04, 12335.71] | 0.829 |
| S_df3_mu10 | uniINF | 6 / 6 | 12489.75 [1666.29, 23313.21] | 0.500 |
| S_df1p5_mum0p25 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 1450.00 [1450.00, 1450.00] | 0.942 |
| S_df1p5_mum0p25 | AdaR-ETC order-free (theoretical) | 6 / 6 | 560.50 [560.50, 560.50] | 0.978 |
| S_df1p5_mum0p25 | AdaR-UCB | 6 / 6 | 8392.67 [-1790.34, 18575.67] | 0.664 |
| S_df1p5_mum0p25 | uniINF | 6 / 6 | 445.67 [428.84, 462.49] | 0.982 |
| S_df1p5_mu0p5 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 1450.00 [1450.00, 1450.00] | 0.942 |
| S_df1p5_mu0p5 | AdaR-ETC order-free (theoretical) | 6 / 6 | 560.50 [560.50, 560.50] | 0.978 |
| S_df1p5_mu0p5 | AdaR-UCB | 6 / 6 | 16607.33 [6424.33, 26790.34] | 0.336 |
| S_df1p5_mu0p5 | uniINF | 6 / 6 | 47.83 [38.75, 56.92] | 0.998 |
| S_df1p5_mu2 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 1450.00 [1450.00, 1450.00] | 0.942 |
| S_df1p5_mu2 | AdaR-ETC order-free (theoretical) | 6 / 6 | 560.50 [560.50, 560.50] | 0.978 |
| S_df1p5_mu2 | AdaR-UCB | 6 / 6 | 16607.33 [6424.33, 26790.34] | 0.336 |
| S_df1p5_mu2 | uniINF | 6 / 6 | 16660.25 [6341.71, 26978.79] | 0.334 |
| S_df1p5_mu5 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 1450.00 [1450.00, 1450.00] | 0.942 |
| S_df1p5_mu5 | AdaR-ETC order-free (theoretical) | 6 / 6 | 560.50 [560.50, 560.50] | 0.978 |
| S_df1p5_mu5 | AdaR-UCB | 6 / 6 | 4285.33 [-3765.04, 12335.71] | 0.829 |
| S_df1p5_mu5 | uniINF | 6 / 6 | 16654.83 [6339.96, 26969.70] | 0.334 |
| S_df1p5_mu10 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 1450.00 [1450.00, 1450.00] | 0.942 |
| S_df1p5_mu10 | AdaR-ETC order-free (theoretical) | 6 / 6 | 560.50 [560.50, 560.50] | 0.978 |
| S_df1p5_mu10 | AdaR-UCB | 6 / 6 | 12500.00 [1699.29, 23300.71] | 0.500 |
| S_df1p5_mu10 | uniINF | 6 / 6 | 20757.58 [12656.03, 28859.13] | 0.170 |
| R_p0p2_b0 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 1121.00 [1121.00, 1121.00] | 0.978 |
| R_p0p2_b0 | AdaR-ETC order-free (theoretical) | 6 / 6 | 1121.00 [1121.00, 1121.00] | 0.978 |
| R_p0p2_b0 | AdaR-UCB | 6 / 6 | 356.00 [356.00, 356.00] | 0.993 |
| R_p0p2_b0 | uniINF | 6 / 6 | 49965.67 [49961.44, 49969.89] | 0.001 |
| R_p0p2_b2 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 1121.00 [1121.00, 1121.00] | 0.978 |
| R_p0p2_b2 | AdaR-ETC order-free (theoretical) | 6 / 6 | 1121.00 [1121.00, 1121.00] | 0.978 |
| R_p0p2_b2 | AdaR-UCB | 6 / 6 | 2730.67 [2439.99, 3021.35] | 0.945 |
| R_p0p2_b2 | uniINF | 6 / 6 | 15.50 [10.65, 20.35] | 1.000 |
| R_p0p2_b10 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 1121.00 [1121.00, 1121.00] | 0.978 |
| R_p0p2_b10 | AdaR-ETC order-free (theoretical) | 6 / 6 | 1121.00 [1121.00, 1121.00] | 0.978 |
| R_p0p2_b10 | AdaR-UCB | 6 / 6 | 11485.00 [11340.91, 11629.09] | 0.770 |
| R_p0p2_b10 | uniINF | 6 / 6 | 575.50 [559.34, 591.66] | 0.988 |
| R_p0p5_b0 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 1121.00 [1121.00, 1121.00] | 0.978 |
| R_p0p5_b0 | AdaR-ETC order-free (theoretical) | 6 / 6 | 1121.00 [1121.00, 1121.00] | 0.978 |
| R_p0p5_b0 | AdaR-UCB | 6 / 6 | 456.67 [448.46, 464.87] | 0.991 |
| R_p0p5_b0 | uniINF | 6 / 6 | 49957.33 [49950.40, 49964.27] | 0.001 |
| R_p0p5_b2 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 1121.00 [1121.00, 1121.00] | 0.978 |
| R_p0p5_b2 | AdaR-ETC order-free (theoretical) | 6 / 6 | 1121.00 [1121.00, 1121.00] | 0.978 |
| R_p0p5_b2 | AdaR-UCB | 6 / 6 | 3002.67 [2984.07, 3021.27] | 0.940 |
| R_p0p5_b2 | uniINF | 6 / 6 | 16.17 [12.83, 19.50] | 1.000 |
| R_p0p5_b10 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 1121.00 [1121.00, 1121.00] | 0.978 |
| R_p0p5_b10 | AdaR-ETC order-free (theoretical) | 6 / 6 | 1121.00 [1121.00, 1121.00] | 0.978 |
| R_p0p5_b10 | AdaR-UCB | 6 / 6 | 12724.00 [12650.20, 12797.80] | 0.746 |
| R_p0p5_b10 | uniINF | 6 / 6 | 584.00 [568.24, 599.76] | 0.988 |
| P_K3_zero | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 1842.50 [1842.50, 1842.50] | 0.963 |
| P_K3_zero | AdaR-ETC order-free (theoretical) | 6 / 6 | 1842.50 [1842.50, 1842.50] | 0.963 |
| P_K3_zero | AdaR-UCB | 6 / 6 | 74110.00 [74110.00, 74110.00] | 0.007 |
| P_K3_zero | uniINF | 6 / 6 | 12561.08 [1642.96, 23479.21] | 0.499 |
| P_K4_zero | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 2833.50 [2833.50, 2833.50] | 0.951 |
| P_K4_zero | AdaR-ETC order-free (theoretical) | 6 / 6 | 2833.50 [2833.50, 2833.50] | 0.951 |
| P_K4_zero | AdaR-UCB | 6 / 6 | 74110.00 [74110.00, 74110.00] | 0.007 |
| P_K4_zero | uniINF | 6 / 6 | 12589.00 [1667.33, 23510.67] | 0.499 |
| D_best2 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 1121.00 [1121.00, 1121.00] | 0.978 |
| D_best2 | AdaR-ETC order-free (theoretical) | 6 / 6 | 1121.00 [1121.00, 1121.00] | 0.978 |
| D_best2 | AdaR-UCB | 6 / 6 | 626.00 [626.00, 626.00] | 0.987 |
| D_best2 | uniINF | 6 / 6 | 49960.50 [49955.30, 49965.70] | 0.001 |
| D_best11 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 1121.00 [1121.00, 1121.00] | 0.978 |
| D_best11 | AdaR-ETC order-free (theoretical) | 6 / 6 | 1121.00 [1121.00, 1121.00] | 0.978 |
| D_best11 | AdaR-UCB | 6 / 6 | 12892.00 [12892.00, 12892.00] | 0.742 |
| D_best11 | uniINF | 6 / 6 | 49411.83 [49396.76, 49426.91] | 0.012 |
| D_best101 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 1121.00 [1121.00, 1121.00] | 0.978 |
| D_best101 | AdaR-ETC order-free (theoretical) | 6 / 6 | 1121.00 [1121.00, 1121.00] | 0.978 |
| D_best101 | AdaR-UCB | 6 / 6 | 23536.00 [23536.00, 23536.00] | 0.529 |
| D_best101 | uniINF | 6 / 6 | 48635.83 [48611.92, 48659.75] | 0.027 |

## Diagnostics and limitations

For every ETC run, runs.csv and the raw JSON record exploration length, entry into commitment, the chosen arm, and correctness when commitment occurs. UCB records forced selections, threshold nonexistence and any odd last pull. uniINF records skipped and clipped observations and final S. All numerical warnings and failures are retained. No failures are replaced by arbitrary actions.

The supplied seven positive-mean benchmarks all violate the common tail-sign assumption at M=0. The nonpositive controls, when configured, provide complementary favorable cases. The AdaR-UCB guard discrepancy is resolved explicitly in IMPLEMENTATION_NOTES.md.

Use paired_differences.csv for paired contrasts within an instance and horizon; no raw regret is pooled across instances. Practical ETC curves, if selected, are named practical and dashed. Theoretical constants remain the principal configuration.
