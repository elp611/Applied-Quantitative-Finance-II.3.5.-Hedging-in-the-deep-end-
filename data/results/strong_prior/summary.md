# Stronger-prior surface fit: sensitivity analysis

Prior precision x10; beta_4 prior centred on the previous day with variance 0.0001/10. Baseline pipeline unchanged.

## calibration_grid.csv

 scale  beta4_prior_var  roughness_beta_3  roughness_beta_4  roughness_beta_5  ac1_beta_3  ac1_beta_4  ac1_beta_5  corr_changes_ref_beta_3  corr_changes_ref_beta_4  corr_changes_ref_beta_5  IVRMSE
   1.0              NaN            0.0090            0.0065            0.0059     -0.3130     -0.2287     -0.1477                   0.7461                   0.6426                   0.6779  0.8642
   3.0              NaN            0.0062            0.0055            0.0050     -0.1949     -0.1694     -0.0651                   0.8296                   0.7455                   0.7834  0.8694
  10.0              NaN            0.0036            0.0048            0.0039      0.0050     -0.1627      0.0518                   0.8841                   0.7932                   0.8753  0.8880
  30.0              NaN            0.0021            0.0045            0.0029      0.2444     -0.1970      0.1787                   0.8383                   0.7576                   0.8726  0.9328
 100.0              NaN            0.0011            0.0046            0.0019      0.5166     -0.2301      0.3518                   0.6598                   0.6903                   0.7408  1.0195
 300.0              NaN            0.0006            0.0048            0.0013      0.6999     -0.2423      0.5283                   0.4617                   0.6362                   0.5448  1.1076
1000.0              NaN            0.0003            0.0052            0.0007      0.8132     -0.2434      0.6892                   0.2997                   0.5883                   0.3300  1.2017
   1.0           0.0001            0.0086            0.0059            0.0058     -0.3007     -0.1828     -0.1463                   0.7658                   0.6822                   0.6874  0.8644
   3.0           0.0001            0.0058            0.0046            0.0050     -0.1847     -0.0797     -0.0659                   0.8613                   0.8053                   0.7908  0.8698
  10.0           0.0001            0.0034            0.0035            0.0039     -0.0050      0.0196      0.0490                   0.9310                   0.8835                   0.8768  0.8889
  30.0           0.0001            0.0020            0.0026            0.0029      0.1872      0.1054      0.1737                   0.8747                   0.8701                   0.8706  0.9349
 100.0           0.0001            0.0012            0.0019            0.0019      0.3882      0.2255      0.3455                   0.6468                   0.7919                   0.7392  1.0242
 300.0           0.0001            0.0007            0.0014            0.0013      0.5334      0.3615      0.5234                   0.3970                   0.6785                   0.5456  1.1176
1000.0           0.0001            0.0004            0.0009            0.0008      0.6522      0.5275      0.6850                   0.2269                   0.5038                   0.3339  1.2241
   NaN              NaN            0.0033            0.0031            0.0032     -0.0196      0.1013      0.1166                      NaN                      NaN                      NaN  0.9659


## surface_diagnostics.csv

               series    period  days  IVRMSE  roughness_beta_1  ac1_beta_1  roughness_beta_2  ac1_beta_2  roughness_beta_3  ac1_beta_3  roughness_beta_4  ac1_beta_4  roughness_beta_5  ac1_beta_5  corr_level_ref_beta_1  corr_changes_ref_beta_1  corr_level_ref_beta_2  corr_changes_ref_beta_2  corr_level_ref_beta_3  corr_changes_ref_beta_3  corr_level_ref_beta_4  corr_changes_ref_beta_4  corr_level_ref_beta_5  corr_changes_ref_beta_5
