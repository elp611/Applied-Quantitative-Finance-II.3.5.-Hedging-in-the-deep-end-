# Surface ablation: deep agent without IV information

Test paths of each simulator (7,500); ablated agent = no beta_1..5 and h_1..h_5 in the state.

## Performance

data_version                           problem              strategy  Avg P&L  Std P&L  CVaR95    MSE   SMSE  Avg cost  Rebalancing underlying %  Rebalancing option %  Tracking-error breach %
    original     HO_C63ATM1_P63ATM1__HI_C84ATM   Delta-gamma (daily)  -0.9536   1.2666  3.3550 2.5135 1.9152    1.0976                   99.9998               99.0968                   0.0000
    original     HO_C63ATM1_P63ATM1__HI_C84ATM  Delta-gamma no-trade  -0.4760   1.3267  2.2876 1.9867 0.9533    0.6452                    1.6211                1.6211                   0.0000
    original     HO_C63ATM1_P63ATM1__HI_C84ATM         Deep RL agent  -0.0182   1.1510  1.1670 1.3252 0.2440    0.4317                   57.4460               57.4361                   0.1200
    original     HO_C63ATM1_P63ATM1__HI_C84ATM Deep RL agent (no IV)  -0.0726   1.0687  1.3765 1.1475 0.3138    0.4194                   36.4589               36.4499                   0.0000
    original HO_C63ATM1_P63ATM1__HI_underlying         Delta (daily)   0.3632   1.8814  4.6117 3.6715 1.9002    0.2257                  100.0000                   NaN                   1.1733
    original HO_C63ATM1_P63ATM1__HI_underlying        Delta no-trade   0.3633   1.8813  4.6114 3.6714 1.9000    0.2256                   95.4677                   NaN                   1.1733
    original HO_C63ATM1_P63ATM1__HI_underlying         Deep RL agent   0.2319   1.5071  3.2734 2.3250 1.0066    0.2453                  100.0000                   NaN                   1.1200
    original HO_C63ATM1_P63ATM1__HI_underlying Deep RL agent (no IV)   0.2580   1.5248  3.4130 2.3915 1.0011    0.2480                  100.0000                   NaN                   1.3333
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM   Delta-gamma (daily)  -1.4557   1.2755  4.3071 3.7461 3.4409    1.2488                   99.9998               98.8052                   0.0000
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM  Delta-gamma no-trade  -0.8820   1.2634  2.6125 2.3741 1.7067    0.7343                    1.7553                1.7553                   0.0000
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM         Deep RL agent  -0.1766   1.0900  1.5812 1.2192 0.4389    0.4720                   57.3912               57.3774                   0.0800
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM Deep RL agent (no IV)  -0.2274   0.9561  1.5398 0.9658 0.4371    0.4868                   60.9729               60.9617                   0.0000
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying         Delta (daily)   0.5943   2.2633  5.4694 5.4758 3.0250    0.2290                  100.0000                   NaN                   1.2267
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying        Delta no-trade   0.6074   2.2667  5.4602 5.5071 3.0226    0.2164                   63.3039                   NaN                   1.2133
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying         Deep RL agent   0.4288   2.0919  4.1300 4.5601 2.7164    0.2541                  100.0000                   NaN                   1.3600
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying Deep RL agent (no IV)   0.4320   1.7715  3.9068 3.3248 1.5140    0.2601                   99.9961                   NaN                   1.2800
        wrds     HO_C63ATM1_P63ATM1__HI_C84ATM   Delta-gamma (daily)  -1.2272   1.2027  3.7086 2.9525 2.5432    1.1367                   99.9998               99.0568                   0.0133
        wrds     HO_C63ATM1_P63ATM1__HI_C84ATM  Delta-gamma no-trade  -0.7092   1.2026  2.2754 1.9491 1.2522    0.6651                    1.7318                1.7318                   0.0000
        wrds     HO_C63ATM1_P63ATM1__HI_C84ATM         Deep RL agent  -0.2080   0.9929  1.3765 1.0292 0.4496    0.4292                   56.6572               56.6454                   0.1867
        wrds     HO_C63ATM1_P63ATM1__HI_C84ATM Deep RL agent (no IV)  -0.2366   0.8571  1.3994 0.7906 0.3990    0.4339                   61.3989               61.3901                   0.0667
        wrds HO_C63ATM1_P63ATM1__HI_underlying         Delta (daily)   0.3404   1.7431  4.5242 3.1542 1.6897    0.2292                   99.9998                   NaN                   1.3733
        wrds HO_C63ATM1_P63ATM1__HI_underlying        Delta no-trade   0.3782   1.7460  4.4834 3.1916 1.6470    0.1946                   45.2544                   NaN                   1.3733
        wrds HO_C63ATM1_P63ATM1__HI_underlying         Deep RL agent   0.2262   1.5179  3.4923 2.3553 1.2047    0.2505                   99.9998                   NaN                   1.3067
        wrds HO_C63ATM1_P63ATM1__HI_underlying Deep RL agent (no IV)   0.2328   1.4873  3.5090 2.2663 1.1949    0.2534                   98.9867                   NaN                   1.3333


