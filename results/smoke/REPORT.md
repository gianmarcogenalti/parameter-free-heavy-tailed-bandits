# Campaign results

Completed 144/144 configured runs; failures: 0.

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

## Results at T=2,000

| Instance | Algorithm | Successful / expected | Regret mean [95% CI] | Optimal-pull fraction |
|---|---|---:|---:|---:|
| P1 | AdaR-ETC known epsilon (theoretical) | 2 / 2 | 144.00 [144.00, 144.00] | 0.856 |
| P1 | AdaR-ETC order-free (theoretical) | 2 / 2 | 144.00 [144.00, 144.00] | 0.856 |
| P1 | AdaR-UCB | 2 / 2 | 239.50 [203.24, 275.76] | 0.760 |
| P1 | uniINF | 2 / 2 | 33.00 [9.48, 56.52] | 0.967 |
| P2 | AdaR-ETC known epsilon (theoretical) | 2 / 2 | 798.00 [798.00, 798.00] | 0.202 |
| P2 | AdaR-ETC order-free (theoretical) | 2 / 2 | 856.00 [856.00, 856.00] | 0.144 |
| P2 | AdaR-UCB | 2 / 2 | 879.00 [879.00, 879.00] | 0.121 |
| P2 | uniINF | 2 / 2 | 7.75 [7.26, 8.24] | 0.992 |
| P3 | AdaR-ETC known epsilon (theoretical) | 2 / 2 | 432.00 [432.00, 432.00] | 0.856 |
| P3 | AdaR-ETC order-free (theoretical) | 2 / 2 | 432.00 [432.00, 432.00] | 0.856 |
| P3 | AdaR-UCB | 2 / 2 | 2637.00 [2637.00, 2637.00] | 0.121 |
| P3 | uniINF | 2 / 2 | 26.25 [13.02, 39.48] | 0.991 |
| S1 | AdaR-ETC known epsilon (theoretical) | 2 / 2 | 100.75 [100.75, 100.75] | 0.798 |
| S1 | AdaR-ETC order-free (theoretical) | 2 / 2 | 72.00 [72.00, 72.00] | 0.856 |
| S1 | AdaR-UCB | 2 / 2 | 250.00 [-121.42, 621.42] | 0.500 |
| S1 | uniINF | 2 / 2 | 23.62 [5.74, 41.51] | 0.953 |
| S2 | AdaR-ETC known epsilon (theoretical) | 2 / 2 | 72.00 [72.00, 72.00] | 0.856 |
| S2 | AdaR-ETC order-free (theoretical) | 2 / 2 | 72.00 [72.00, 72.00] | 0.856 |
| S2 | AdaR-UCB | 2 / 2 | 250.00 [-121.42, 621.42] | 0.500 |
| S2 | uniINF | 2 / 2 | 24.38 [20.21, 28.54] | 0.951 |
| R1 | AdaR-ETC known epsilon (theoretical) | 2 / 2 | 856.00 [856.00, 856.00] | 0.144 |
| R1 | AdaR-ETC order-free (theoretical) | 2 / 2 | 856.00 [856.00, 856.00] | 0.144 |
| R1 | AdaR-UCB | 2 / 2 | 0.00 [0.00, 0.00] | 1.000 |
| R1 | uniINF | 2 / 2 | 992.25 [991.76, 992.74] | 0.008 |
| R2 | AdaR-ETC known epsilon (theoretical) | 2 / 2 | 144.00 [144.00, 144.00] | 0.856 |
| R2 | AdaR-ETC order-free (theoretical) | 2 / 2 | 144.00 [144.00, 144.00] | 0.856 |
| R2 | AdaR-UCB | 2 / 2 | 879.00 [879.00, 879.00] | 0.121 |
| R2 | uniINF | 2 / 2 | 16.00 [13.06, 18.94] | 0.984 |
| C1 | AdaR-ETC known epsilon (theoretical) | 2 / 2 | 72.00 [72.00, 72.00] | 0.856 |
| C1 | AdaR-ETC order-free (theoretical) | 2 / 2 | 72.00 [72.00, 72.00] | 0.856 |
| C1 | AdaR-UCB | 2 / 2 | 439.50 [439.50, 439.50] | 0.121 |
| C1 | uniINF | 2 / 2 | 101.75 [2.28, 201.22] | 0.796 |
| C2 | AdaR-ETC known epsilon (theoretical) | 2 / 2 | 856.00 [856.00, 856.00] | 0.144 |
| C2 | AdaR-ETC order-free (theoretical) | 2 / 2 | 856.00 [856.00, 856.00] | 0.144 |
| C2 | AdaR-UCB | 2 / 2 | 879.00 [879.00, 879.00] | 0.121 |
| C2 | uniINF | 2 / 2 | 985.25 [983.78, 986.72] | 0.015 |

## Diagnostics and limitations

For every ETC run, runs.csv and the raw JSON record exploration length, entry into commitment, the chosen arm, and correctness when commitment occurs. UCB records forced selections, threshold nonexistence and any odd last pull. uniINF records skipped and clipped observations and final S. All numerical warnings and failures are retained. No failures are replaced by arbitrary actions.

The supplied seven positive-mean benchmarks all violate the common tail-sign assumption at M=0. The nonpositive controls, when configured, provide complementary favorable cases. The AdaR-UCB guard discrepancy is resolved explicitly in IMPLEMENTATION_NOTES.md.

Use paired_differences.csv for paired contrasts within an instance and horizon; no raw regret is pooled across instances. Practical ETC curves, if selected, are named practical and dashed. Theoretical constants remain the principal configuration.
