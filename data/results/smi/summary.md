# SMI replication

Daily SMI data: 3,997 days 2010-09-02 -> 2026-08-18, 1,797,758 option quotes, mean surface-fit RMSE 0.65 vol pts.

## Data checks by year (smi_build.py)

 year  quotes_used  days  median |IV - vendor IV| (vol pts)  median r futures %  median r parity %  median q %  median vendor vs parity forward (bp)
 2010        23894    84                              0.017               0.180              0.292       2.769                                -0.242
 2011        59884   253                              0.143               0.170              0.121       3.134                                -1.464
 2012        78334   242                              0.162               0.020              0.021       3.084                                -1.902
 2013       103035   249                              0.112               0.010              0.178       2.622                                -4.285
 2014        99886   249                              0.062              -0.010             -0.018       2.554                                -1.755
 2015       105793   251                              0.087              -0.820             -0.830       2.642                                -3.150
 2016       102762   254                              0.082              -0.780             -0.787       3.145                                -1.908
 2017        93268   251                              0.075              -0.740             -0.787       2.856                                -2.059
 2018       101695   249                              0.069              -0.740             -0.841       2.940                                -1.113
 2019       110772   250                              0.048              -0.730             -0.770       2.794                                -1.642
 2020       151526   252                              0.063              -0.720             -0.652       2.444                                -1.935
 2021       150757   254                              0.057              -0.760             -0.748       2.131                                -1.630
 2022       150920   254                              0.062              -0.223              0.056       1.970                                -0.417
 2023       134047   251                              0.072               1.690              2.117       2.461                                -0.666
 2024       114759   250                              0.094               1.215              1.943       2.363                                -0.968
 2025       126547   249                              0.090              -0.038              0.477       1.965                                -1.656
 2026        90188   157                              0.110              -0.050              0.361       1.560                                -1.830


## JIVR parameters: smi_jivr vs wrds

                        SMI                                              S&P 500                                            
                   \betas_1 \betas_2 \betas_3 \betas_4 \betas_5   SP500 \betas_1 \betas_2 \betas_3 \betas_4 \betas_5   SP500
Row                                                                                                                         
$\alpha$             0.0011   0.0043  -0.0067  -0.0112  -0.0005  4.2023   0.0002   0.0078  -0.0008  -0.0012  -0.0000  2.6023
$\theta_1$           0.9937  -0.0412   0.0233   0.0275   0.0000  0.0000   0.9962  -0.0208   0.0083   0.0079   0.0070  0.0000
$\theta_2$           0.0034   0.8894   0.0000   0.0000   0.0102  0.0000   0.0043   0.8691   0.0000   0.0000   0.0000  0.0000
$\theta_3$           0.0000   0.0000   1.0146   0.0258  -0.0181  0.0000   0.0034  -0.0248   0.9986   0.0000  -0.0106  0.0000
$\theta_4$           0.0000   0.0000  -0.0953   0.8802   0.0236  0.0000   0.0000   0.0000  -0.0580   0.9397   0.0117  0.0000
$\theta_5$           0.0000   0.0000   0.0507   0.0296   0.8374  0.0000   0.0000  -0.0341   0.0161   0.0135   0.9549  0.0000
$\nu$                0.0000   0.0576   0.0000   0.0000   0.0000  0.0000   0.0000   0.1000   0.0000   0.0000   0.0000  0.0000
$\sigma\sqrt{252}$   0.0000   0.3534   0.2327   0.3567   0.0938  0.0000   0.0000   0.5423   0.2436   0.2482   0.1090  0.0000
$\omega$             0.2543   0.0000   0.0000   0.0000   0.0000  1.0109   0.2670   0.0000   0.0000   0.0000   0.0000  1.0270
$\kappa$             0.7614   0.9543   0.9945   0.9928   0.9713  0.7242   0.7855   0.9819   0.9972   0.9984   0.9844  0.8863
$a$                  0.1551   0.1050   0.1102   0.2395   0.1121  0.0794   0.1337   0.0891   0.1369   0.1225   0.1353  0.0549
$\gamma$            -0.0941  -1.8028   0.5213   0.5641   0.3473  1.5343  -0.3323  -2.0843   0.1073   0.0344  -0.3876  2.5554
$\beta_{NIG}$        0.0386   0.5954  -0.0664  -0.2115  -0.0758 -0.4672   0.0146   0.8809  -0.0589  -0.1416   0.2060 -0.6352
$\gamma_{NIG}$       1.1394   1.2062   1.1477   0.8904   1.1531  1.8641   1.3133   1.4099   1.2568   1.2202   1.2132  2.0128