## Paired bootstrap intervals (iid over test paths, 2,000 resamples)

data_version                           problem criterion              strategy  value  CI low  CI high                   vs  vs value  diff CI low  diff CI high  test paths
    original     HO_C63ATM1_P63ATM1__HI_C84ATM    CVaR95 Deep RL agent (no IV) 1.3765  1.3155   1.4445        Deep RL agent    1.1670       0.1620        0.2650        7500
    original     HO_C63ATM1_P63ATM1__HI_C84ATM    CVaR95 Deep RL agent (no IV) 1.3765  1.3155   1.4445 Delta-gamma no-trade    2.2876      -0.9939       -0.8244        7500
    original     HO_C63ATM1_P63ATM1__HI_C84ATM    CVaR95         Deep RL agent 1.1670  1.1143   1.2231 Delta-gamma no-trade    2.2876      -1.1999       -1.0415        7500
    original HO_C63ATM1_P63ATM1__HI_underlying       MSE Deep RL agent (no IV) 2.3915  2.1318   2.7207        Deep RL agent    2.3250      -0.2060        0.3216        7500
    original HO_C63ATM1_P63ATM1__HI_underlying       MSE Deep RL agent (no IV) 2.3915  2.1318   2.7207       Delta no-trade    3.6714      -1.6496       -0.9034        7500
    original HO_C63ATM1_P63ATM1__HI_underlying       MSE         Deep RL agent 2.3250  2.0691   2.6587       Delta no-trade    3.6714      -1.7278       -0.9901        7500
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM    CVaR95 Deep RL agent (no IV) 1.5398  1.4730   1.6135        Deep RL agent    1.5812      -0.0696       -0.0123        7500
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM    CVaR95 Deep RL agent (no IV) 1.5398  1.4730   1.6135 Delta-gamma no-trade    2.6125      -1.1727       -0.9721        7500
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM    CVaR95         Deep RL agent 1.5812  1.5140   1.6522 Delta-gamma no-trade    2.6125      -1.1332       -0.9288        7500
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying       MSE Deep RL agent (no IV) 3.3248  2.8800   3.9249        Deep RL agent    4.5601      -3.9493        0.1791        7500
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying       MSE Deep RL agent (no IV) 3.3248  2.8800   3.9249        Delta (daily)    5.4758      -3.3844       -1.3566        7500
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying       MSE         Deep RL agent 4.5601  2.8808   7.7781        Delta (daily)    5.4758      -2.0790        0.9785        7500
        wrds     HO_C63ATM1_P63ATM1__HI_C84ATM    CVaR95 Deep RL agent (no IV) 1.3994  1.3251   1.4858        Deep RL agent    1.3765      -0.0243        0.0634        7500
        wrds     HO_C63ATM1_P63ATM1__HI_C84ATM    CVaR95 Deep RL agent (no IV) 1.3994  1.3251   1.4858 Delta-gamma no-trade    2.2754      -0.9690       -0.7688        7500
        wrds     HO_C63ATM1_P63ATM1__HI_C84ATM    CVaR95         Deep RL agent 1.3765  1.2921   1.4822 Delta-gamma no-trade    2.2754      -1.0045       -0.7709        7500
        wrds HO_C63ATM1_P63ATM1__HI_underlying       MSE Deep RL agent (no IV) 2.2663  1.9420   2.7531        Deep RL agent    2.3553      -0.2762        0.1500        7500
        wrds HO_C63ATM1_P63ATM1__HI_underlying       MSE Deep RL agent (no IV) 2.2663  1.9420   2.7531        Delta (daily)    3.1542      -1.2667       -0.4050        7500
        wrds HO_C63ATM1_P63ATM1__HI_underlying       MSE         Deep RL agent 2.3553  2.0604   2.7284        Delta (daily)    3.1542      -1.1439       -0.4272        7500


## Learned no-trade thresholds

