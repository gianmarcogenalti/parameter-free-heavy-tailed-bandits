# Campaign results

Completed 4320/4320 configured runs; failures: 0.

Intervals are mean +/- 1.96 sample SD / sqrt(n), using independent repetitions. For n=1 no interval is reported. Missing/failed runs are counted in summary.csv. These are finite-horizon results; empirical growth does not establish asymptotic exponents.

All rewards use fixed distributions across horizons. Horizon runs are independent. Within each horizon/repetition, per-arm observations are paired across algorithms.

## Assumption audit

- **P1**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **P2**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=0.4 has a finite raw moment on every arm.
- **P3**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **S1**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=0.4 has a finite raw moment on every arm.
- **S2**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **R1**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **R2**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **C1**: established; Symmetric unimodal density shifted to nonpositive location has f(-x)>=f(x), x>0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **C2**: established; An optimal arm has nonpositive support. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.

## Results at T=100,000

| Instance | Algorithm | Successful / expected | Regret mean [95% CI] | Optimal-pull fraction |
|---|---|---:|---:|---:|
| P1 | AdaR-ETC known epsilon (theoretical) | 30 / 30 | 819.50 [819.50, 819.50] | 0.984 |
| P1 | AdaR-ETC order-free (theoretical) | 30 / 30 | 819.50 [819.50, 819.50] | 0.984 |
| P1 | AdaR-UCB | 30 / 30 | 1105.57 [1101.16, 1109.98] | 0.978 |
| P1 | uniINF | 30 / 30 | 21685.43 [12683.34, 30687.52] | 0.566 |
| P2 | AdaR-ETC known epsilon (theoretical) | 30 / 30 | 44587.07 [40483.30, 48690.83] | 0.108 |
| P2 | AdaR-ETC order-free (theoretical) | 30 / 30 | 49180.00 [49180.00, 49180.00] | 0.016 |
| P2 | AdaR-UCB | 30 / 30 | 49810.00 [49810.00, 49810.00] | 0.004 |
| P2 | uniINF | 30 / 30 | 9.47 [8.44, 10.49] | 1.000 |
| P3 | AdaR-ETC known epsilon (theoretical) | 30 / 30 | 2458.50 [2458.50, 2458.50] | 0.984 |
| P3 | AdaR-ETC order-free (theoretical) | 30 / 30 | 2458.50 [2458.50, 2458.50] | 0.984 |
| P3 | AdaR-UCB | 30 / 30 | 149430.00 [149430.00, 149430.00] | 0.004 |
| P3 | uniINF | 30 / 30 | 39.50 [36.12, 42.88] | 1.000 |
| S1 | AdaR-ETC known epsilon (theoretical) | 30 / 30 | 1199.50 [1199.50, 1199.50] | 0.952 |
| S1 | AdaR-ETC order-free (theoretical) | 30 / 30 | 409.75 [409.75, 409.75] | 0.984 |
| S1 | AdaR-UCB | 30 / 30 | 8365.00 [4108.26, 12621.74] | 0.665 |
| S1 | uniINF | 30 / 30 | 61.52 [51.25, 71.80] | 0.998 |
| S2 | AdaR-ETC known epsilon (theoretical) | 30 / 30 | 409.75 [409.75, 409.75] | 0.984 |
| S2 | AdaR-ETC order-free (theoretical) | 30 / 30 | 409.75 [409.75, 409.75] | 0.984 |
| S2 | AdaR-UCB | 30 / 30 | 10846.00 [6371.35, 15320.65] | 0.566 |
| S2 | uniINF | 30 / 30 | 53.40 [39.85, 66.95] | 0.998 |
| R1 | AdaR-ETC known epsilon (theoretical) | 30 / 30 | 49180.00 [49180.00, 49180.00] | 0.016 |
| R1 | AdaR-ETC order-free (theoretical) | 30 / 30 | 49180.00 [49180.00, 49180.00] | 0.016 |
| R1 | AdaR-UCB | 30 / 30 | 190.00 [190.00, 190.00] | 0.996 |
| R1 | uniINF | 30 / 30 | 49980.58 [49979.53, 49981.63] | 0.000 |
| R2 | AdaR-ETC known epsilon (theoretical) | 30 / 30 | 819.50 [819.50, 819.50] | 0.984 |
| R2 | AdaR-ETC order-free (theoretical) | 30 / 30 | 819.50 [819.50, 819.50] | 0.984 |
| R2 | AdaR-UCB | 30 / 30 | 42076.20 [41620.13, 42532.27] | 0.158 |
| R2 | uniINF | 30 / 30 | 19.27 [17.90, 20.63] | 1.000 |
| C1 | AdaR-ETC known epsilon (theoretical) | 30 / 30 | 409.75 [409.75, 409.75] | 0.984 |
| C1 | AdaR-ETC order-free (theoretical) | 30 / 30 | 409.75 [409.75, 409.75] | 0.984 |
| C1 | AdaR-UCB | 30 / 30 | 5048.75 [4867.67, 5229.83] | 0.798 |
| C1 | uniINF | 30 / 30 | 436.51 [411.71, 461.31] | 0.983 |
| C2 | AdaR-ETC known epsilon (theoretical) | 30 / 30 | 49180.00 [49180.00, 49180.00] | 0.016 |
| C2 | AdaR-ETC order-free (theoretical) | 30 / 30 | 49180.00 [49180.00, 49180.00] | 0.016 |
| C2 | AdaR-UCB | 30 / 30 | 49782.20 [49775.77, 49788.63] | 0.004 |
| C2 | uniINF | 30 / 30 | 49354.47 [49333.89, 49375.05] | 0.013 |

## Diagnostics and limitations

For every ETC run, runs.csv and the raw JSON record exploration length, entry into commitment, the chosen arm, and correctness when commitment occurs. UCB records forced selections, threshold nonexistence and any odd last pull. uniINF records skipped and clipped observations and final S. All numerical warnings and failures are retained. No failures are replaced by arbitrary actions.

The supplied seven positive-mean benchmarks all violate the common tail-sign assumption at M=0. The nonpositive controls, when configured, provide complementary favorable cases. The AdaR-UCB guard discrepancy is resolved explicitly in IMPLEMENTATION_NOTES.md.

Use paired_differences.csv for paired contrasts within an instance and horizon; no raw regret is pooled across instances. Practical ETC curves, if selected, are named practical and dashed. Theoretical constants remain the principal configuration.