## Copula smi_jivr

        SP500  beta_1  beta_2  beta_3  beta_4  beta_5
SP500    1.00   -0.43   -0.61    0.05   -0.08   -0.41
beta_1  -0.43    1.00   -0.04    0.03    0.07    0.13
beta_2  -0.61   -0.04    1.00   -0.01    0.17    0.56
beta_3   0.05    0.03   -0.01    1.00    0.68   -0.31
beta_4  -0.08    0.07    0.17    0.68    1.00   -0.08
beta_5  -0.41    0.13    0.56   -0.31   -0.08    1.00


## JIVR parameters: smi_jivr_2022 vs wrds_2022

                        SMI                                              S&P 500                                            
                   \betas_1 \betas_2 \betas_3 \betas_4 \betas_5   SP500 \betas_1 \betas_2 \betas_3 \betas_4 \betas_5   SP500
Row                                                                                                                         
$\alpha$             0.0012   0.0033  -0.0030  -0.0105  -0.0027  3.5977   0.0000   0.0078  -0.0005  -0.0011  -0.0011  2.5885
$\theta_1$           0.9933  -0.0324   0.0000   0.0238   0.0000  0.0000   0.9962  -0.0202   0.0076   0.0074   0.0076  0.0000
$\theta_2$           0.0033   0.9014   0.0000   0.0041   0.0130  0.0000   0.0050   0.8644   0.0000   0.0000   0.0000  0.0000
$\theta_3$           0.0000   0.0000   1.0169   0.0227  -0.0116  0.0000   0.0042  -0.0253   0.9981   0.0000  -0.0074  0.0000
$\theta_4$           0.0000   0.0000  -0.0889   0.8764   0.0000  0.0000   0.0000   0.0000  -0.0541   0.9421   0.0000  0.0000
$\theta_5$           0.0000   0.0000   0.0598   0.0000   0.8116  0.0000   0.0000  -0.0347   0.0160   0.0115   0.9439  0.0000
$\nu$                0.0000   0.0509   0.0000   0.0000   0.0000  0.0000   0.0000   0.1045   0.0000   0.0000   0.0000  0.0000
$\sigma\sqrt{252}$   0.0000   0.3343   0.2862   0.2280   0.0756  0.0000   0.0000   0.5464   0.2282   0.2151   0.1298  0.0000
$\omega$             0.2452   0.0000   0.0000   0.0000   0.0000  1.0162   0.2710   0.0000   0.0000   0.0000   0.0000  1.0140
$\kappa$             0.7122   0.9569   0.9964   0.9838   0.8894  0.7696   0.7921   0.9826   0.9954   0.9968   0.9918  0.8925
$a$                  0.1598   0.0742   0.1243   0.2425   0.1469  0.0762   0.1294   0.0913   0.1462   0.1330   0.1312  0.0534
$\gamma$            -0.1279  -2.2165   0.5385   0.4885   0.1821  1.8178  -0.3634  -1.9530   0.1006   0.0234  -0.2123  2.6122
$\beta_{NIG}$        0.1006   0.7295  -0.0822  -0.1982  -0.0740 -0.5347  -0.0135   0.9244  -0.0559  -0.1276   0.1669 -0.6898
$\gamma_{NIG}$       1.1797   1.4154   1.1996   1.0012   1.1745  1.9112   1.3274   1.4554   1.3025   1.2521   1.2162  2.1091


## Copula smi_jivr_2022

        SP500  beta_1  beta_2  beta_3  beta_4  beta_5
