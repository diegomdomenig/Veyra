# r2_sh76_constraint_x_disagreement__dis_ctrl

SH76: overpricing needs both a short-sale constraint and disagreement: DIS = xr(xz(ln M_63(V / sh)) + xz(sd of the abnormal short ratio a over 63 sessions)), FINRA files and bars through t-1; CI = SH77's constraint index known at t; raw = -max(xr(CI), 0) * max(DIS, 0); Control: -DIS alone (two-sided).

Family SH, catalogue idea SH76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.12** |
| Sharpe, gross, unsmoothed | -0.39 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.05 / -0.28 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.14 / -0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -215% / 12% / -66% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.35 |
| IC t-stat (Newey-West, 10 lags) | -1.17 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0010 / -1.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.35 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.41 |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | -0.82% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.12% / -0.41% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.47.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.12 | -0.08 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.39 | -0.25 |
| residual Sharpe after momentum and reversal | 0.05 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | -0.14 | 0.01 |
| rank IC x 100 | -0.10 | 0.34 |
| IC t-stat | -1.17 | 2.51 |
| P&L t-stat, gross, unsmoothed | -1.35 | -0.75 |
| Sharpe, gross, best-net half-life | -0.12 | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 | -0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.69 | 0.86 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.12 | **0.05** | -0.03 | -0.10 | 0.04 |
| unsmoothed (h0) | -0.39 | -0.28 | -0.04 | -0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.05 | -0.10 | -0.27 | 0.32 | -0.75 | -0.05 | 0.15 | -0.06 | -0.01 | 0.13 | 0.06 | 0.01 | -0.03 | -0.16 | 0.69 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.37 | -0.39 | -2.22% | 1.33% | 10.6% |
| 2 | -0.96 | -0.32 | -1.57% | 0.79% | 6.3% |
| 5 | -0.80 | -0.27 | -1.32% | 0.62% | 4.9% |
| 10 | -0.72 | -0.26 | -1.22% | 0.52% | 4.1% |
| 20 | -0.61 | -0.23 | -1.10% | 0.43% | 3.4% |
| 40 | -0.48 | -0.17 | -0.94% | 0.36% | 2.9% |
| 60 | -0.41 | -0.12 | -0.82% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.09 | -0.09 | -0.09 | -0.08 | -0.07 | -0.07 | -0.06 | -0.06 | -0.07 | -0.07 | -0.06 | -0.07 | -0.07 | -0.07 | -0.07 | -0.08 | -0.07 | -0.06 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | -0.23 | -0.51 | 0.43 | -0.51 | -0.23 | -0.51 |
| 2013 | 0.04 | 0.57 | 0.25 | 0.39 | -0.69 | 0.57 | 0.25 |
| 2014 | -0.49 | -0.29 | -0.59 | -0.52 | -1.57 | -0.29 | -0.59 |
| 2015 | 0.15 | 1.71 | 1.36 | 0.39 | -0.82 | 1.71 | 1.36 |
| 2016 | 0.14 | 0.57 | 0.23 | 0.47 | -0.67 | 0.57 | 0.23 |
| 2017 | -0.30 | -0.90 | -1.24 | -0.49 | -1.63 | -0.90 | -1.24 |
| 2018 | 0.13 | 0.04 | -0.30 | 0.04 | -1.11 | 0.04 | -0.30 |
| 2019 | 0.05 | 0.53 | 0.13 | -0.47 | -1.82 | 0.53 | 0.13 |
| 2020 | -0.69 | -1.59 | -1.79 | -1.71 | -2.29 | -1.59 | -1.79 |
| 2021 | -0.11 | 0.08 | -0.24 | -1.22 | -2.29 | 0.08 | -0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.12