data_version                               problem              strategy  initial threshold  learned threshold                                                                              file
    original         HO_C63ATM1_P63ATM1__HI_C84ATM         Deep RL agent              0.001            0.01963                       models/original/HO_C63ATM1_P63ATM1__HI_C84ATM/deep_agent.pt
    original         HO_C63ATM1_P63ATM1__HI_C84ATM Deep RL agent (no IV)              0.001            0.03110                 models/original/HO_C63ATM1_P63ATM1__HI_C84ATM/deep_agent_no_iv.pt
    original         HO_C63ATM1_P63ATM1__HI_C84ATM  Delta-gamma no-trade              2.700            2.70000             models/original/HO_C63ATM1_P63ATM1__HI_C84ATM/delta_gamma_no_trade.pt
    original HO_C63ATM1_P63ATM1__HI_C84ATM__tcO0.5         Deep RL agent              0.001            0.02387               models/original/HO_C63ATM1_P63ATM1__HI_C84ATM__tcO0.5/deep_agent.pt
    original HO_C63ATM1_P63ATM1__HI_C84ATM__tcO0.5 Deep RL agent (no IV)              0.001            0.00969         models/original/HO_C63ATM1_P63ATM1__HI_C84ATM__tcO0.5/deep_agent_no_iv.pt
    original HO_C63ATM1_P63ATM1__HI_C84ATM__tcO0.5  Delta-gamma no-trade              2.700            2.70000     models/original/HO_C63ATM1_P63ATM1__HI_C84ATM__tcO0.5/delta_gamma_no_trade.pt
    original     HO_C63ATM1_P63ATM1__HI_underlying         Deep RL agent              0.001            0.00000                   models/original/HO_C63ATM1_P63ATM1__HI_underlying/deep_agent.pt
    original     HO_C63ATM1_P63ATM1__HI_underlying Deep RL agent (no IV)              0.001            0.00000             models/original/HO_C63ATM1_P63ATM1__HI_underlying/deep_agent_no_iv.pt
    original     HO_C63ATM1_P63ATM1__HI_underlying        Delta no-trade              0.001            0.00179         models/original/HO_C63ATM1_P63ATM1__HI_underlying/delta_gamma_no_trade.pt
        wrds         HO_C63ATM1_P63ATM1__HI_C84ATM         Deep RL agent              0.001            0.02204                           models/wrds/HO_C63ATM1_P63ATM1__HI_C84ATM/deep_agent.pt
        wrds         HO_C63ATM1_P63ATM1__HI_C84ATM Deep RL agent (no IV)              0.001            0.01791                     models/wrds/HO_C63ATM1_P63ATM1__HI_C84ATM/deep_agent_no_iv.pt
        wrds         HO_C63ATM1_P63ATM1__HI_C84ATM  Delta-gamma no-trade              2.700            2.70000                 models/wrds/HO_C63ATM1_P63ATM1__HI_C84ATM/delta_gamma_no_trade.pt
        wrds     HO_C63ATM1_P63ATM1__HI_underlying         Deep RL agent              0.001            0.00000                       models/wrds/HO_C63ATM1_P63ATM1__HI_underlying/deep_agent.pt
        wrds     HO_C63ATM1_P63ATM1__HI_underlying Deep RL agent (no IV)              0.001            0.00067                 models/wrds/HO_C63ATM1_P63ATM1__HI_underlying/deep_agent_no_iv.pt
        wrds     HO_C63ATM1_P63ATM1__HI_underlying        Delta no-trade              0.001            0.06028             models/wrds/HO_C63ATM1_P63ATM1__HI_underlying/delta_gamma_no_trade.pt
   wrds_2022         HO_C63ATM1_P63ATM1__HI_C84ATM         Deep RL agent              0.001            0.01818                      models/wrds_2022/HO_C63ATM1_P63ATM1__HI_C84ATM/deep_agent.pt
   wrds_2022         HO_C63ATM1_P63ATM1__HI_C84ATM Deep RL agent (no IV)              0.001            0.01818                models/wrds_2022/HO_C63ATM1_P63ATM1__HI_C84ATM/deep_agent_no_iv.pt
   wrds_2022         HO_C63ATM1_P63ATM1__HI_C84ATM  Delta-gamma no-trade              2.700            2.70000            models/wrds_2022/HO_C63ATM1_P63ATM1__HI_C84ATM/delta_gamma_no_trade.pt
   wrds_2022 HO_C63ATM1_P63ATM1__HI_C84ATM__tcO0.5         Deep RL agent              0.001            0.01536              models/wrds_2022/HO_C63ATM1_P63ATM1__HI_C84ATM__tcO0.5/deep_agent.pt
   wrds_2022 HO_C63ATM1_P63ATM1__HI_C84ATM__tcO0.5 Deep RL agent (no IV)              0.001            0.02910        models/wrds_2022/HO_C63ATM1_P63ATM1__HI_C84ATM__tcO0.5/deep_agent_no_iv.pt
   wrds_2022 HO_C63ATM1_P63ATM1__HI_C84ATM__tcO0.5  Delta-gamma no-trade              2.700            2.70000    models/wrds_2022/HO_C63ATM1_P63ATM1__HI_C84ATM__tcO0.5/delta_gamma_no_trade.pt
   wrds_2022     HO_C63ATM1_P63ATM1__HI_underlying         Deep RL agent              0.001            0.00000                  models/wrds_2022/HO_C63ATM1_P63ATM1__HI_underlying/deep_agent.pt
   wrds_2022     HO_C63ATM1_P63ATM1__HI_underlying Deep RL agent (no IV)              0.001            0.00002            models/wrds_2022/HO_C63ATM1_P63ATM1__HI_underlying/deep_agent_no_iv.pt
   wrds_2022     HO_C63ATM1_P63ATM1__HI_underlying        Delta no-trade              0.001            0.03145        models/wrds_2022/HO_C63ATM1_P63ATM1__HI_underlying/delta_gamma_no_trade.pt
     wrds_sp         HO_C63ATM1_P63ATM1__HI_C84ATM         Deep RL agent              0.001            0.02101                        models/wrds_sp/HO_C63ATM1_P63ATM1__HI_C84ATM/deep_agent.pt
     wrds_sp         HO_C63ATM1_P63ATM1__HI_C84ATM Deep RL agent (no IV)              0.001            0.01748                  models/wrds_sp/HO_C63ATM1_P63ATM1__HI_C84ATM/deep_agent_no_iv.pt
     wrds_sp         HO_C63ATM1_P63ATM1__HI_C84ATM  Delta-gamma no-trade              2.700            2.70000              models/wrds_sp/HO_C63ATM1_P63ATM1__HI_C84ATM/delta_gamma_no_trade.pt
     wrds_sp     HO_C63ATM1_P63ATM1__HI_underlying         Deep RL agent              0.001            0.00000                    models/wrds_sp/HO_C63ATM1_P63ATM1__HI_underlying/deep_agent.pt
     wrds_sp     HO_C63ATM1_P63ATM1__HI_underlying Deep RL agent (no IV)              0.001            0.00005              models/wrds_sp/HO_C63ATM1_P63ATM1__HI_underlying/deep_agent_no_iv.pt
     wrds_sp     HO_C63ATM1_P63ATM1__HI_underlying        Delta no-trade              0.001            0.03210          models/wrds_sp/HO_C63ATM1_P63ATM1__HI_underlying/delta_gamma_no_trade.pt