SP500    1.00   -0.44   -0.65    0.07   -0.10   -0.42
beta_1  -0.44    1.00   -0.01   -0.01    0.03    0.07
beta_2  -0.65   -0.01    1.00   -0.06    0.16    0.58
beta_3   0.07   -0.01   -0.06    1.00    0.67   -0.42
beta_4  -0.10    0.03    0.16    0.67    1.00   -0.20
beta_5  -0.42    0.07    0.58   -0.42   -0.20    1.00


## Simulated test paths and surface ablation (smi_jivr)

# Surface ablation: deep agent without IV information

Test paths of each simulator (7,500); ablated agent = no beta_1..5 and h_1..h_5 in the state.

## Performance

data_version                           problem              strategy  Avg P&L  Std P&L  CVaR95    MSE   SMSE  Avg cost  Rebalancing underlying %  Rebalancing option %  Tracking-error breach %
    smi_jivr     HO_C63ATM1_P63ATM1__HI_C84ATM   Delta-gamma (daily)  -0.7160   0.8871  2.3653 1.2996 1.0253    0.8586                  100.0000               99.6282                   0.1067
    smi_jivr     HO_C63ATM1_P63ATM1__HI_C84ATM  Delta-gamma no-trade  -0.3133   0.8922  1.4260 0.8942 0.4422    0.4679                    1.4991                1.4991                   0.0267
    smi_jivr     HO_C63ATM1_P63ATM1__HI_C84ATM         Deep RL agent  -0.1807   0.8741  1.1576 0.7967 0.3257    0.3345                   51.3826               51.3768                   0.1333
    smi_jivr     HO_C63ATM1_P63ATM1__HI_C84ATM Deep RL agent (no IV)  -0.1581   0.7101  0.9627 0.5292 0.2153    0.3475                   52.7643               52.7585                   0.0800
    smi_jivr HO_C63ATM1_P63ATM1__HI_underlying         Delta (daily)  -0.1990   1.5506  4.0373 2.4440 1.9659    0.2433                  100.0000                   NaN                   2.1467
    smi_jivr HO_C63ATM1_P63ATM1__HI_underlying        Delta no-trade  -0.1960   1.5521  4.0362 2.4475 1.9667    0.2407                   82.6656                   NaN                   2.1600
    smi_jivr HO_C63ATM1_P63ATM1__HI_underlying         Deep RL agent  -0.2126   1.1570  3.2878 1.3839 1.0034    0.2522                   99.9998                   NaN                   2.3733
    smi_jivr HO_C63ATM1_P63ATM1__HI_underlying Deep RL agent (no IV)  -0.1923   1.2964  3.3579 1.7176 1.3214    0.2497                   93.7194                   NaN                   2.2800


## Paired bootstrap intervals (iid over test paths, 2,000 resamples)

