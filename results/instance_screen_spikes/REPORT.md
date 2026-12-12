# Campaign results

Completed 720/720 configured runs; failures: 0.

Intervals are mean +/- 1.96 sample SD / sqrt(n), using independent repetitions. For n=1 no interval is reported. Missing/failed runs are counted in summary.csv. These are finite-horizon results; empirical growth does not establish asymptotic exponents.

All rewards use fixed distributions across horizons. Horizon runs are independent. Within each horizon/repetition, per-arm observations are paired across algorithms.

## Assumption audit

- **F_p0p6_b0**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **F_p0p6_b2**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **F_p0p6_b10**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **F_p0p8_b0**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **F_p0p8_b2**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **F_p0p8_b10**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **F_p0p9_b0**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **F_p0p9_b2**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **F_p0p9_b10**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **B_p0p01_b2_a50**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **B_p0p01_b2_a150**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **B_p0p01_b5_a50**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **B_p0p01_b5_a150**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **B_p0p01_b10_a50**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **B_p0p01_b10_a150**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.

## Results at T=50,000

| Instance | Algorithm | Successful / expected | Regret mean [95% CI] | Optimal-pull fraction |
|---|---|---:|---:|---:|
| F_p0p6_b0 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 448.40 [448.40, 448.40] | 0.978 |
| F_p0p6_b0 | AdaR-ETC order-free (theoretical) | 6 / 6 | 448.40 [448.40, 448.40] | 0.978 |
| F_p0p6_b0 | AdaR-UCB | 6 / 6 | 1761.87 [1731.01, 1792.73] | 0.912 |
| F_p0p6_b0 | uniINF | 6 / 6 | 19993.13 [19992.20, 19994.07] | 0.000 |
| F_p0p6_b2 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 448.40 [448.40, 448.40] | 0.978 |
| F_p0p6_b2 | AdaR-ETC order-free (theoretical) | 6 / 6 | 448.40 [448.40, 448.40] | 0.978 |
| F_p0p6_b2 | AdaR-UCB | 6 / 6 | 10005.60 [8288.29, 11722.91] | 0.500 |
| F_p0p6_b2 | uniINF | 6 / 6 | 5.93 [4.60, 7.27] | 1.000 |
| F_p0p6_b10 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 448.40 [448.40, 448.40] | 0.978 |
| F_p0p6_b10 | AdaR-ETC order-free (theoretical) | 6 / 6 | 448.40 [448.40, 448.40] | 0.978 |
| F_p0p6_b10 | AdaR-UCB | 6 / 6 | 7534.13 [7490.74, 7577.53] | 0.623 |
| F_p0p6_b10 | uniINF | 6 / 6 | 228.13 [218.80, 237.46] | 0.989 |
| F_p0p8_b0 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 448.40 [448.40, 448.40] | 0.978 |
| F_p0p8_b0 | AdaR-ETC order-free (theoretical) | 6 / 6 | 448.40 [448.40, 448.40] | 0.978 |
| F_p0p8_b0 | AdaR-UCB | 6 / 6 | 3001.07 [2954.88, 3047.26] | 0.850 |
| F_p0p8_b0 | uniINF | 6 / 6 | 19939.53 [19934.66, 19944.41] | 0.003 |
| F_p0p8_b2 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 448.40 [448.40, 448.40] | 0.978 |
| F_p0p8_b2 | AdaR-ETC order-free (theoretical) | 6 / 6 | 448.40 [448.40, 448.40] | 0.978 |
| F_p0p8_b2 | AdaR-UCB | 6 / 6 | 19857.60 [19857.60, 19857.60] | 0.007 |
| F_p0p8_b2 | uniINF | 6 / 6 | 8.27 [6.68, 9.86] | 1.000 |
| F_p0p8_b10 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 448.40 [448.40, 448.40] | 0.978 |
| F_p0p8_b10 | AdaR-ETC order-free (theoretical) | 6 / 6 | 448.40 [448.40, 448.40] | 0.978 |
| F_p0p8_b10 | AdaR-UCB | 6 / 6 | 7805.33 [7768.16, 7842.51] | 0.610 |
| F_p0p8_b10 | uniINF | 6 / 6 | 231.73 [226.79, 236.68] | 0.988 |
| F_p0p9_b0 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 448.40 [448.40, 448.40] | 0.978 |
| F_p0p9_b0 | AdaR-ETC order-free (theoretical) | 6 / 6 | 448.40 [448.40, 448.40] | 0.978 |
| F_p0p9_b0 | AdaR-UCB | 6 / 6 | 3706.40 [3692.80, 3720.00] | 0.815 |
| F_p0p9_b0 | uniINF | 6 / 6 | 19922.53 [19918.49, 19926.58] | 0.004 |
| F_p0p9_b2 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 448.40 [448.40, 448.40] | 0.978 |
| F_p0p9_b2 | AdaR-ETC order-free (theoretical) | 6 / 6 | 448.40 [448.40, 448.40] | 0.978 |
| F_p0p9_b2 | AdaR-UCB | 6 / 6 | 19857.60 [19857.60, 19857.60] | 0.007 |
| F_p0p9_b2 | uniINF | 6 / 6 | 13.73 [9.64, 17.83] | 0.999 |
| F_p0p9_b10 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 448.40 [448.40, 448.40] | 0.978 |
| F_p0p9_b10 | AdaR-ETC order-free (theoretical) | 6 / 6 | 448.40 [448.40, 448.40] | 0.978 |
| F_p0p9_b10 | AdaR-UCB | 6 / 6 | 7982.00 [7949.29, 8014.71] | 0.601 |
| F_p0p9_b10 | uniINF | 6 / 6 | 235.73 [231.93, 239.53] | 0.988 |
| B_p0p01_b2_a50 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 1121.00 [1121.00, 1121.00] | 0.978 |
| B_p0p01_b2_a50 | AdaR-ETC order-free (theoretical) | 6 / 6 | 1121.00 [1121.00, 1121.00] | 0.978 |
| B_p0p01_b2_a50 | AdaR-UCB | 6 / 6 | 1542.67 [1486.51, 1598.83] | 0.969 |
| B_p0p01_b2_a50 | uniINF | 6 / 6 | 33324.67 [12680.98, 53968.35] | 0.334 |
| B_p0p01_b2_a150 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 2242.00 [2242.00, 2242.00] | 0.978 |
| B_p0p01_b2_a150 | AdaR-ETC order-free (theoretical) | 6 / 6 | 2242.00 [2242.00, 2242.00] | 0.978 |
| B_p0p01_b2_a150 | AdaR-UCB | 6 / 6 | 3252.00 [3031.62, 3472.38] | 0.967 |
| B_p0p01_b2_a150 | uniINF | 6 / 6 | 83298.00 [50657.73, 115938.27] | 0.167 |
| B_p0p01_b5_a50 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 1121.00 [1121.00, 1121.00] | 0.978 |
| B_p0p01_b5_a50 | AdaR-ETC order-free (theoretical) | 6 / 6 | 1121.00 [1121.00, 1121.00] | 0.978 |
| B_p0p01_b5_a50 | AdaR-UCB | 6 / 6 | 4444.00 [4159.11, 4728.89] | 0.911 |
| B_p0p01_b5_a50 | uniINF | 6 / 6 | 49699.50 [49691.49, 49707.51] | 0.006 |
| B_p0p01_b5_a150 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 2242.00 [2242.00, 2242.00] | 0.978 |
| B_p0p01_b5_a150 | AdaR-ETC order-free (theoretical) | 6 / 6 | 2242.00 [2242.00, 2242.00] | 0.978 |
| B_p0p01_b5_a150 | AdaR-UCB | 6 / 6 | 7825.33 [7498.55, 8152.11] | 0.922 |
| B_p0p01_b5_a150 | uniINF | 6 / 6 | 99398.67 [99375.66, 99421.67] | 0.006 |
| B_p0p01_b10_a50 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 1121.00 [1121.00, 1121.00] | 0.978 |
| B_p0p01_b10_a50 | AdaR-ETC order-free (theoretical) | 6 / 6 | 1121.00 [1121.00, 1121.00] | 0.978 |
| B_p0p01_b10_a50 | AdaR-UCB | 6 / 6 | 9276.33 [9158.69, 9393.97] | 0.814 |
| B_p0p01_b10_a50 | uniINF | 6 / 6 | 49434.50 [49420.39, 49448.61] | 0.011 |
| B_p0p01_b10_a150 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 2242.00 [2242.00, 2242.00] | 0.978 |
| B_p0p01_b10_a150 | AdaR-ETC order-free (theoretical) | 6 / 6 | 2242.00 [2242.00, 2242.00] | 0.978 |
| B_p0p01_b10_a150 | AdaR-UCB | 6 / 6 | 11796.67 [11602.30, 11991.03] | 0.882 |
| B_p0p01_b10_a150 | uniINF | 6 / 6 | 98891.33 [98846.23, 98936.44] | 0.011 |

## Diagnostics and limitations

For every ETC run, runs.csv and the raw JSON record exploration length, entry into commitment, the chosen arm, and correctness when commitment occurs. UCB records forced selections, threshold nonexistence and any odd last pull. uniINF records skipped and clipped observations and final S. All numerical warnings and failures are retained. No failures are replaced by arbitrary actions.

The supplied seven positive-mean benchmarks all violate the common tail-sign assumption at M=0. The nonpositive controls, when configured, provide complementary favorable cases. The AdaR-UCB guard discrepancy is resolved explicitly in IMPLEMENTATION_NOTES.md.

Use paired_differences.csv for paired contrasts within an instance and horizon; no raw regret is pooled across instances. Practical ETC curves, if selected, are named practical and dashed. Theoretical constants remain the principal configuration.
