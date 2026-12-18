# r2_fq16_loss_firm_rd_driven__ctrl_oi

Control: operating income / average assets among loss firms (loss size).

Family FU-Q, catalogue idea FQ16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.24** |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.38 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.33 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -67% / 13% / 23% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 1.95 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 2.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.09 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.09 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | 0.40% |
| daily turnover | 3.8% |
| cost-model cost a year | 2.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.16% / -0.02% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 14% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.24 | 0.16 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.03 | -0.00 |
| residual Sharpe after momentum and reversal | 0.38 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.35 |
| rank IC x 100 | 0.32 | 0.76 |
| IC t-stat | 1.95 | 3.77 |
| P&L t-stat, gross, unsmoothed | 0.09 | -0.01 |
| Sharpe, gross, best-net half-life | 0.24 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | 0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.24 | **0.38** | -0.23 | -0.07 | 0.05 |
| unsmoothed (h0) | 0.03 | 0.14 | -0.23 | -0.05 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.05 | -0.24 | 0.02 | 0.06 | -0.14 | -0.20 | 0.06 | -0.25 | 0.11 | 0.20 | 0.27 | 0.39 | 0.22 | -0.19 | 0.24 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | 0.03 | -0.77% | 0.68% | 5.4% |
| 2 | -0.13 | 0.04 | -0.63% | 0.57% | 4.5% |
| 5 | -0.10 | 0.06 | -0.49% | 0.54% | 4.3% |
| 10 | -0.07 | 0.08 | -0.35% | 0.52% | 4.1% |
| 20 | -0.06 | 0.09 | -0.29% | 0.50% | 4.0% |
| 40 | 0.02 | 0.17 | 0.08% | 0.49% | 3.9% |
| 60 | 0.09 | 0.24 | 0.40% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.34 | 0.34 | 0.33 | 0.30 | 0.33 | 0.34 | 0.34 | 0.34 | 0.35 | 0.36 | 0.36 | 0.36 | 0.36 | 0.37 | 0.38 | 0.40 | 0.39 | 0.45 | 0.42 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.24 | -0.09 | -0.24 | -0.77 | -0.93 | -0.09 | -0.24 |
| 2013 | 0.26 | 0.72 | 0.55 | 0.48 | 0.28 | 0.72 | 0.55 |
| 2014 | 1.31 | 0.75 | 0.60 | 1.81 | 1.61 | 0.75 | 0.60 |
| 2015 | -0.39 | -0.95 | -1.13 | -1.12 | -1.32 | -0.95 | -1.13 |
| 2016 | 0.69 | 1.49 | 1.34 | 1.44 | 1.26 | 1.49 | 1.34 |
| 2017 | -0.16 | -1.42 | -1.55 | -1.35 | -1.51 | -1.42 | -1.55 |
| 2018 | 0.57 | 0.37 | 0.21 | -0.02 | -0.21 | 0.37 | 0.21 |
| 2019 | -0.27 | -0.10 | -0.29 | -0.32 | -0.54 | -0.10 | -0.29 |
| 2020 | -0.00 | -0.43 | -0.58 | -1.36 | -1.54 | -0.43 | -0.58 |
| 2021 | 1.34 | 2.31 | 2.15 | 2.13 | 1.94 | 2.31 | 2.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.24

- Top 1% of name-days: -67% of the gross P&L (13% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 1.46% against 1.13%).
- Against the market: long side 1.16% a year (Sharpe 0.22), short side -0.02% (Sharpe -0.00; positive = its names lagged the market); long share 102%. Raw: long 8.99%, short -7.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 0.67% | 0.23 | 0.39 |
| mid | 32% | 0.36% | 0.12 | 0.36 |
| high | 9% | 0.10% | 0.05 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | -0.303% | -26.8% | 2517 |
| DXCM@2005-04-14 | DXCM | -0.236% | -20.9% | 2126 |
| FLGT@2016-09-29 | FLGT | 0.222% | 19.7% | 208 |
| CWEI@2004-01-02 |  | 0.221% | 19.6% | 639 |
| VRX@2004-01-02 | BHC | 0.186% | 16.4% | 1666 |
| Z@2011-07-20 | Z | 0.170% | 15.1% | 2389 |
| RMBS@2004-01-02 | RMBS | -0.156% | -13.8% | 1207 |
| DYAX@2004-01-02 |  | 0.155% | 13.8% | 544 |
| DPII@2004-01-02 | INFI | -0.147% | -13.0% | 962 |
| ASTM@2004-01-02 | VCEL | 0.144% | 12.8% | 766 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.01072 | 168.1% | -1.8020% | -16.0% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | 0.03615 | 38.4% | 1.3895% | 12.3% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.01217 | 87.0% | 1.0590% | 9.4% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00900 | 92.4% | 0.8318% | 7.4% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00943 | 86.9% | -0.8193% | -7.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00513 | 151.2% | -0.7760% | -6.9% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00910 | 82.2% | -0.7481% | -6.6% |  |
| 2012-03-20 | TRGT@2006-04-12 | TRGT | 0.02450 | -30.0% | -0.7340% | -6.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00423 | 171.6% | -0.7266% | -6.4% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.01775 | 39.7% | -0.7055% | -6.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.03

- Top 1% of name-days: -963% of the gross P&L (13% of the absolute contributions); top 10 names: -320%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.63% against 0.16%).
- Against the market: long side 0.51% a year (Sharpe 0.09), short side -0.35% (Sharpe -0.05; positive = its names lagged the market); long share 324%. Raw: long 8.34%, short -8.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 680% | 1.06% | 0.33 | 0.40 |
| mid | -292% | -0.46% | -0.14 | 0.36 |
| high | -289% | -0.45% | -0.20 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | -0.349% | -223.2% | 2514 |
| STRP@2013-08-01 |  | -0.243% | -155.5% | 557 |
| DYAX@2004-01-02 |  | 0.229% | 146.5% | 544 |
| HZNP@2011-07-28 | HZNP | 0.220% | 140.8% | 972 |
| DXCM@2005-04-14 | DXCM | -0.205% | -131.3% | 2006 |
| CWEI@2004-01-02 | CWEI | 0.187% | 119.8% | 479 |
| ASTM@2004-01-02 | VCEL | 0.183% | 117.0% | 646 |
| PI@2016-07-21 | PI | -0.180% | -115.2% | 1113 |
| TIVO@2004-01-02 | TIVO | -0.174% | -111.6% | 228 |
| TSLA@2010-06-29 | TSLA | -0.168% | -107.6% | 1710 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.01236 | 168.1% | -2.0776% | -133.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00968 | 151.2% | -1.4643% | -93.9% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.03217 | 39.7% | -1.2783% | -81.9% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | 0.03095 | 38.4% | 1.1897% | 76.3% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.01364 | 87.0% | 1.1863% | 76.0% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.01288 | 86.9% | -1.1192% | -71.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00797 | 130.4% | 1.0394% | 66.6% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00884 | 92.4% | 0.8170% | 52.4% |  |
| 2012-02-27 | DNDN@2004-01-02 | DNDN | -0.03963 | -20.5% | 0.8134% | 52.1% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00949 | 82.2% | -0.7800% | -50.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.84 | -0.05 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **50,416**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