data_version                           problem criterion              strategy  value  CI low  CI high                   vs  vs value  diff CI low  diff CI high  test paths
    smi_jivr     HO_C63ATM1_P63ATM1__HI_C84ATM    CVaR95 Deep RL agent (no IV) 0.9627  0.9380   0.9883        Deep RL agent    1.1576      -0.2242       -0.1660        7500
    smi_jivr     HO_C63ATM1_P63ATM1__HI_C84ATM    CVaR95 Deep RL agent (no IV) 0.9627  0.9380   0.9883 Delta-gamma no-trade    1.4260      -0.5457       -0.3929        7500
    smi_jivr     HO_C63ATM1_P63ATM1__HI_C84ATM    CVaR95         Deep RL agent 1.1576  1.1270   1.1901 Delta-gamma no-trade    1.4260      -0.3510       -0.1957        7500
    smi_jivr HO_C63ATM1_P63ATM1__HI_underlying       MSE Deep RL agent (no IV) 1.7176  1.2885   2.4872        Deep RL agent    1.3839      -0.0414        1.0461        7500
    smi_jivr HO_C63ATM1_P63ATM1__HI_underlying       MSE Deep RL agent (no IV) 1.7176  1.2885   2.4872        Delta (daily)    2.4440      -1.3954       -0.3274        7500
    smi_jivr HO_C63ATM1_P63ATM1__HI_underlying       MSE         Deep RL agent 1.3839  1.2970   1.4745        Delta (daily)    2.4440      -2.0667       -0.3809        7500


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
     smi_jivr         HO_C63ATM1_P63ATM1__HI_C84ATM         Deep RL agent              0.001            0.02464                       models/smi_jivr/HO_C63ATM1_P63ATM1__HI_C84ATM/deep_agent.pt
     smi_jivr         HO_C63ATM1_P63ATM1__HI_C84ATM Deep RL agent (no IV)              0.001            0.02294                 models/smi_jivr/HO_C63ATM1_P63ATM1__HI_C84ATM/deep_agent_no_iv.pt
     smi_jivr         HO_C63ATM1_P63ATM1__HI_C84ATM  Delta-gamma no-trade              2.700            2.70000             models/smi_jivr/HO_C63ATM1_P63ATM1__HI_C84ATM/delta_gamma_no_trade.pt
     smi_jivr     HO_C63ATM1_P63ATM1__HI_underlying         Deep RL agent              0.001            0.00001                   models/smi_jivr/HO_C63ATM1_P63ATM1__HI_underlying/deep_agent.pt
     smi_jivr     HO_C63ATM1_P63ATM1__HI_underlying Deep RL agent (no IV)              0.001            0.00410             models/smi_jivr/HO_C63ATM1_P63ATM1__HI_underlying/deep_agent_no_iv.pt
     smi_jivr     HO_C63ATM1_P63ATM1__HI_underlying        Delta no-trade              0.001            0.01254         models/smi_jivr/HO_C63ATM1_P63ATM1__HI_underlying/delta_gamma_no_trade.pt
smi_jivr_2022         HO_C63ATM1_P63ATM1__HI_C84ATM         Deep RL agent              0.001            0.01913                  models/smi_jivr_2022/HO_C63ATM1_P63ATM1__HI_C84ATM/deep_agent.pt
smi_jivr_2022         HO_C63ATM1_P63ATM1__HI_C84ATM Deep RL agent (no IV)              0.001            0.02413            models/smi_jivr_2022/HO_C63ATM1_P63ATM1__HI_C84ATM/deep_agent_no_iv.pt
smi_jivr_2022         HO_C63ATM1_P63ATM1__HI_C84ATM  Delta-gamma no-trade              2.700            2.70000        models/smi_jivr_2022/HO_C63ATM1_P63ATM1__HI_C84ATM/delta_gamma_no_trade.pt
smi_jivr_2022     HO_C63ATM1_P63ATM1__HI_underlying         Deep RL agent              0.001            0.00051              models/smi_jivr_2022/HO_C63ATM1_P63ATM1__HI_underlying/deep_agent.pt
smi_jivr_2022     HO_C63ATM1_P63ATM1__HI_underlying Deep RL agent (no IV)              0.001            0.01156        models/smi_jivr_2022/HO_C63ATM1_P63ATM1__HI_underlying/deep_agent_no_iv.pt
smi_jivr_2022     HO_C63ATM1_P63ATM1__HI_underlying        Delta no-trade              0.001            0.00533    models/smi_jivr_2022/HO_C63ATM1_P63ATM1__HI_underlying/delta_gamma_no_trade.pt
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


## Historical backtest (smi_jivr_2022)

# Historical backtest, SMI straddles from 2023

Inceptions 2023-01-03 to 2026-05-20, horizon 63 trading days, observed index and option mid-quotes. Strikes: atm; option cost 2%; maturity clock trading; contract selection ex_post; stock liquidated at a cost: False.

## Sample and stale quotes

                          problem     simulator  straddles  missing straddle quotes  missing call quotes  stale straddle quote-days %  stale call quote-days %
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022        822                       22                    0                        0.747                    0.000
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022        822                       22                    0                        0.747                    0.027


## HO_C63ATM1_P63ATM1__HI_underlying

    simulator              strategy  straddles  Avg P&L  Std P&L    MSE  CVaR95  Avg cost  Rebalancing underlying %  Mean loss / P0  CVaR95 / P0