Published (reference) 1996-2020  6291  0.9659            0.0040     -0.0430            0.0248     -0.1975            0.0033     -0.0196            0.0031      0.1013            0.0032      0.1166                    NaN                      NaN                    NaN                      NaN                    NaN                      NaN                    NaN                      NaN                    NaN                      NaN
         Baseline fit 1996-2020  6291  0.8642            0.0037     -0.0327            0.0274     -0.2345            0.0090     -0.3129            0.0065     -0.2289            0.0059     -0.1478                 0.9981                   0.8308                 0.9938                   0.9573                 0.9796                   0.7461                 0.9564                   0.6426                 0.9541                   0.6779
         Baseline fit 2021-2025  1170  1.1676            0.0022     -0.0047            0.0238     -0.0961            0.0042     -0.1821            0.0033     -0.0924            0.0042     -0.1071                    NaN                      NaN                    NaN                      NaN                    NaN                      NaN                    NaN                      NaN                    NaN                      NaN
       Stronger prior 1996-2020  6292  0.8889            0.0041     -0.0466            0.0236     -0.2100            0.0034     -0.0050            0.0035      0.0196            0.0039      0.0490                 0.9986                   0.9191                 0.9962                   0.9662                 0.9972                   0.9310                 0.9907                   0.8835                 0.9856                   0.8768
       Stronger prior 2021-2025  1170  1.1701            0.0022     -0.0124            0.0231     -0.0988            0.0033      0.0079            0.0029      0.0457            0.0040     -0.0542                    NaN                      NaN                    NaN                      NaN                    NaN                      NaN                    NaN                      NaN                    NaN                      NaN


## dynamics_summary.csv

     version  own_lag_beta_1  sigma_beta_1  own_lag_beta_2  sigma_beta_2  own_lag_beta_3  sigma_beta_3  own_lag_beta_4  sigma_beta_4  own_lag_beta_5  sigma_beta_5  copula_R_beta_1  copula_R_beta_2  copula_beta_3_beta_4  copula_beta_3_beta_5  copula_beta_4_beta_5
    original          0.9963           0.0          0.8778        0.3803          0.9971        0.0522          0.9803        0.0486          0.9860        0.0515          -0.5500          -0.6900                0.2800                0.1300               -0.0500
        wrds          0.9962           0.0          0.8691        0.5423          0.9986        0.2436          0.9397        0.2482          0.9549        0.1090          -0.5116          -0.6898                0.7789               -0.3367               -0.3062
     wrds_sp          0.9979           0.0          0.8830        0.4676          1.0001        0.0547          0.9801        0.0543          0.9757        0.0659          -0.6047          -0.6973                0.3791               -0.0090               -0.1031
   wrds_2022          0.9962           0.0          0.8644        0.5464          0.9981        0.2282          0.9421        0.2151          0.9439        0.1298          -0.5091          -0.6888                0.7779               -0.3449               -0.3137
wrds_sp_2022          0.9979           0.0          0.8793        0.4679          1.0003        0.0551          0.9792        0.0547          0.9743        0.0669          -0.6098          -0.6966                0.3490                0.0076               -0.0962


## simulated\bootstrap_wrds_sp_2022__HO_C63ATM1_P63ATM1__HI_C84ATM.csv

data_version                       problem criterion              strategy  value  CI low  CI high                   vs  vs value  diff CI low  diff CI high  test paths
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_C84ATM    CVaR95 Deep RL agent (no IV) 1.3265  1.2784   1.3821        Deep RL agent    1.4129      -0.1172       -0.0526        7500
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_C84ATM    CVaR95 Deep RL agent (no IV) 1.3265  1.2784   1.3821 Delta-gamma no-trade    2.4597      -1.2211       -1.0483        7500
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_C84ATM    CVaR95         Deep RL agent 1.4129  1.3763   1.4516 Delta-gamma no-trade    2.4597      -1.1320       -0.9655        7500


## simulated\bootstrap_wrds_sp_2022__HO_C63ATM1_P63ATM1__HI_underlying.csv

data_version                           problem criterion              strategy  value  CI low  CI high            vs  vs value  diff CI low  diff CI high  test paths
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_underlying       MSE Deep RL agent (no IV) 2.6184  2.4175   2.8535 Deep RL agent    2.5437      -0.0376        0.1995        7500
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_underlying       MSE Deep RL agent (no IV) 2.6184  2.4175   2.8535 Delta (daily)    4.7100      -2.6458       -1.6884        7500
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_underlying       MSE         Deep RL agent 2.5437  2.3662   2.7602 Delta (daily)    4.7100      -2.7427       -1.7259        7500


