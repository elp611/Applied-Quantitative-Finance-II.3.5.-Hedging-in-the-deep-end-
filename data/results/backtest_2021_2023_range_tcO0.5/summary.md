# Historical backtest, SPX straddles 2021-2023

Inceptions 2021-01-04 to 2023-08-02, horizon 63 trading days, observed index and option mid-quotes. Strikes: range; option cost 0.5%; maturity clock trading; contract selection ex_post; stock liquidated at a cost: False.

## Sample and stale quotes

                          problem simulator  straddles  missing straddle quotes  missing call quotes  stale straddle quote-days %  stale call quote-days %
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020       3245                        0                    0                          0.0                      0.0
HO_C63ATM1_P63ATM1__HI_underlying  original       3245                        0                    0                          0.0                      0.0
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020       3245                        0                    0                          0.0                      0.0
    HO_C63ATM1_P63ATM1__HI_C84ATM  original       3245                        0                    0                          0.0                      0.0


## HO_C63ATM1_P63ATM1__HI_underlying

simulator              strategy  straddles  Avg P&L  Std P&L    MSE  CVaR95  Avg cost  Rebalancing underlying %  Mean loss / P0  CVaR95 / P0
wrds_2020         Delta (daily)       3245   0.5496   1.0368 1.3771  1.8542    0.1940                   99.9985         -0.0571       0.1957
wrds_2020        Delta no-trade       3245   0.5548   1.0355 1.3800  1.8434    0.1912                   76.9745         -0.0576       0.1942
wrds_2020         Deep RL agent       3245   0.3040   0.7626 0.6739  1.5403    0.2181                  100.0000         -0.0325       0.1570
wrds_2020 Deep RL agent (no IV)       3245   0.4386   0.8202 0.8650  1.6442    0.2063                  100.0000         -0.0455       0.1643
 original         Delta (daily)       3245   0.5496   1.0368 1.3771  1.8542    0.1940                   99.9985         -0.0571       0.1957
 original        Delta no-trade       3245   0.5498   1.0366 1.3768  1.8532    0.1939                   93.8615         -0.0571       0.1956
 original         Deep RL agent       3245   0.3076   0.7592 0.6710  1.5499    0.2136                  100.0000         -0.0330       0.1581
 original Deep RL agent (no IV)       3245   0.3393   0.8978 0.9212  1.8691    0.2178                  100.0000         -0.0351       0.1851


## HO_C63ATM1_P63ATM1__HI_C84ATM

simulator              strategy  straddles  Avg P&L  Std P&L    MSE  CVaR95  Avg cost  Rebalancing underlying %  Mean loss / P0  CVaR95 / P0
wrds_2020   Delta-gamma (daily)       3245  -0.5772   0.4950 0.5782  1.7858    0.3689                   99.9990          0.0604       0.2091
wrds_2020  Delta-gamma no-trade       3245  -0.3560   0.6456 0.5435  1.5612    0.2029                    0.6069          0.0379       0.1851
wrds_2020         Deep RL agent       3245  -0.1107   0.5286 0.2917  0.8566    0.1983                   53.3704          0.0128       0.1060
wrds_2020 Deep RL agent (no IV)       3245  -0.1523   0.4683 0.2425  0.8782    0.2128                   69.5621          0.0168       0.1021
 original   Delta-gamma (daily)       3245  -0.5772   0.4950 0.5782  1.7858    0.3689                   99.9990          0.0604       0.2091
 original  Delta-gamma no-trade       3245  -0.3560   0.6456 0.5435  1.5612    0.2029                    0.6069          0.0379       0.1851
 original         Deep RL agent       3245  -0.1311   0.5909 0.3664  1.0576    0.1821                   40.7992          0.0144       0.1300
 original Deep RL agent (no IV)       3245  -0.1639   0.4726 0.2502  0.8755    0.2052                   74.0156          0.0180       0.1036