wrds_sp_2022         HO_C63ATM1_P63ATM1__HI_C84ATM         Deep RL agent              0.001            0.02174                   models/wrds_sp_2022/HO_C63ATM1_P63ATM1__HI_C84ATM/deep_agent.pt
wrds_sp_2022         HO_C63ATM1_P63ATM1__HI_C84ATM Deep RL agent (no IV)              0.001            0.02701             models/wrds_sp_2022/HO_C63ATM1_P63ATM1__HI_C84ATM/deep_agent_no_iv.pt
wrds_sp_2022         HO_C63ATM1_P63ATM1__HI_C84ATM  Delta-gamma no-trade              2.700            2.70000         models/wrds_sp_2022/HO_C63ATM1_P63ATM1__HI_C84ATM/delta_gamma_no_trade.pt
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_C84ATM__tcO0.5         Deep RL agent              0.001            0.02214           models/wrds_sp_2022/HO_C63ATM1_P63ATM1__HI_C84ATM__tcO0.5/deep_agent.pt
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_C84ATM__tcO0.5 Deep RL agent (no IV)              0.001            0.01650     models/wrds_sp_2022/HO_C63ATM1_P63ATM1__HI_C84ATM__tcO0.5/deep_agent_no_iv.pt
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_C84ATM__tcO0.5  Delta-gamma no-trade              2.700            2.70000 models/wrds_sp_2022/HO_C63ATM1_P63ATM1__HI_C84ATM__tcO0.5/delta_gamma_no_trade.pt
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_underlying         Deep RL agent              0.001            0.00000               models/wrds_sp_2022/HO_C63ATM1_P63ATM1__HI_underlying/deep_agent.pt
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_underlying Deep RL agent (no IV)              0.001            0.00000         models/wrds_sp_2022/HO_C63ATM1_P63ATM1__HI_underlying/deep_agent_no_iv.pt
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_underlying        Delta no-trade              0.001            0.05587     models/wrds_sp_2022/HO_C63ATM1_P63ATM1__HI_underlying/delta_gamma_no_trade.pt