## simulated\bootstrap_wrds_sp__HO_C63ATM1_P63ATM1__HI_C84ATM.csv

data_version                       problem criterion              strategy  value  CI low  CI high                   vs  vs value  diff CI low  diff CI high  test paths
     wrds_sp HO_C63ATM1_P63ATM1__HI_C84ATM    CVaR95 Deep RL agent (no IV) 1.2942  1.2623   1.3250        Deep RL agent    1.2333       0.0243        0.0906        7500
     wrds_sp HO_C63ATM1_P63ATM1__HI_C84ATM    CVaR95 Deep RL agent (no IV) 1.2942  1.2623   1.3250 Delta-gamma no-trade    2.1868      -0.9517       -0.8303        7500
     wrds_sp HO_C63ATM1_P63ATM1__HI_C84ATM    CVaR95         Deep RL agent 1.2333  1.1906   1.2824 Delta-gamma no-trade    2.1868      -1.0233       -0.8802        7500


## simulated\bootstrap_wrds_sp__HO_C63ATM1_P63ATM1__HI_underlying.csv

data_version                           problem criterion              strategy  value  CI low  CI high            vs  vs value  diff CI low  diff CI high  test paths
     wrds_sp HO_C63ATM1_P63ATM1__HI_underlying       MSE Deep RL agent (no IV) 1.8666  1.7687   1.9731 Deep RL agent    1.8346      -0.0022        0.0665        7500
     wrds_sp HO_C63ATM1_P63ATM1__HI_underlying       MSE Deep RL agent (no IV) 1.8666  1.7687   1.9731 Delta (daily)    2.8763      -1.1976       -0.8577        7500
     wrds_sp HO_C63ATM1_P63ATM1__HI_underlying       MSE         Deep RL agent 1.8346  1.7437   1.9353 Delta (daily)    2.8763      -1.2276       -0.8903        7500


## backtest_atm_tcO2\backtest_bootstrap.csv

                          problem    simulator          betas              strategy criterion  value  CI low  CI high                   vs  vs value  diff CI low  diff CI high
