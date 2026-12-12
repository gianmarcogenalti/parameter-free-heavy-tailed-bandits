# Campaign results

Completed 960/960 configured runs; failures: 0.

Intervals are mean +/- 1.96 sample SD / sqrt(n), using independent repetitions. For n=1 no interval is reported. Missing/failed runs are counted in summary.csv. These are finite-horizon results; empirical growth does not establish asymptotic exponents.

All rewards use fixed distributions across horizons. Horizon runs are independent. Within each horizon/repetition, per-arm observations are paired across algorithms.

## Assumption audit

- **C_df3_negative**: established; Symmetric unimodal density shifted to nonpositive location has f(-x)>=f(x), x>0. Unique optimum: True. The supplied epsilon=1 has a finite raw moment on every arm.
- **C_df1p5_negative**: established; Symmetric unimodal density shifted to nonpositive location has f(-x)>=f(x), x>0. Unique optimum: True. The supplied epsilon=0.4 has a finite raw moment on every arm.

## Results at T=100,000

| Instance | Algorithm | Successful / expected | Regret mean [95% CI] | Optimal-pull fraction |
|---|---|---:|---:|---:|
| C_df3_negative | AdaR-ETC known epsilon (theoretical) | 30 / 30 | 819.50 [819.50, 819.50] | 0.984 |
| C_df3_negative | AdaR-ETC order-free (theoretical) | 30 / 30 | 819.50 [819.50, 819.50] | 0.984 |
| C_df3_negative | AdaR-UCB | 30 / 30 | 13981.13 [13869.71, 14092.56] | 0.720 |
| C_df3_negative | uniINF | 30 / 30 | 1665.85 [1488.76, 1842.94] | 0.967 |
| C_df1p5_negative | AdaR-ETC known epsilon (theoretical) | 30 / 30 | 2399.00 [2399.00, 2399.00] | 0.952 |
| C_df1p5_negative | AdaR-ETC order-free (theoretical) | 30 / 30 | 819.50 [819.50, 819.50] | 0.984 |
| C_df1p5_negative | AdaR-UCB | 30 / 30 | 10636.33 [10321.78, 10950.88] | 0.787 |
| C_df1p5_negative | uniINF | 30 / 30 | 1441.48 [1385.66, 1497.30] | 0.971 |

## Diagnostics and limitations

For every ETC run, runs.csv and the raw JSON record exploration length, entry into commitment, the chosen arm, and correctness when commitment occurs. UCB records forced selections, threshold nonexistence and any odd last pull. uniINF records skipped and clipped observations and final S. All numerical warnings and failures are retained. No failures are replaced by arbitrary actions.

The supplied seven positive-mean benchmarks all violate the common tail-sign assumption at M=0. The nonpositive controls, when configured, provide complementary favorable cases. The AdaR-UCB guard discrepancy is resolved explicitly in IMPLEMENTATION_NOTES.md.

Use paired_differences.csv for paired contrasts within an instance and horizon; no raw regret is pooled across instances. Practical ETC curves, if selected, are named practical and dashed. Theoretical constants remain the principal configuration.