## Block-bootstrap intervals (paired, blocks of 21, 63, 126 inception days)

                          problem simulator              strategy criterion  block  value  CI low  CI high                   vs  diff CI low  diff CI high
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020         Delta (daily)       MSE     21 1.3771  1.1263   1.6284       Delta no-trade      -0.0098        0.0038
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020         Delta (daily)       MSE     63 1.3771  1.0703   1.7038       Delta no-trade      -0.0119        0.0057
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020         Delta (daily)       MSE    126 1.3771  1.0502   1.7039       Delta no-trade      -0.0131        0.0054
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020        Delta no-trade       MSE     21 1.3800  1.1306   1.6334       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020        Delta no-trade       MSE     63 1.3800  1.0704   1.7064       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020        Delta no-trade       MSE    126 1.3800  1.0496   1.7089       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020         Deep RL agent       MSE     21 0.6739  0.5338   0.8186       Delta no-trade      -0.9702       -0.4586
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020         Deep RL agent       MSE     63 0.6739  0.5336   0.8111       Delta no-trade      -1.0446       -0.3995
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020         Deep RL agent       MSE    126 0.6739  0.5523   0.8154       Delta no-trade      -1.0269       -0.4039
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020 Deep RL agent (no IV)       MSE     21 0.8650  0.7025   1.0355       Delta no-trade      -0.6936       -0.3511
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020 Deep RL agent (no IV)       MSE     63 0.8650  0.6904   1.0333       Delta no-trade      -0.7286       -0.3276
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020 Deep RL agent (no IV)       MSE    126 0.8650  0.6975   1.0325       Delta no-trade      -0.7018       -0.3241
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020         Deep RL agent       MSE     21 0.6739  0.5338   0.8186        Delta (daily)      -0.9658       -0.4563
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020         Deep RL agent       MSE     63 0.6739  0.5336   0.8111        Delta (daily)      -1.0425       -0.3984
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020         Deep RL agent       MSE    126 0.6739  0.5523   0.8154        Delta (daily)      -1.0236       -0.4037
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020 Deep RL agent (no IV)       MSE     21 0.8650  0.7025   1.0355        Delta (daily)      -0.6909       -0.3506
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020 Deep RL agent (no IV)       MSE     63 0.8650  0.6904   1.0333        Delta (daily)      -0.7254       -0.3216
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020 Deep RL agent (no IV)       MSE    126 0.8650  0.6975   1.0325        Delta (daily)      -0.6973       -0.3216
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020 Deep RL agent (no IV)       MSE     21 0.8650  0.7025   1.0355        Deep RL agent       0.0790        0.3047
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020 Deep RL agent (no IV)       MSE     63 0.8650  0.6904   1.0333        Deep RL agent       0.0496        0.3291
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020 Deep RL agent (no IV)       MSE    126 0.8650  0.6975   1.0325        Deep RL agent       0.0632        0.3293
HO_C63ATM1_P63ATM1__HI_underlying  original         Delta (daily)       MSE     21 1.3771  1.1263   1.6284       Delta no-trade      -0.0002        0.0008
HO_C63ATM1_P63ATM1__HI_underlying  original         Delta (daily)       MSE     63 1.3771  1.0703   1.7038       Delta no-trade      -0.0002        0.0009
HO_C63ATM1_P63ATM1__HI_underlying  original         Delta (daily)       MSE    126 1.3771  1.0502   1.7039       Delta no-trade      -0.0003        0.0009
HO_C63ATM1_P63ATM1__HI_underlying  original        Delta no-trade       MSE     21 1.3768  1.1262   1.6280       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying  original        Delta no-trade       MSE     63 1.3768  1.0698   1.7033       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying  original        Delta no-trade       MSE    126 1.3768  1.0502   1.7039       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent       MSE     21 0.6710  0.5244   0.8221       Delta no-trade      -0.9758       -0.4550
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent       MSE     63 0.6710  0.5246   0.8098       Delta no-trade      -1.0486       -0.4001
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent       MSE    126 0.6710  0.5497   0.8148       Delta no-trade      -1.0288       -0.4036
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE     21 0.9212  0.7730   1.0890       Delta no-trade      -0.6826       -0.2448
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE     63 0.9212  0.7763   1.0708       Delta no-trade      -0.7393       -0.1925
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE    126 0.9212  0.7752   1.0753       Delta no-trade      -0.7347       -0.1864
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent       MSE     21 0.6710  0.5244   0.8221        Delta (daily)      -0.9762       -0.4550
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent       MSE     63 0.6710  0.5246   0.8098        Delta (daily)      -1.0490       -0.4006
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent       MSE    126 0.6710  0.5497   0.8148        Delta (daily)      -1.0284       -0.4042
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE     21 0.9212  0.7730   1.0890        Delta (daily)      -0.6831       -0.2453
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE     63 0.9212  0.7763   1.0708        Delta (daily)      -0.7394       -0.1929
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE    126 0.9212  0.7752   1.0753        Delta (daily)      -0.7346       -0.1866
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE     21 0.9212  0.7730   1.0890        Deep RL agent       0.1811        0.3255
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE     63 0.9212  0.7763   1.0708        Deep RL agent       0.1685        0.3364
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE    126 0.9212  0.7752   1.0753        Deep RL agent       0.1811        0.3313
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020   Delta-gamma (daily)    CVaR95     21 1.7858  1.5830   1.9586 Delta-gamma no-trade      -0.0186        0.4221
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020   Delta-gamma (daily)    CVaR95     63 1.7858  1.5297   1.9942 Delta-gamma no-trade      -0.0269        0.4226
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020   Delta-gamma (daily)    CVaR95    126 1.7858  1.4952   2.0203 Delta-gamma no-trade      -0.0498        0.4288
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020  Delta-gamma no-trade    CVaR95     21 1.5612  1.3552   1.7649 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020  Delta-gamma no-trade    CVaR95     63 1.5612  1.2962   1.7976 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020  Delta-gamma no-trade    CVaR95    126 1.5612  1.3064   1.7565 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020         Deep RL agent    CVaR95     21 0.8566  0.7940   0.9177 Delta-gamma no-trade      -0.8993       -0.5265
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020         Deep RL agent    CVaR95     63 0.8566  0.7893   0.9247 Delta-gamma no-trade      -0.9212       -0.4900
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020         Deep RL agent    CVaR95    126 0.8566  0.7978   0.9291 Delta-gamma no-trade      -0.8854       -0.5044
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020 Deep RL agent (no IV)    CVaR95     21 0.8782  0.7982   0.9509 Delta-gamma no-trade      -0.8876       -0.5022
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020 Deep RL agent (no IV)    CVaR95     63 0.8782  0.7881   0.9597 Delta-gamma no-trade      -0.9232       -0.4587
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020 Deep RL agent (no IV)    CVaR95    126 0.8782  0.7977   0.9623 Delta-gamma no-trade      -0.8852       -0.4707
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020         Deep RL agent    CVaR95     21 0.8566  0.7940   0.9177  Delta-gamma (daily)      -1.0837       -0.7636
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020         Deep RL agent    CVaR95     63 0.8566  0.7893   0.9247  Delta-gamma (daily)      -1.0880       -0.7080
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020         Deep RL agent    CVaR95    126 0.8566  0.7978   0.9291  Delta-gamma (daily)      -1.0956       -0.6879
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020 Deep RL agent (no IV)    CVaR95     21 0.8782  0.7982   0.9509  Delta-gamma (daily)      -1.0690       -0.7315
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020 Deep RL agent (no IV)    CVaR95     63 0.8782  0.7881   0.9597  Delta-gamma (daily)      -1.0734       -0.6649
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020 Deep RL agent (no IV)    CVaR95    126 0.8782  0.7977   0.9623  Delta-gamma (daily)      -1.0881       -0.6435
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020 Deep RL agent (no IV)    CVaR95     21 0.8782  0.7982   0.9509        Deep RL agent      -0.0124        0.0559
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020 Deep RL agent (no IV)    CVaR95     63 0.8782  0.7881   0.9597        Deep RL agent      -0.0197        0.0634
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020 Deep RL agent (no IV)    CVaR95    126 0.8782  0.7977   0.9623        Deep RL agent      -0.0183        0.0666
    HO_C63ATM1_P63ATM1__HI_C84ATM  original   Delta-gamma (daily)    CVaR95     21 1.7858  1.5830   1.9586 Delta-gamma no-trade      -0.0186        0.4221
    HO_C63ATM1_P63ATM1__HI_C84ATM  original   Delta-gamma (daily)    CVaR95     63 1.7858  1.5297   1.9942 Delta-gamma no-trade      -0.0269        0.4226
    HO_C63ATM1_P63ATM1__HI_C84ATM  original   Delta-gamma (daily)    CVaR95    126 1.7858  1.4952   2.0203 Delta-gamma no-trade      -0.0498        0.4288
    HO_C63ATM1_P63ATM1__HI_C84ATM  original  Delta-gamma no-trade    CVaR95     21 1.5612  1.3552   1.7649 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM  original  Delta-gamma no-trade    CVaR95     63 1.5612  1.2962   1.7976 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM  original  Delta-gamma no-trade    CVaR95    126 1.5612  1.3064   1.7565 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95     21 1.0576  0.9723   1.1331 Delta-gamma no-trade      -0.6993       -0.3315
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95     63 1.0576  0.9430   1.1416 Delta-gamma no-trade      -0.7268       -0.2969
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95    126 1.0576  0.9387   1.1550 Delta-gamma no-trade      -0.6971       -0.3000
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     21 0.8755  0.8061   0.9428 Delta-gamma no-trade      -0.8770       -0.5105
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     63 0.8755  0.7954   0.9531 Delta-gamma no-trade      -0.9134       -0.4723
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95    126 0.8755  0.8040   0.9600 Delta-gamma no-trade      -0.8918       -0.4866
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95     21 1.0576  0.9723   1.1331  Delta-gamma (daily)      -0.9017       -0.5434
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95     63 1.0576  0.9430   1.1416  Delta-gamma (daily)      -0.9032       -0.4881
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95    126 1.0576  0.9387   1.1550  Delta-gamma (daily)      -0.9253       -0.4599
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     21 0.8755  0.8061   0.9428  Delta-gamma (daily)      -1.0654       -0.7402
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     63 0.8755  0.7954   0.9531  Delta-gamma (daily)      -1.0634       -0.6931
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95    126 0.8755  0.8040   0.9600  Delta-gamma (daily)      -1.0704       -0.6703
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     21 0.8755  0.8061   0.9428        Deep RL agent      -0.2424       -0.1227
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     63 0.8755  0.7954   0.9531        Deep RL agent      -0.2407       -0.1169
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95    126 0.8755  0.8040   0.9600        Deep RL agent      -0.2468       -0.1118

