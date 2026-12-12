# Campaign results

Completed 432/432 configured runs; failures: 0.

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

## Results at T=10,000

| Instance | Algorithm | Successful / expected | Regret mean [95% CI] | Optimal-pull fraction |
|---|---|---:|---:|---:|
| P1 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 259.50 [259.50, 259.50] | 0.948 |
| P1 | AdaR-ETC order-free (theoretical) | 6 / 6 | 259.50 [259.50, 259.50] | 0.948 |
| P1 | AdaR-UCB | 6 / 6 | 386.67 [375.83, 397.50] | 0.923 |
| P1 | uniINF | 6 / 6 | 3313.67 [1272.95, 5354.38] | 0.337 |
| P2 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 4509.50 [4509.50, 4509.50] | 0.098 |
| P2 | AdaR-ETC order-free (theoretical) | 6 / 6 | 4740.00 [4740.00, 4740.00] | 0.052 |
| P2 | AdaR-UCB | 6 / 6 | 4851.00 [4851.00, 4851.00] | 0.030 |
| P2 | uniINF | 6 / 6 | 7.83 [6.09, 9.58] | 0.998 |
| P3 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 778.50 [778.50, 778.50] | 0.948 |
| P3 | AdaR-ETC order-free (theoretical) | 6 / 6 | 778.50 [778.50, 778.50] | 0.948 |
| P3 | AdaR-UCB | 6 / 6 | 14553.00 [14553.00, 14553.00] | 0.030 |
| P3 | uniINF | 6 / 6 | 28.25 [17.24, 39.26] | 0.998 |
| S1 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 245.00 [245.00, 245.00] | 0.902 |
| S1 | AdaR-ETC order-free (theoretical) | 6 / 6 | 129.75 [129.75, 129.75] | 0.948 |
| S1 | AdaR-UCB | 6 / 6 | 858.17 [-113.28, 1829.61] | 0.657 |
| S1 | uniINF | 6 / 6 | 89.04 [9.56, 168.53] | 0.964 |
| S2 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 503.12 [-228.69, 1234.94] | 0.799 |
| S2 | AdaR-ETC order-free (theoretical) | 6 / 6 | 503.12 [-228.69, 1234.94] | 0.799 |
| S2 | AdaR-UCB | 6 / 6 | 1641.83 [670.39, 2613.28] | 0.343 |
| S2 | uniINF | 6 / 6 | 42.96 [26.41, 59.51] | 0.983 |
| R1 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 4740.00 [4740.00, 4740.00] | 0.052 |
| R1 | AdaR-ETC order-free (theoretical) | 6 / 6 | 4740.00 [4740.00, 4740.00] | 0.052 |
| R1 | AdaR-UCB | 6 / 6 | 0.00 [0.00, 0.00] | 1.000 |
| R1 | uniINF | 6 / 6 | 4985.83 [4983.07, 4988.60] | 0.003 |
| R2 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 259.50 [259.50, 259.50] | 0.948 |
| R2 | AdaR-ETC order-free (theoretical) | 6 / 6 | 259.50 [259.50, 259.50] | 0.948 |
| R2 | AdaR-UCB | 6 / 6 | 4851.00 [4851.00, 4851.00] | 0.030 |
| R2 | uniINF | 6 / 6 | 14.00 [12.27, 15.73] | 0.997 |
| C1 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 129.75 [129.75, 129.75] | 0.948 |
| C1 | AdaR-ETC order-free (theoretical) | 6 / 6 | 129.75 [129.75, 129.75] | 0.948 |
| C1 | AdaR-UCB | 6 / 6 | 1250.00 [219.63, 2280.37] | 0.500 |
| C1 | uniINF | 6 / 6 | 264.58 [227.12, 302.05] | 0.894 |
| C2 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 4740.00 [4740.00, 4740.00] | 0.052 |
| C2 | AdaR-ETC order-free (theoretical) | 6 / 6 | 4740.00 [4740.00, 4740.00] | 0.052 |
| C2 | AdaR-UCB | 6 / 6 | 4851.00 [4851.00, 4851.00] | 0.030 |
| C2 | uniINF | 6 / 6 | 4958.50 [4955.19, 4961.81] | 0.008 |

## Diagnostics and limitations

For every ETC run, runs.csv and the raw JSON record exploration length, entry into commitment, the chosen arm, and correctness when commitment occurs. UCB records forced selections, threshold nonexistence and any odd last pull. uniINF records skipped and clipped observations and final S. All numerical warnings and failures are retained. No failures are replaced by arbitrary actions.

The supplied seven positive-mean benchmarks all violate the common tail-sign assumption at M=0. The nonpositive controls, when configured, provide complementary favorable cases. The AdaR-UCB guard discrepancy is resolved explicitly in IMPLEMENTATION_NOTES.md.

Use paired_differences.csv for paired contrasts within an instance and horizon; no raw regret is pooled across instances. Practical ETC curves, if selected, are named practical and dashed. Theoretical constants remain the principal configuration.
