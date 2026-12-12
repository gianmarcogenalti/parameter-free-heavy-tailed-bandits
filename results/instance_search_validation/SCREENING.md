# Complete exploratory screen

All 52 instances are reported below. These six-repetition results at T=50,000 were used for selection; they are not fresh-seed confirmation. Ratios below one favor ETC. The reported ratio is the worst of both ETC variants versus both competitors. The screening interval test is exploratory and unadjusted.

| Stage | Instance | Worst mean regret ratio | All four screening intervals favor ETC? |
|---|---|---:|---|
| instance_screen | S_df3_mu5 | 0.045 | True |
| instance_screen | D_best101 | 0.048 | True |
| instance_screen | P_a3_b50 | 0.048 | True |
| instance_screen | P_a3_b10 | 0.062 | True |
| instance_screen | P_a3_b5 | 0.083 | True |
| instance_screen | D_best11 | 0.087 | True |
| instance_screen | S_df1p5_mu2 | 0.087 | True |
| instance_screen | S_df1p5_mu10 | 0.116 | True |
| instance_screen | P_a3_b1 | 0.237 | True |
| instance_screen | Z_a3_s1000 | 0.260 | True |
| instance_screen | Z_a3_s100 | 0.405 | True |
| instance_screen | Z_a1p5_s10000 | 0.490 | True |
| instance_screen | P_a3_b0 | 0.667 | True |
| instance_screen | Z_a1p5_s1000 | 0.668 | True |
| instance_screen | P_a1p5_b0 | 0.686 | True |
| instance_screen | S_df3_mu2 | 0.067 | False |
| instance_screen | S_df3_mu10 | 0.131 | False |
| instance_screen | P_K3_zero | 0.147 | False |
| instance_screen | P_K4_zero | 0.225 | False |
| instance_screen | S_df1p5_mu5 | 0.338 | False |
| instance_screen | Z_a3_s10 | 0.984 | False |
| instance_screen | Z_a1p5_s100 | 1.055 | False |
| instance_screen | S_df3_mum0p25 | 1.294 | False |
| instance_screen | D_best2 | 1.791 | False |
| instance_screen | R_p0p5_b10 | 1.920 | False |
| instance_screen | R_p0p2_b10 | 1.948 | False |
| instance_screen | R_p0p5_b0 | 2.455 | False |
| instance_screen | R_p0p2_b0 | 3.149 | False |
| instance_screen | S_df1p5_mum0p25 | 3.254 | False |
| instance_screen | P_a1p5_b10 | 4.741 | False |
| instance_screen | S_df3_mu0p5 | 7.950 | False |
| instance_screen | P_a1p5_b2 | 17.279 | False |
| instance_screen | S_df1p5_mu0p5 | 30.314 | False |
| instance_screen | Z_a3_s1 | 43.961 | False |
| instance_screen | R_p0p5_b2 | 69.340 | False |
| instance_screen | R_p0p2_b2 | 72.323 | False |
| instance_screen | Z_a1p5_s1 | 117.568 | False |
| instance_screen_spikes | B_p0p01_b10_a50 | 0.121 | True |
| instance_screen_spikes | F_p0p9_b0 | 0.121 | True |
| instance_screen_spikes | F_p0p8_b0 | 0.149 | True |
| instance_screen_spikes | B_p0p01_b10_a150 | 0.190 | True |
| instance_screen_spikes | B_p0p01_b5_a50 | 0.252 | True |
| instance_screen_spikes | F_p0p6_b0 | 0.255 | True |
| instance_screen_spikes | B_p0p01_b5_a150 | 0.287 | True |
| instance_screen_spikes | B_p0p01_b2_a150 | 0.689 | True |
| instance_screen_spikes | B_p0p01_b2_a50 | 0.727 | True |
| instance_screen_spikes | F_p0p9_b10 | 1.902 | False |
| instance_screen_spikes | F_p0p8_b10 | 1.935 | False |
| instance_screen_spikes | F_p0p6_b10 | 1.966 | False |
| instance_screen_spikes | F_p0p9_b2 | 32.650 | False |
| instance_screen_spikes | F_p0p8_b2 | 54.242 | False |
| instance_screen_spikes | F_p0p6_b2 | 75.573 | False |

All distribution parameters are in configs/instance_screen.json and configs/instance_screen_spikes.json. All means, paired intervals and source campaign IDs are in all_screened_instances.csv. The frozen five-instance selection, independent seeds and simultaneous validation method are recorded in INSTANCE_SEARCH.md and selection.json.
