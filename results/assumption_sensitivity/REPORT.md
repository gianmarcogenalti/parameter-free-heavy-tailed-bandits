# Campaign results

Completed 600/600 configured runs; failures: 0.

Intervals are mean +/- 1.96 sample SD / sqrt(n), using independent repetitions. For n=1 no interval is reported. Missing/failed runs are counted in summary.csv. These are finite-horizon results; empirical growth does not establish asymptotic exponents.

All rewards use fixed distributions across horizons. Horizon runs are independent. Within each horizon/repetition, per-arm observations are paired across algorithms.

## Assumption audit

- **Z_a3_s100_original**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **Z_a3_s100_reversed**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **P_a3_b5_original**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **P_a3_b5_reversed**: violated; Optimal mean > 0 violates the tail-sign inequality at M=0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.

## Results at T=100,000

| Instance | Algorithm | Successful / expected | Regret mean [95% CI] | Optimal-pull fraction |
|---|---|---:|---:|---:|
| Z_a3_s100_original | AdaR-ETC known epsilon (theoretical) | 30 / 30 | 245850.00 [245850.00, 245850.00] | 0.984 |
| Z_a3_s100_original | AdaR-ETC order-free (theoretical) | 30 / 30 | 245850.00 [245850.00, 245850.00] | 0.984 |
| Z_a3_s100_original | AdaR-UCB | 30 / 30 | 14943000.00 [14943000.00, 14943000.00] | 0.004 |
| Z_a3_s100_original | uniINF | 30 / 30 | 438330.00 [434577.45, 442082.55] | 0.971 |
| Z_a3_s100_original | AdaR-UCB (random ties) | 30 / 30 | 14943000.00 [14943000.00, 14943000.00] | 0.004 |
| Z_a3_s100_reversed | AdaR-ETC known epsilon (theoretical) | 30 / 30 | 246000.00 [246000.00, 246000.00] | 0.984 |
| Z_a3_s100_reversed | AdaR-ETC order-free (theoretical) | 30 / 30 | 246000.00 [246000.00, 246000.00] | 0.984 |
| Z_a3_s100_reversed | AdaR-UCB | 30 / 30 | 15000000.00 [15000000.00, 15000000.00] | 0.000 |
| Z_a3_s100_reversed | uniINF | 30 / 30 | 437495.00 [432405.67, 442584.33] | 0.971 |
| Z_a3_s100_reversed | AdaR-UCB (random ties) | 30 / 30 | 14943000.00 [14943000.00, 14943000.00] | 0.004 |
| P_a3_b5_original | AdaR-ETC known epsilon (theoretical) | 30 / 30 | 819.50 [819.50, 819.50] | 0.984 |
| P_a3_b5_original | AdaR-ETC order-free (theoretical) | 30 / 30 | 819.50 [819.50, 819.50] | 0.984 |
| P_a3_b5_original | AdaR-UCB | 30 / 30 | 11473.40 [11446.29, 11500.51] | 0.771 |
| P_a3_b5_original | uniINF | 30 / 30 | 49786.28 [49783.60, 49788.97] | 0.004 |
| P_a3_b5_original | AdaR-UCB (random ties) | 30 / 30 | 11473.40 [11446.29, 11500.51] | 0.771 |
| P_a3_b5_reversed | AdaR-ETC known epsilon (theoretical) | 30 / 30 | 820.00 [820.00, 820.00] | 0.984 |
| P_a3_b5_reversed | AdaR-ETC order-free (theoretical) | 30 / 30 | 820.00 [820.00, 820.00] | 0.984 |
| P_a3_b5_reversed | AdaR-UCB | 30 / 30 | 11470.03 [11445.57, 11494.50] | 0.771 |
| P_a3_b5_reversed | uniINF | 30 / 30 | 49786.55 [49784.48, 49788.62] | 0.004 |
| P_a3_b5_reversed | AdaR-UCB (random ties) | 30 / 30 | 11470.03 [11445.57, 11494.50] | 0.771 |

## Diagnostics and limitations

For every ETC run, runs.csv and the raw JSON record exploration length, entry into commitment, the chosen arm, and correctness when commitment occurs. UCB records forced selections, threshold nonexistence and any odd last pull. uniINF records skipped and clipped observations and final S. All numerical warnings and failures are retained. No failures are replaced by arbitrary actions.

The supplied seven positive-mean benchmarks all violate the common tail-sign assumption at M=0. The nonpositive controls, when configured, provide complementary favorable cases. The AdaR-UCB guard discrepancy is resolved explicitly in IMPLEMENTATION_NOTES.md.

Use paired_differences.csv for paired contrasts within an instance and horizon; no raw regret is pooled across instances. Practical ETC curves, if selected, are named practical and dashed. Theoretical constants remain the principal configuration.
