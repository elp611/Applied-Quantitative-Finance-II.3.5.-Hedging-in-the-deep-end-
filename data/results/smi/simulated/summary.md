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