smi_jivr_2022         Delta (daily)        822  -0.1892   1.4764 2.2156  4.3530    0.1954                  100.0000          0.0448       0.7686
smi_jivr_2022        Delta no-trade        822  -0.1888   1.4763 2.2151  4.3536    0.1949                   93.0618          0.0447       0.7687
smi_jivr_2022         Deep RL agent        822  -0.2401   1.3736 1.9443  3.8406    0.2102                   99.4624          0.0506       0.6692
smi_jivr_2022 Deep RL agent (no IV)        822  -0.2956   1.5109 2.3702  4.4458    0.2061                   84.2163          0.0596       0.7649


## HO_C63ATM1_P63ATM1__HI_C84ATM

    simulator              strategy  straddles  Avg P&L  Std P&L    MSE  CVaR95  Avg cost  Rebalancing underlying %  Mean loss / P0  CVaR95 / P0
smi_jivr_2022   Delta-gamma (daily)        822  -0.9517   2.0116 4.9524  4.7482    1.0792                  100.0000          0.1664       0.9171
smi_jivr_2022  Delta-gamma no-trade        822  -0.4498   1.8496 3.6234  3.6088    0.5704                    0.4062          0.0793       0.7167
smi_jivr_2022         Deep RL agent        822   0.0779   1.5515 2.4132  2.3018    0.4552                   48.2870         -0.0103       0.4483
smi_jivr_2022 Deep RL agent (no IV)        822   0.2020   1.8075 3.3079  2.4882    0.4863                   45.1083         -0.0314       0.4839


