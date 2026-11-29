# Historical backtest, SPX straddles from 2023

Inceptions 2023-01-03 to 2025-05-30, horizon 63 trading days, observed index and option mid-quotes. Strikes: atm; option cost 2%; maturity clock calendar; contract selection ex_post; stock liquidated at a cost: False.

## Sample and stale quotes

                          problem simulator  straddles  missing straddle quotes  missing call quotes  stale straddle quote-days %  stale call quote-days %
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022        604                        0                    0                          0.0                      0.0
HO_C63ATM1_P63ATM1__HI_underlying  original        604                        0                    0                          0.0                      0.0
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022        604                        0                    0                          0.0                      0.0
    HO_C63ATM1_P63ATM1__HI_C84ATM  original        604                        0                    0                          0.0                      0.0


## HO_C63ATM1_P63ATM1__HI_underlying

simulator              strategy  straddles  Avg P&L  Std P&L    MSE  CVaR95  Avg cost  Rebalancing underlying %  Mean loss / P0  CVaR95 / P0
wrds_2022         Delta (daily)        604  -0.0061   1.2599 1.5875  2.8706    0.2123                  100.0000          0.0197       0.4780
wrds_2022        Delta no-trade        604   0.0184   1.2586 1.5844  2.7882    0.1973                   60.6494          0.0161       0.4821
wrds_2022         Deep RL agent        604  -0.2425   0.9262 0.9166  2.2776    0.2278                  100.0000          0.0540       0.4794
wrds_2022 Deep RL agent (no IV)        604  -0.3595   1.0085 1.1463  2.5690    0.2347                   99.9947          0.0726       0.5346
 original         Delta (daily)        604  -0.0061   1.2599 1.5875  2.8706    0.2123                  100.0000          0.0197       0.4780
 original        Delta no-trade        604  -0.0061   1.2599 1.5874  2.8706    0.2122                   96.5659          0.0197       0.4780
 original         Deep RL agent        604  -0.2889   0.9875 1.0587  2.4737    0.2321                   99.9973          0.0618       0.5207
 original Deep RL agent (no IV)        604  -0.2711   1.0593 1.1955  2.5653    0.2376                  100.0000          0.0603       0.5232


## HO_C63ATM1_P63ATM1__HI_C84ATM

simulator              strategy  straddles  Avg P&L  Std P&L    MSE  CVaR95  Avg cost  Rebalancing underlying %  Mean loss / P0  CVaR95 / P0
wrds_2022   Delta-gamma (daily)        604  -1.0585   0.6287 1.5158  2.6904    0.9032                  100.0000          0.1767       0.4868
wrds_2022  Delta-gamma no-trade        604  -0.7532   0.4717 0.7898  1.7564    0.5586                    0.8091          0.1231       0.3027
wrds_2022         Deep RL agent        604  -0.4024   0.3714 0.2999  1.1976    0.4399                   55.4983          0.0707       0.2347
wrds_2022 Deep RL agent (no IV)        604  -0.4194   0.3714 0.3138  1.1176    0.4583                   60.0166          0.0727       0.2186
 original   Delta-gamma (daily)        604  -1.0585   0.6287 1.5158  2.6904    0.9032                  100.0000          0.1767       0.4868
 original  Delta-gamma no-trade        604  -0.7532   0.4717 0.7898  1.7564    0.5586                    0.8091          0.1231       0.3027
 original         Deep RL agent        604  -0.3799   0.3407 0.2604  1.0615    0.4501                   57.2127          0.0668       0.2090
 original Deep RL agent (no IV)        604  -0.3573   0.3964 0.2848  1.2231    0.4334                   33.5959          0.0629       0.2369