HO_C63ATM1_P63ATM1__HI_underlying    wrds_2022       baseline        Delta no-trade       MSE 1.5555  0.9703   2.2413       Delta no-trade    1.5555          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying    wrds_2022       baseline         Deep RL agent       MSE 0.9042  0.5507   1.3666       Delta no-trade    1.5555      -1.2232       -0.1660
HO_C63ATM1_P63ATM1__HI_underlying    wrds_2022       baseline Deep RL agent (no IV)       MSE 1.1272  0.6740   1.7129        Deep RL agent    0.9042       0.0882        0.3862
HO_C63ATM1_P63ATM1__HI_underlying    wrds_2022       baseline Deep RL agent (no IV)       MSE 1.1272  0.6740   1.7129       Delta no-trade    1.5555      -0.9728        0.0873
HO_C63ATM1_P63ATM1__HI_underlying wrds_sp_2022 stronger prior         Delta (daily)       MSE 1.5781  0.9752   2.2903        Delta (daily)    1.5781          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying wrds_sp_2022 stronger prior         Deep RL agent       MSE 0.9486  0.5515   1.4625        Delta (daily)    1.5781      -1.3625       -0.0235
HO_C63ATM1_P63ATM1__HI_underlying wrds_sp_2022 stronger prior Deep RL agent (no IV)       MSE 1.0078  0.6361   1.4741        Deep RL agent    0.9486      -0.0877        0.2354
HO_C63ATM1_P63ATM1__HI_underlying wrds_sp_2022 stronger prior Deep RL agent (no IV)       MSE 1.0078  0.6361   1.4741        Delta (daily)    1.5781      -1.1634       -0.0774
HO_C63ATM1_P63ATM1__HI_underlying     original       baseline         Delta (daily)       MSE 1.5788  0.9749   2.2867        Delta (daily)    1.5788          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying     original       baseline         Deep RL agent       MSE 1.0374  0.6075   1.5959        Delta (daily)    1.5788      -1.1893        0.0265
HO_C63ATM1_P63ATM1__HI_underlying     original       baseline Deep RL agent (no IV)       MSE 1.1773  0.7078   1.7601        Deep RL agent    1.0374      -0.0057        0.3329
HO_C63ATM1_P63ATM1__HI_underlying     original       baseline Deep RL agent (no IV)       MSE 1.1773  0.7078   1.7601        Delta (daily)    1.5788      -0.9077        0.0630
HO_C63ATM1_P63ATM1__HI_underlying     original stronger prior         Delta (daily)       MSE 1.5781  0.9752   2.2903        Delta (daily)    1.5781          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying     original stronger prior         Deep RL agent       MSE 1.0534  0.6192   1.6094        Delta (daily)    1.5781      -1.1529        0.0315
HO_C63ATM1_P63ATM1__HI_underlying     original stronger prior Deep RL agent (no IV)       MSE 1.1781  0.7133   1.7590        Deep RL agent    1.0534      -0.0093        0.2979
HO_C63ATM1_P63ATM1__HI_underlying     original stronger prior Deep RL agent (no IV)       MSE 1.1781  0.7133   1.7590        Delta (daily)    1.5781      -0.9045        0.0644
    HO_C63ATM1_P63ATM1__HI_C84ATM    wrds_2022       baseline  Delta-gamma no-trade    CVaR95 1.6287  1.5009   1.7543 Delta-gamma no-trade    1.6287          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM    wrds_2022       baseline         Deep RL agent    CVaR95 1.2010  0.8695   1.4303 Delta-gamma no-trade    1.6287      -0.7824       -0.1627
    HO_C63ATM1_P63ATM1__HI_C84ATM    wrds_2022       baseline Deep RL agent (no IV)    CVaR95 1.1192  0.8523   1.2805        Deep RL agent    1.2010      -0.1695        0.0280
    HO_C63ATM1_P63ATM1__HI_C84ATM    wrds_2022       baseline Deep RL agent (no IV)    CVaR95 1.1192  0.8523   1.2805 Delta-gamma no-trade    1.6287      -0.8041       -0.3087
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_sp_2022 stronger prior  Delta-gamma no-trade    CVaR95 1.6246  1.5005   1.7393 Delta-gamma no-trade    1.6246          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_sp_2022 stronger prior         Deep RL agent    CVaR95 1.1308  0.8974   1.3259 Delta-gamma no-trade    1.6246      -0.7537       -0.2630
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_sp_2022 stronger prior Deep RL agent (no IV)    CVaR95 1.0529  0.8485   1.1767        Deep RL agent    1.1308      -0.1778        0.0157
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_sp_2022 stronger prior Deep RL agent (no IV)    CVaR95 1.0529  0.8485   1.1767 Delta-gamma no-trade    1.6246      -0.7993       -0.4027
    HO_C63ATM1_P63ATM1__HI_C84ATM     original       baseline  Delta-gamma no-trade    CVaR95 1.6287  1.5009   1.7543 Delta-gamma no-trade    1.6287          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM     original       baseline         Deep RL agent    CVaR95 1.0650  0.8083   1.2020 Delta-gamma no-trade    1.6287      -0.8456       -0.3777
    HO_C63ATM1_P63ATM1__HI_C84ATM     original       baseline Deep RL agent (no IV)    CVaR95 1.2247  0.8881   1.4836        Deep RL agent    1.0650      -0.0196        0.3283
    HO_C63ATM1_P63ATM1__HI_C84ATM     original       baseline Deep RL agent (no IV)    CVaR95 1.2247  0.8881   1.4836 Delta-gamma no-trade    1.6287      -0.7702       -0.1108
    HO_C63ATM1_P63ATM1__HI_C84ATM     original stronger prior  Delta-gamma no-trade    CVaR95 1.6246  1.5005   1.7393 Delta-gamma no-trade    1.6246          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM     original stronger prior         Deep RL agent    CVaR95 1.0625  0.8090   1.2015 Delta-gamma no-trade    1.6246      -0.8349       -0.3845
    HO_C63ATM1_P63ATM1__HI_C84ATM     original stronger prior Deep RL agent (no IV)    CVaR95 1.2255  0.8914   1.4847        Deep RL agent    1.0625      -0.0152        0.3300
    HO_C63ATM1_P63ATM1__HI_C84ATM     original stronger prior Deep RL agent (no IV)    CVaR95 1.2255  0.8914   1.4847 Delta-gamma no-trade    1.6246      -0.7625       -0.1089