## Block-bootstrap intervals (paired, blocks of 21, 63, 126 inception days)

                          problem     simulator              strategy criterion  block  value  CI low  CI high                   vs  diff CI low  diff CI high
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022         Delta (daily)       MSE     21 2.2156  1.2391   3.5585       Delta no-trade      -0.0020        0.0032
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022         Delta (daily)       MSE     63 2.2156  1.0569   3.8498       Delta no-trade      -0.0018        0.0027
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022         Delta (daily)       MSE    126 2.2156  1.0462   3.8570       Delta no-trade      -0.0015        0.0024
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022        Delta no-trade       MSE     21 2.2151  1.2381   3.5592       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022        Delta no-trade       MSE     63 2.2151  1.0550   3.8478       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022        Delta no-trade       MSE    126 2.2151  1.0459   3.8561       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022         Deep RL agent       MSE     21 1.9443  1.1649   3.0303       Delta no-trade      -0.8366        0.1108
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022         Deep RL agent       MSE     63 1.9443  1.0809   3.0530       Delta no-trade      -0.9333        0.1596
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022         Deep RL agent       MSE    126 1.9443  1.0772   3.0197       Delta no-trade      -0.9627        0.1636
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022 Deep RL agent (no IV)       MSE     21 2.3702  1.4408   3.5560       Delta no-trade      -0.3574        0.7286
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022 Deep RL agent (no IV)       MSE     63 2.3702  1.2990   3.7232       Delta no-trade      -0.5253        0.8294
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022 Deep RL agent (no IV)       MSE    126 2.3702  1.2714   3.5999       Delta no-trade      -0.5767        0.8599
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022         Deep RL agent       MSE     21 1.9443  1.1649   3.0303        Delta (daily)      -0.8375        0.1098
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022         Deep RL agent       MSE     63 1.9443  1.0809   3.0530        Delta (daily)      -0.9343        0.1603
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022         Deep RL agent       MSE    126 1.9443  1.0772   3.0197        Delta (daily)      -0.9626        0.1629
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022 Deep RL agent (no IV)       MSE     21 2.3702  1.4408   3.5560        Delta (daily)      -0.3591        0.7297
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022 Deep RL agent (no IV)       MSE     63 2.3702  1.2990   3.7232        Delta (daily)      -0.5270        0.8291
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022 Deep RL agent (no IV)       MSE    126 2.3702  1.2714   3.5999        Delta (daily)      -0.5784        0.8597
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022 Deep RL agent (no IV)       MSE     21 2.3702  1.4408   3.5560        Deep RL agent      -0.0528        1.0664
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022 Deep RL agent (no IV)       MSE     63 2.3702  1.2990   3.7232        Deep RL agent      -0.0045        1.0347
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022 Deep RL agent (no IV)       MSE    126 2.3702  1.2714   3.5999        Deep RL agent       0.0437        0.9747
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022   Delta-gamma (daily)    CVaR95     21 4.7482  3.6675   5.7907 Delta-gamma no-trade       0.4773        1.8749
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022   Delta-gamma (daily)    CVaR95     63 4.7482  3.5120   5.7902 Delta-gamma no-trade       0.4318        1.8645
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022   Delta-gamma (daily)    CVaR95    126 4.7482  3.5874   5.7634 Delta-gamma no-trade       0.4916        1.7104
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022  Delta-gamma no-trade    CVaR95     21 3.6088  2.9569   4.2813 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022  Delta-gamma no-trade    CVaR95     63 3.6088  2.9042   4.3455 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022  Delta-gamma no-trade    CVaR95    126 3.6088  2.9861   4.3649 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022         Deep RL agent    CVaR95     21 2.3018  1.9430   2.6100 Delta-gamma no-trade      -1.8641       -0.8335
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022         Deep RL agent    CVaR95     63 2.3018  1.8508   2.5983 Delta-gamma no-trade      -1.9313       -0.8076
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022         Deep RL agent    CVaR95    126 2.3018  1.8455   2.5550 Delta-gamma no-trade      -1.9505       -0.8407
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022 Deep RL agent (no IV)    CVaR95     21 2.4882  2.0289   2.7313 Delta-gamma no-trade      -1.7838       -0.5765
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022 Deep RL agent (no IV)    CVaR95     63 2.4882  1.9270   2.7318 Delta-gamma no-trade      -1.9077       -0.5474
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022 Deep RL agent (no IV)    CVaR95    126 2.4882  1.9010   2.7011 Delta-gamma no-trade      -1.9763       -0.5671
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022         Deep RL agent    CVaR95     21 2.3018  1.9430   2.6100  Delta-gamma (daily)      -3.2737       -1.5382
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022         Deep RL agent    CVaR95     63 2.3018  1.8508   2.5983  Delta-gamma (daily)      -3.3817       -1.4203
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022         Deep RL agent    CVaR95    126 2.3018  1.8455   2.5550  Delta-gamma (daily)      -3.4046       -1.4475
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022 Deep RL agent (no IV)    CVaR95     21 2.4882  2.0289   2.7313  Delta-gamma (daily)      -3.2042       -1.2667
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022 Deep RL agent (no IV)    CVaR95     63 2.4882  1.9270   2.7318  Delta-gamma (daily)      -3.3836       -1.1283
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022 Deep RL agent (no IV)    CVaR95    126 2.4882  1.9010   2.7011  Delta-gamma (daily)      -3.4270       -1.1850
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022 Deep RL agent (no IV)    CVaR95     21 2.4882  2.0289   2.7313        Deep RL agent      -0.0135        0.3092
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022 Deep RL agent (no IV)    CVaR95     63 2.4882  1.9270   2.7318        Deep RL agent      -0.0527        0.3120
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022 Deep RL agent (no IV)    CVaR95    126 2.4882  1.9010   2.7011        Deep RL agent      -0.0717        0.2986

## By target moneyness

                          problem     simulator              strategy  target moneyness  straddles    MSE  CVaR95  Avg P&L  Avg premium P0
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022         Delta (daily)               1.0        822 2.2156  4.3530  -0.1892          6.0466
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022        Delta no-trade               1.0        822 2.2151  4.3536  -0.1888          6.0466
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022         Deep RL agent               1.0        822 1.9443  3.8406  -0.2401          6.0466
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022 Deep RL agent (no IV)               1.0        822 2.3702  4.4458  -0.2956          6.0466
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022   Delta-gamma (daily)               1.0        822 4.9524  4.7482  -0.9517          6.0466
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022  Delta-gamma no-trade               1.0        822 3.6234  3.6088  -0.4498          6.0466
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022         Deep RL agent               1.0        822 2.4132  2.3018   0.0779          6.0466
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022 Deep RL agent (no IV)               1.0        822 3.3079  2.4882   0.2020          6.0466

