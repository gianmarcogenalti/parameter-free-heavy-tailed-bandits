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
| P1 | AdaR-ETC known epsilon (practical) | 6 / 6 | 87.50 [87.50, 87.50] | 0.983 |
| P1 | AdaR-ETC order-free (practical) | 6 / 6 | 87.50 [87.50, 87.50] | 0.983 |
| P2 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 4509.50 [4509.50, 4509.50] | 0.098 |
| P2 | AdaR-ETC order-free (theoretical) | 6 / 6 | 4740.00 [4740.00, 4740.00] | 0.052 |
| P2 | AdaR-ETC known epsilon (practical) | 6 / 6 | 4031.33 [2530.63, 5532.04] | 0.194 |
| P2 | AdaR-ETC order-free (practical) | 6 / 6 | 3303.83 [1310.33, 5297.34] | 0.339 |
| P3 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 778.50 [778.50, 778.50] | 0.948 |
| P3 | AdaR-ETC order-free (theoretical) | 6 / 6 | 778.50 [778.50, 778.50] | 0.948 |
| P3 | AdaR-ETC known epsilon (practical) | 6 / 6 | 262.50 [262.50, 262.50] | 0.983 |
| P3 | AdaR-ETC order-free (practical) | 6 / 6 | 262.50 [262.50, 262.50] | 0.983 |
| S1 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 245.00 [245.00, 245.00] | 0.902 |
| S1 | AdaR-ETC order-free (theoretical) | 6 / 6 | 129.75 [129.75, 129.75] | 0.948 |
| S1 | AdaR-ETC known epsilon (practical) | 6 / 6 | 101.50 [101.50, 101.50] | 0.959 |
| S1 | AdaR-ETC order-free (practical) | 6 / 6 | 847.83 [-148.92, 1844.59] | 0.661 |
| S2 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 503.12 [-228.69, 1234.94] | 0.799 |
| S2 | AdaR-ETC order-free (theoretical) | 6 / 6 | 503.12 [-228.69, 1234.94] | 0.799 |
| S2 | AdaR-ETC known epsilon (practical) | 6 / 6 | 445.79 [-342.21, 1233.79] | 0.822 |
| S2 | AdaR-ETC order-free (practical) | 6 / 6 | 445.79 [-342.21, 1233.79] | 0.822 |
| R1 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 4740.00 [4740.00, 4740.00] | 0.052 |
| R1 | AdaR-ETC order-free (theoretical) | 6 / 6 | 4740.00 [4740.00, 4740.00] | 0.052 |
| R1 | AdaR-ETC known epsilon (practical) | 6 / 6 | 4912.00 [4912.00, 4912.00] | 0.018 |
| R1 | AdaR-ETC order-free (practical) | 6 / 6 | 4912.00 [4912.00, 4912.00] | 0.018 |
| R2 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 259.50 [259.50, 259.50] | 0.948 |
| R2 | AdaR-ETC order-free (theoretical) | 6 / 6 | 259.50 [259.50, 259.50] | 0.948 |
| R2 | AdaR-ETC known epsilon (practical) | 6 / 6 | 87.50 [87.50, 87.50] | 0.983 |
| R2 | AdaR-ETC order-free (practical) | 6 / 6 | 87.50 [87.50, 87.50] | 0.983 |
| C1 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 129.75 [129.75, 129.75] | 0.948 |
| C1 | AdaR-ETC order-free (theoretical) | 6 / 6 | 129.75 [129.75, 129.75] | 0.948 |
| C1 | AdaR-ETC known epsilon (practical) | 6 / 6 | 43.75 [43.75, 43.75] | 0.983 |
| C1 | AdaR-ETC order-free (practical) | 6 / 6 | 43.75 [43.75, 43.75] | 0.983 |
| C2 | AdaR-ETC known epsilon (theoretical) | 6 / 6 | 4740.00 [4740.00, 4740.00] | 0.052 |
| C2 | AdaR-ETC order-free (theoretical) | 6 / 6 | 4740.00 [4740.00, 4740.00] | 0.052 |
| C2 | AdaR-ETC known epsilon (practical) | 6 / 6 | 4912.00 [4912.00, 4912.00] | 0.018 |
| C2 | AdaR-ETC order-free (practical) | 6 / 6 | 4912.00 [4912.00, 4912.00] | 0.018 |

## Diagnostics and limitations

For every ETC run, runs.csv and the raw JSON record exploration length, entry into commitment, the chosen arm, and correctness when commitment occurs. UCB records forced selections, threshold nonexistence and any odd last pull. uniINF records skipped and clipped observations and final S. All numerical warnings and failures are retained. No failures are replaced by arbitrary actions.

The supplied seven positive-mean benchmarks all violate the common tail-sign assumption at M=0. The nonpositive controls, when configured, provide complementary favorable cases. The AdaR-UCB guard discrepancy is resolved explicitly in IMPLEMENTATION_NOTES.md.

Use paired_differences.csv for paired contrasts within an instance and horizon; no raw regret is pooled across instances. Practical ETC curves, if selected, are named practical and dashed. Theoretical constants remain the principal configuration.