## backtest_range_tcO0.5\backtest_bootstrap.csv

                      problem    simulator          betas              strategy criterion  value  CI low  CI high                  vs  vs value  diff CI low  diff CI high
HO_C63ATM1_P63ATM1__HI_C84ATM    wrds_2022       baseline   Delta-gamma (daily)    CVaR95 1.5339  1.3789   1.6645 Delta-gamma (daily)    1.5339          NaN           NaN
HO_C63ATM1_P63ATM1__HI_C84ATM    wrds_2022       baseline         Deep RL agent    CVaR95 0.8409  0.7762   0.9139 Delta-gamma (daily)    1.5339      -0.8446       -0.5332
HO_C63ATM1_P63ATM1__HI_C84ATM    wrds_2022       baseline Deep RL agent (no IV)    CVaR95 0.7805  0.7215   0.8490       Deep RL agent    0.8409      -0.1033       -0.0221
HO_C63ATM1_P63ATM1__HI_C84ATM    wrds_2022       baseline Deep RL agent (no IV)    CVaR95 0.7805  0.7215   0.8490 Delta-gamma (daily)    1.5339      -0.8984       -0.6040
HO_C63ATM1_P63ATM1__HI_C84ATM wrds_sp_2022 stronger prior   Delta-gamma (daily)    CVaR95 1.5131  1.3635   1.6392 Delta-gamma (daily)    1.5131          NaN           NaN
HO_C63ATM1_P63ATM1__HI_C84ATM wrds_sp_2022 stronger prior         Deep RL agent    CVaR95 0.8634  0.7878   0.9412 Delta-gamma (daily)    1.5131      -0.7917       -0.5111
HO_C63ATM1_P63ATM1__HI_C84ATM wrds_sp_2022 stronger prior Deep RL agent (no IV)    CVaR95 0.8215  0.7728   0.8703       Deep RL agent    0.8634      -0.0840        0.0063
HO_C63ATM1_P63ATM1__HI_C84ATM wrds_sp_2022 stronger prior Deep RL agent (no IV)    CVaR95 0.8215  0.7728   0.8703 Delta-gamma (daily)    1.5131      -0.8243       -0.5504
HO_C63ATM1_P63ATM1__HI_C84ATM     original       baseline   Delta-gamma (daily)    CVaR95 1.5339  1.3789   1.6645 Delta-gamma (daily)    1.5339          NaN           NaN
HO_C63ATM1_P63ATM1__HI_C84ATM     original       baseline         Deep RL agent    CVaR95 0.9746  0.8519   1.1057 Delta-gamma (daily)    1.5339      -0.7512       -0.3514
HO_C63ATM1_P63ATM1__HI_C84ATM     original       baseline Deep RL agent (no IV)    CVaR95 0.8238  0.7535   0.9054       Deep RL agent    0.9746      -0.2694       -0.0443
HO_C63ATM1_P63ATM1__HI_C84ATM     original       baseline Deep RL agent (no IV)    CVaR95 0.8238  0.7535   0.9054 Delta-gamma (daily)    1.5339      -0.8630       -0.5549
HO_C63ATM1_P63ATM1__HI_C84ATM     original stronger prior   Delta-gamma (daily)    CVaR95 1.5131  1.3635   1.6392 Delta-gamma (daily)    1.5131          NaN           NaN
HO_C63ATM1_P63ATM1__HI_C84ATM     original stronger prior         Deep RL agent    CVaR95 0.9804  0.8526   1.1140 Delta-gamma (daily)    1.5131      -0.7239       -0.3239
HO_C63ATM1_P63ATM1__HI_C84ATM     original stronger prior Deep RL agent (no IV)    CVaR95 0.8234  0.7533   0.9049       Deep RL agent    0.9804      -0.2821       -0.0468
HO_C63ATM1_P63ATM1__HI_C84ATM     original stronger prior Deep RL agent (no IV)    CVaR95 0.8234  0.7533   0.9049 Delta-gamma (daily)    1.5131      -0.8384       -0.5415