## Block-bootstrap intervals (paired, blocks of 21, 63, 126 inception days)

                          problem simulator              strategy criterion  block  value  CI low  CI high                   vs  diff CI low  diff CI high
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Delta (daily)       MSE     21 1.5875  0.9782   2.3114       Delta no-trade      -0.0744        0.0938
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Delta (daily)       MSE     63 1.5875  0.7005   2.5635       Delta no-trade      -0.0987        0.1262
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Delta (daily)       MSE    126 1.5875  0.6833   2.5932       Delta no-trade      -0.0902        0.1315
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022        Delta no-trade       MSE     21 1.5844  0.9861   2.2763       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022        Delta no-trade       MSE     63 1.5844  0.7333   2.5051       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022        Delta no-trade       MSE    126 1.5844  0.7074   2.5144       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Deep RL agent       MSE     21 0.9166  0.5465   1.3954       Delta no-trade      -1.2508       -0.1736
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Deep RL agent       MSE     63 0.9166  0.4988   1.5479       Delta no-trade      -1.5481        0.0730
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Deep RL agent       MSE    126 0.9166  0.5413   1.4694       Delta no-trade      -1.6270        0.1764
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022 Deep RL agent (no IV)       MSE     21 1.1463  0.6771   1.7501       Delta no-trade      -0.9914        0.0848
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022 Deep RL agent (no IV)       MSE     63 1.1463  0.6145   1.9321       Delta no-trade      -1.2809        0.3290
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022 Deep RL agent (no IV)       MSE    126 1.1463  0.6666   1.8129       Delta no-trade      -1.4583        0.5014
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Deep RL agent       MSE     21 0.9166  0.5465   1.3954        Delta (daily)      -1.3220       -0.1503
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Deep RL agent       MSE     63 0.9166  0.4988   1.5479        Delta (daily)      -1.6309        0.1018
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Deep RL agent       MSE    126 0.9166  0.5413   1.4694        Delta (daily)      -1.6857        0.2258
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022 Deep RL agent (no IV)       MSE     21 1.1463  0.6771   1.7501        Delta (daily)      -1.0421        0.1122
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022 Deep RL agent (no IV)       MSE     63 1.1463  0.6145   1.9321        Delta (daily)      -1.3532        0.3668
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022 Deep RL agent (no IV)       MSE    126 1.1463  0.6666   1.8129        Delta (daily)      -1.5049        0.5479
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022 Deep RL agent (no IV)       MSE     21 1.1463  0.6771   1.7501        Deep RL agent       0.0912        0.3975
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022 Deep RL agent (no IV)       MSE     63 1.1463  0.6145   1.9321        Deep RL agent       0.0642        0.4172
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022 Deep RL agent (no IV)       MSE    126 1.1463  0.6666   1.8129        Deep RL agent       0.0567        0.3805
HO_C63ATM1_P63ATM1__HI_underlying  original         Delta (daily)       MSE     21 1.5875  0.9782   2.3114       Delta no-trade      -0.0004        0.0006
HO_C63ATM1_P63ATM1__HI_underlying  original         Delta (daily)       MSE     63 1.5875  0.7005   2.5635       Delta no-trade      -0.0003        0.0005
HO_C63ATM1_P63ATM1__HI_underlying  original         Delta (daily)       MSE    126 1.5875  0.6833   2.5932       Delta no-trade      -0.0003        0.0004
HO_C63ATM1_P63ATM1__HI_underlying  original        Delta no-trade       MSE     21 1.5874  0.9780   2.3112       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying  original        Delta no-trade       MSE     63 1.5874  0.7002   2.5634       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying  original        Delta no-trade       MSE    126 1.5874  0.6832   2.5933       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent       MSE     21 1.0587  0.6111   1.6401       Delta no-trade      -1.1809        0.0401
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent       MSE     63 1.0587  0.5557   1.8340       Delta no-trade      -1.5027        0.2757
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent       MSE    126 1.0587  0.5945   1.7402       Delta no-trade      -1.6083        0.4396
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE     21 1.1955  0.7149   1.8024       Delta no-trade      -0.9079        0.0772
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE     63 1.1955  0.6349   1.9550       Delta no-trade      -1.1198        0.2556
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE    126 1.1955  0.6909   1.7864       Delta no-trade      -1.2466        0.3951
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent       MSE     21 1.0587  0.6111   1.6401        Delta (daily)      -1.1806        0.0398
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent       MSE     63 1.0587  0.5557   1.8340        Delta (daily)      -1.5028        0.2756
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent       MSE    126 1.0587  0.5945   1.7402        Delta (daily)      -1.6083        0.4395
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE     21 1.1955  0.7149   1.8024        Delta (daily)      -0.9079        0.0774
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE     63 1.1955  0.6349   1.9550        Delta (daily)      -1.1197        0.2554
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE    126 1.1955  0.6909   1.7864        Delta (daily)      -1.2466        0.3949
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE     21 1.1955  0.7149   1.8024        Deep RL agent      -0.0109        0.3319
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE     63 1.1955  0.6349   1.9550        Deep RL agent      -0.0523        0.4132
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE    126 1.1955  0.6909   1.7864        Deep RL agent      -0.0652        0.4338
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022   Delta-gamma (daily)    CVaR95     21 2.6904  2.2218   3.0522 Delta-gamma no-trade       0.5764        1.1741
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022   Delta-gamma (daily)    CVaR95     63 2.6904  2.2557   3.0554 Delta-gamma no-trade       0.6171        1.1548
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022   Delta-gamma (daily)    CVaR95    126 2.6904  2.3020   3.0268 Delta-gamma no-trade       0.6770        1.1206
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022  Delta-gamma no-trade    CVaR95     21 1.7564  1.5690   1.9607 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022  Delta-gamma no-trade    CVaR95     63 1.7564  1.5665   1.9557 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022  Delta-gamma no-trade    CVaR95    126 1.7564  1.4860   1.9540 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent    CVaR95     21 1.1976  0.8673   1.4246 Delta-gamma no-trade      -0.9581       -0.2627
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent    CVaR95     63 1.1976  0.8362   1.4224 Delta-gamma no-trade      -0.9831       -0.2381
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent    CVaR95    126 1.1976  0.8719   1.4206 Delta-gamma no-trade      -1.0149       -0.2041
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95     21 1.1176  0.8478   1.2801 Delta-gamma no-trade      -0.9937       -0.3884
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95     63 1.1176  0.8184   1.2704 Delta-gamma no-trade      -1.0326       -0.3566
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95    126 1.1176  0.8036   1.2559 Delta-gamma no-trade      -1.1175       -0.3050
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent    CVaR95     21 1.1976  0.8673   1.4246  Delta-gamma (daily)      -2.0133       -0.9485
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent    CVaR95     63 1.1976  0.8362   1.4224  Delta-gamma (daily)      -2.0272       -0.9806
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent    CVaR95    126 1.1976  0.8719   1.4206  Delta-gamma (daily)      -2.0645       -1.0003
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95     21 1.1176  0.8478   1.2801  Delta-gamma (daily)      -2.0578       -1.0674
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95     63 1.1176  0.8184   1.2704  Delta-gamma (daily)      -2.0916       -1.0793
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95    126 1.1176  0.8036   1.2559  Delta-gamma (daily)      -2.1564       -1.1158
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95     21 1.1176  0.8478   1.2801        Deep RL agent      -0.1674        0.0287
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95     63 1.1176  0.8184   1.2704        Deep RL agent      -0.1703        0.0375
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95    126 1.1176  0.8036   1.2559        Deep RL agent      -0.1686        0.0311
    HO_C63ATM1_P63ATM1__HI_C84ATM  original   Delta-gamma (daily)    CVaR95     21 2.6904  2.2218   3.0522 Delta-gamma no-trade       0.5764        1.1741
    HO_C63ATM1_P63ATM1__HI_C84ATM  original   Delta-gamma (daily)    CVaR95     63 2.6904  2.2557   3.0554 Delta-gamma no-trade       0.6171        1.1548
    HO_C63ATM1_P63ATM1__HI_C84ATM  original   Delta-gamma (daily)    CVaR95    126 2.6904  2.3020   3.0268 Delta-gamma no-trade       0.6770        1.1206
    HO_C63ATM1_P63ATM1__HI_C84ATM  original  Delta-gamma no-trade    CVaR95     21 1.7564  1.5690   1.9607 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM  original  Delta-gamma no-trade    CVaR95     63 1.7564  1.5665   1.9557 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM  original  Delta-gamma no-trade    CVaR95    126 1.7564  1.4860   1.9540 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95     21 1.0615  0.8087   1.1988 Delta-gamma no-trade      -1.0199       -0.4585
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95     63 1.0615  0.7793   1.1925 Delta-gamma no-trade      -1.0768       -0.4286
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95    126 1.0615  0.7725   1.1681 Delta-gamma no-trade      -1.1453       -0.3650
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     21 1.2231  0.8874   1.4801 Delta-gamma no-trade      -0.9664       -0.2073
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     63 1.2231  0.8504   1.4812 Delta-gamma no-trade      -1.0009       -0.1834
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95    126 1.2231  0.8284   1.4812 Delta-gamma no-trade      -1.0798       -0.1499
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95     21 1.0615  0.8087   1.1988  Delta-gamma (daily)      -2.0898       -1.1418
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95     63 1.0615  0.7793   1.1925  Delta-gamma (daily)      -2.1204       -1.1515
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95    126 1.0615  0.7725   1.1681  Delta-gamma (daily)      -2.1783       -1.1914
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     21 1.2231  0.8874   1.4801  Delta-gamma (daily)      -1.9977       -0.9067
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     63 1.2231  0.8504   1.4812  Delta-gamma (daily)      -2.0521       -0.9297
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95    126 1.2231  0.8284   1.4812  Delta-gamma (daily)      -2.1166       -0.9519
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     21 1.2231  0.8874   1.4801        Deep RL agent      -0.0218        0.3323
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     63 1.2231  0.8504   1.4812        Deep RL agent      -0.0231        0.3340
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95    126 1.2231  0.8284   1.4812        Deep RL agent      -0.0170        0.3453