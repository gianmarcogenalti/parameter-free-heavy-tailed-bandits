# Campaign results

Completed 8000/8000 configured runs; failures: 0.

Intervals are mean +/- 1.96 sample SD / sqrt(n), using independent repetitions. For n=1 no interval is reported. Missing/failed runs are counted in summary.csv. These are finite-horizon results; empirical growth does not establish asymptotic exponents.

All rewards use fixed distributions across horizons. Horizon runs are independent. Within each horizon/repetition, per-arm observations are paired across algorithms.

## Assumption audit

- **Z_a3_s100**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **P_a3_b5**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **S_df3_mu5**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **S_df1p5_mu2**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=0.4 has a finite raw moment on every arm.
- **B_p0p01_b5_a50**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.

## Results at T=100,000

| Instance | Algorithm | Successful / expected | Regret mean [95% CI] | Optimal-pull fraction |
|---|---|---:|---:|---:|
| Z_a3_s100 | AdaR-ETC known epsilon (theoretical) | 100 / 100 | 245850.00 [245850.00, 245850.00] | 0.984 |
| Z_a3_s100 | AdaR-ETC order-free (theoretical) | 100 / 100 | 245850.00 [245850.00, 245850.00] | 0.984 |
| Z_a3_s100 | AdaR-UCB | 100 / 100 | 14943000.00 [14943000.00, 14943000.00] | 0.004 |
| Z_a3_s100 | uniINF | 100 / 100 | 437842.50 [435561.40, 440123.60] | 0.971 |
| P_a3_b5 | AdaR-ETC known epsilon (theoretical) | 100 / 100 | 819.50 [819.50, 819.50] | 0.984 |
| P_a3_b5 | AdaR-ETC order-free (theoretical) | 100 / 100 | 819.50 [819.50, 819.50] | 0.984 |
| P_a3_b5 | AdaR-UCB | 100 / 100 | 11466.32 [11451.26, 11481.38] | 0.771 |
| P_a3_b5 | uniINF | 100 / 100 | 49786.22 [49784.89, 49787.55] | 0.004 |
| S_df3_mu5 | AdaR-ETC known epsilon (theoretical) | 100 / 100 | 819.50 [819.50, 819.50] | 0.984 |
| S_df3_mu5 | AdaR-ETC order-free (theoretical) | 100 / 100 | 819.50 [819.50, 819.50] | 0.984 |
| S_df3_mu5 | AdaR-UCB | 100 / 100 | 22519.00 [17656.24, 27381.76] | 0.550 |
| S_df3_mu5 | uniINF | 100 / 100 | 29998.31 [25177.93, 34818.69] | 0.400 |
| S_df1p5_mu2 | AdaR-ETC known epsilon (theoretical) | 100 / 100 | 2399.00 [2399.00, 2399.00] | 0.952 |
| S_df1p5_mu2 | AdaR-ETC order-free (theoretical) | 100 / 100 | 819.50 [819.50, 819.50] | 0.984 |
| S_df1p5_mu2 | AdaR-UCB | 100 / 100 | 21526.60 [16687.47, 26365.73] | 0.569 |
| S_df1p5_mu2 | uniINF | 100 / 100 | 26497.38 [21584.53, 31410.24] | 0.470 |
| B_p0p01_b5_a50 | AdaR-ETC known epsilon (theoretical) | 100 / 100 | 1639.00 [1639.00, 1639.00] | 0.984 |
| B_p0p01_b5_a50 | AdaR-ETC order-free (theoretical) | 100 / 100 | 1639.00 [1639.00, 1639.00] | 0.984 |
| B_p0p01_b5_a50 | AdaR-UCB | 100 / 100 | 5702.16 [5667.12, 5737.20] | 0.943 |
| B_p0p01_b5_a50 | uniINF | 100 / 100 | 99678.90 [99676.17, 99681.63] | 0.003 |

## Diagnostics and limitations

For every ETC run, runs.csv and the raw JSON record exploration length, entry into commitment, the chosen arm, and correctness when commitment occurs. UCB records forced selections, threshold nonexistence and any odd last pull. uniINF records skipped and clipped observations and final S. All numerical warnings and failures are retained. No failures are replaced by arbitrary actions.

The supplied seven positive-mean benchmarks all violate the common tail-sign assumption at M=0. The nonpositive controls, when configured, provide complementary favorable cases. The AdaR-UCB guard discrepancy is resolved explicitly in IMPLEMENTATION_NOTES.md.

Use paired_differences.csv for paired contrasts within an instance and horizon; no raw regret is pooled across instances. Practical ETC curves, if selected, are named practical and dashed. Theoretical constants remain the principal configuration.