## By target moneyness

                          problem simulator              strategy  target moneyness  straddles    MSE  CVaR95  Avg P&L  Avg premium P0
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020         Delta (daily)              0.90        649 1.3999  1.6036   0.8741         13.1245
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020         Delta (daily)              0.95        649 1.8722  2.0193   0.8449         10.0292
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020         Delta (daily)              1.00        649 1.7864  2.0732   0.5948          7.9584
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020         Delta (daily)              1.05        649 1.2488  1.7154   0.3244          8.0458
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020         Delta (daily)              1.10        649 0.5782  1.5531   0.1098         10.6628
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020        Delta no-trade              0.90        649 1.4087  1.5976   0.8783         13.1245
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020        Delta no-trade              0.95        649 1.8875  2.0319   0.8498         10.0292
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020        Delta no-trade              1.00        649 1.7924  2.0709   0.6012          7.9584
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020        Delta no-trade              1.05        649 1.2408  1.6807   0.3300          8.0458
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020        Delta no-trade              1.10        649 0.5705  1.5225   0.1147         10.6628
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020         Deep RL agent              0.90        649 0.7710  1.3230   0.5193         13.1245
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020         Deep RL agent              0.95        649 0.9554  1.4618   0.5327         10.0292
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020         Deep RL agent              1.00        649 0.6900  1.5005   0.3017          7.9584
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020         Deep RL agent              1.05        649 0.5508  1.4881   0.1028          8.0458
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020         Deep RL agent              1.10        649 0.4025  1.8680   0.0636         10.6628
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020 Deep RL agent (no IV)              0.90        649 1.0318  1.3958   0.6910         13.1245
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020 Deep RL agent (no IV)              0.95        649 1.2606  1.6353   0.6920         10.0292
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020 Deep RL agent (no IV)              1.00        649 0.8318  1.5842   0.3935          7.9584
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020 Deep RL agent (no IV)              1.05        649 0.6635  1.5298   0.2112          8.0458
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020 Deep RL agent (no IV)              1.10        649 0.5376  1.9709   0.2052         10.6628
HO_C63ATM1_P63ATM1__HI_underlying  original         Delta (daily)              0.90        649 1.3999  1.6036   0.8741         13.1245
HO_C63ATM1_P63ATM1__HI_underlying  original         Delta (daily)              0.95        649 1.8722  2.0193   0.8449         10.0292
HO_C63ATM1_P63ATM1__HI_underlying  original         Delta (daily)              1.00        649 1.7864  2.0732   0.5948          7.9584
HO_C63ATM1_P63ATM1__HI_underlying  original         Delta (daily)              1.05        649 1.2488  1.7154   0.3244          8.0458
HO_C63ATM1_P63ATM1__HI_underlying  original         Delta (daily)              1.10        649 0.5782  1.5531   0.1098         10.6628
HO_C63ATM1_P63ATM1__HI_underlying  original        Delta no-trade              0.90        649 1.4001  1.6033   0.8744         13.1245
HO_C63ATM1_P63ATM1__HI_underlying  original        Delta no-trade              0.95        649 1.8721  2.0182   0.8451         10.0292
HO_C63ATM1_P63ATM1__HI_underlying  original        Delta no-trade              1.00        649 1.7858  2.0708   0.5949          7.9584
HO_C63ATM1_P63ATM1__HI_underlying  original        Delta no-trade              1.05        649 1.2483  1.7145   0.3246          8.0458
HO_C63ATM1_P63ATM1__HI_underlying  original        Delta no-trade              1.10        649 0.5776  1.5525   0.1099         10.6628
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent              0.90        649 0.7361  1.2689   0.5032         13.1245
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent              0.95        649 0.9473  1.4976   0.5131         10.0292
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent              1.00        649 0.6991  1.5135   0.3178          7.9584
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent              1.05        649 0.5456  1.4786   0.1145          8.0458
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent              1.10        649 0.4269  1.8957   0.0893         10.6628
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)              0.90        649 1.1055  1.7858   0.6837         13.1245
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)              0.95        649 1.2387  1.8453   0.6351         10.0292
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)              1.00        649 0.8002  1.6814   0.2766          7.9584
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)              1.05        649 0.7942  1.6902   0.0660          8.0458
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)              1.10        649 0.6677  2.2677   0.0352         10.6628
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020   Delta-gamma (daily)              0.90        649 0.6730  1.5544  -0.7602         13.1245
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020   Delta-gamma (daily)              0.95        649 0.6087  1.5458  -0.6773         10.0292
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020   Delta-gamma (daily)              1.00        649 0.7009  2.0636  -0.6318          7.9584
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020   Delta-gamma (daily)              1.05        649 0.5945  1.9261  -0.5040          8.0458
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020   Delta-gamma (daily)              1.10        649 0.3137  1.7000  -0.3129         10.6628
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020  Delta-gamma no-trade              0.90        649 0.5965  1.3794  -0.4291         13.1245
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020  Delta-gamma no-trade              0.95        649 0.6490  1.5347  -0.3887         10.0292
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020  Delta-gamma no-trade              1.00        649 0.5466  1.5295  -0.4721          7.9584
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020  Delta-gamma no-trade              1.05        649 0.4383  1.5233  -0.2811          8.0458
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020  Delta-gamma no-trade              1.10        649 0.4872  1.7636  -0.2087         10.6628
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020         Deep RL agent              0.90        649 0.3125  0.7840  -0.1417         13.1245
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020         Deep RL agent              0.95        649 0.4201  0.8868  -0.0720         10.0292
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020         Deep RL agent              1.00        649 0.2323  0.8544  -0.1590          7.9584
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020         Deep RL agent              1.05        649 0.2750  0.9229  -0.0700          8.0458
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020         Deep RL agent              1.10        649 0.2185  0.8150  -0.1108         10.6628
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020 Deep RL agent (no IV)              0.90        649 0.2344  0.8765  -0.1905         13.1245
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020 Deep RL agent (no IV)              0.95        649 0.3470  0.9299  -0.1473         10.0292
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020 Deep RL agent (no IV)              1.00        649 0.2067  0.8527  -0.1924          7.9584
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020 Deep RL agent (no IV)              1.05        649 0.2272  0.8798  -0.1013          8.0458
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020 Deep RL agent (no IV)              1.10        649 0.1970  0.8413  -0.1298         10.6628
    HO_C63ATM1_P63ATM1__HI_C84ATM  original   Delta-gamma (daily)              0.90        649 0.6730  1.5544  -0.7602         13.1245
    HO_C63ATM1_P63ATM1__HI_C84ATM  original   Delta-gamma (daily)              0.95        649 0.6087  1.5458  -0.6773         10.0292
    HO_C63ATM1_P63ATM1__HI_C84ATM  original   Delta-gamma (daily)              1.00        649 0.7009  2.0636  -0.6318          7.9584
    HO_C63ATM1_P63ATM1__HI_C84ATM  original   Delta-gamma (daily)              1.05        649 0.5945  1.9261  -0.5040          8.0458
    HO_C63ATM1_P63ATM1__HI_C84ATM  original   Delta-gamma (daily)              1.10        649 0.3137  1.7000  -0.3129         10.6628
    HO_C63ATM1_P63ATM1__HI_C84ATM  original  Delta-gamma no-trade              0.90        649 0.5965  1.3794  -0.4291         13.1245
    HO_C63ATM1_P63ATM1__HI_C84ATM  original  Delta-gamma no-trade              0.95        649 0.6490  1.5347  -0.3887         10.0292
    HO_C63ATM1_P63ATM1__HI_C84ATM  original  Delta-gamma no-trade              1.00        649 0.5466  1.5295  -0.4721          7.9584
    HO_C63ATM1_P63ATM1__HI_C84ATM  original  Delta-gamma no-trade              1.05        649 0.4383  1.5233  -0.2811          8.0458
    HO_C63ATM1_P63ATM1__HI_C84ATM  original  Delta-gamma no-trade              1.10        649 0.4872  1.7636  -0.2087         10.6628
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent              0.90        649 0.3023  1.1050  -0.1988         13.1245
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent              0.95        649 0.5105  1.0486  -0.0959         10.0292
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent              1.00        649 0.3701  1.0795  -0.2276          7.9584
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent              1.05        649 0.3936  1.1032  -0.0608          8.0458
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent              1.10        649 0.2553  0.8580  -0.0722         10.6628
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)              0.90        649 0.2586  0.8325  -0.1991         13.1245
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)              0.95        649 0.3548  0.9100  -0.1319         10.0292
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)              1.00        649 0.1994  0.8217  -0.2015          7.9584
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)              1.05        649 0.2373  0.9401  -0.1295          8.0458
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)              1.10        649 0.2010  0.8613  -0.1578         10.6628