- Top 1% of name-days: -215% of the gross P&L (12% of the absolute contributions); top 10 names: -66%.
- Returns clipped at ±30%: gross Sharpe -0.14 (return a year -0.27% against -0.24%).
- Against the market: long side 0.12% a year (Sharpe 0.11), short side -0.41% (Sharpe -0.41; positive = its names lagged the market); long share -43%. Raw: long 8.00%, short -8.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1549% | 3.72% | 0.79 | 0.35 |
| mid | 921% | -2.21% | -0.76 | 0.30 |
| high | 728% | -1.75% | -0.97 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMZN@2004-01-02 | AMZN | 0.047% | -19.5% | 2517 |
| LOGI@2004-01-02 | LOGI | 0.045% | -18.9% | 2517 |
| PPC@2009-12-29 | PPC | 0.040% | -16.7% | 2493 |
| TTWO@2004-01-02 | TTWO | -0.039% | 16.3% | 2517 |
| EDMC@2009-10-02 | EDMC | -0.038% | 16.0% | 147 |
| TTEC@2004-01-02 | TTEC | 0.036% | -14.9% | 2517 |
| IPAR@2004-01-02 | IPAR | 0.035% | -14.4% | 2517 |
| FMI@2013-09-25 |  | 0.034% | -14.2% | 862 |
| DPZ@2004-07-13 | DPZ | -0.034% | 14.1% | 2517 |
| FB@2012-05-18 | FB | 0.033% | -13.8% | 2162 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00089 | 281.1% | 0.2497% | -10.4% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.00223 | 74.3% | 0.1654% | -6.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00096 | 171.6% | -0.1651% | 6.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00049 | 295.4% | 0.1435% | -6.0% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | 0.00191 | 72.5% | 0.1384% | -5.8% |  |
| 2020-08-31 | AKCA@2017-07-14 | AKCA | 0.00200 | 60.6% | 0.1211% | -5.0% |  |
| 2020-03-17 | LE@2014-04-07 | LE | 0.00201 | 60.2% | 0.1209% | -5.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00100 | 120.1% | -0.1196% | 5.0% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | 0.00159 | -73.9% | -0.1178% | 4.9% |  |
| 2018-12-27 | WATT@2014-03-28 | WATT | 0.00212 | 53.7% | 0.1141% | -4.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.39

- Top 1% of name-days: -22% of the gross P&L (11% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe -0.35 (return a year -0.57% against -0.63%).
- Against the market: long side 0.01% a year (Sharpe 0.01), short side -0.70% (Sharpe -0.90; positive = its names lagged the market); long share -1%. Raw: long 7.89%, short -8.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -394% | 2.49% | 0.68 | 0.34 |
| mid | 251% | -1.59% | -0.77 | 0.32 |
| high | 244% | -1.54% | -1.11 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TTWO@2004-01-02 | TTWO | -0.033% | 5.2% | 2517 |
| PPC@2009-12-29 | PPC | 0.032% | -5.1% | 2493 |
| DPZ@2004-07-13 | DPZ | -0.031% | 5.0% | 2517 |
| AMZN@2004-01-02 | AMZN | 0.031% | -4.9% | 2517 |
| LOGI@2004-01-02 | LOGI | 0.030% | -4.7% | 2431 |
| SIVB@2004-01-02 | SIVB | -0.030% | 4.7% | 2517 |
| EDMC@2009-10-02 | EDMC | -0.029% | 4.6% | 147 |
| CROX@2006-02-08 | CROX | -0.027% | 4.3% | 2517 |
| SM@2004-01-02 | SM | 0.026% | -4.1% | 2307 |
| HZNP@2011-07-28 | HZNP | -0.026% | 4.1% | 2016 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00087 | 171.6% | -0.1491% | 2.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00121 | 121.7% | 0.1466% | -2.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00051 | 281.1% | 0.1439% | -2.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00108 | 119.6% | 0.1291% | -2.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00106 | 120.1% | -0.1269% | 2.0% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.00169 | 74.3% | 0.1256% | -2.0% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00115 | 108.3% | -0.1248% | 2.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00057 | 193.5% | 0.1109% | -1.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00093 | 112.2% | -0.1043% | 1.7% |  |
| 2017-04-04 | GNCMA@2004-01-02 | GNCMA | 0.00157 | 62.4% | 0.0982% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.14 | -0.22 |

## Trials

Trials in this window, every evaluation counted: **79,207**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
