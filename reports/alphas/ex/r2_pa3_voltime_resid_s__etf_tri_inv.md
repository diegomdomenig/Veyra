# r2_pa3_voltime_resid_s__etf_tri_inv

__etf_tri0 on the ETF residual x min(dv / Vbar10, 3) (heavy days count more).

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.97** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.74 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.97 / 0.90 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 15% / -1% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.53 |
| IC t-stat (Newey-West, 10 lags) | 1.43 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.08 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.97 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.32 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | 0.56% |
| daily turnover | 7.1% |
| cost-model cost a year | 2.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.88% / 0.82% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.97 | 0.84 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.87 | 0.67 |
| residual Sharpe after momentum and reversal | 0.74 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 0.86 |
| rank IC x 100 | 0.14 | 0.16 |
| IC t-stat | 1.43 | 1.49 |
| P&L t-stat, gross, unsmoothed | 2.08 | 1.79 |
| Sharpe, gross, best-net half-life | 0.97 | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.97 | **0.74** | 0.01 | 0.16 | 0.12 |
| unsmoothed (h0) | 0.87 | 0.39 | 0.06 | 0.41 | 0.51 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.27 | 0.05 | -0.08 | 0.04 | 0.21 | 0.05 | -0.31 | 0.11 | -0.14 | -0.00 | 0.11 | 0.03 | 0.06 | 0.07 | 0.19 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | 0.87 | -1.18% | 2.84% | 22.5% |
| 2 | -0.04 | 0.91 | -0.08% | 1.53% | 12.1% |
| 5 | 0.03 | 0.90 | 0.05% | 1.21% | 9.6% |
| 10 | 0.05 | 0.87 | 0.08% | 1.08% | 8.5% |
| 20 | 0.13 | 0.90 | 0.22% | 0.98% | 7.8% |
| 40 | 0.27 | 0.96 | 0.45% | 0.92% | 7.3% |
| 60 | 0.32 | 0.97 | 0.56% | 0.89% | 7.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.11 | 0.12 | 0.11 | 0.10 | 0.09 | 0.07 | 0.05 | 0.02 | 0.02 | 0.04 | 0.02 | 0.03 | 0.02 | 0.02 | 0.05 | 0.03 | 0.01 | 0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.40 | 0.94 | 0.18 | 2.04 | -0.99 | 0.94 | 0.18 |
| 2013 | 0.06 | 0.93 | -0.10 | 0.31 | -2.87 | 0.93 | -0.10 |
| 2014 | 0.12 | -1.85 | -2.56 | 0.46 | -1.92 | -1.85 | -2.56 |
| 2015 | 0.08 | -1.57 | -2.30 | 0.78 | -1.55 | -1.57 | -2.30 |
| 2016 | 0.12 | 1.20 | 0.47 | 0.65 | -1.36 | 1.20 | 0.47 |
| 2017 | 0.02 | 1.45 | 0.63 | -0.27 | -2.78 | 1.45 | 0.63 |
| 2018 | 0.17 | 1.00 | 0.21 | 1.73 | -0.60 | 1.00 | 0.21 |
| 2019 | -0.48 | 2.38 | 1.60 | -1.28 | -3.41 | 2.38 | 1.60 |
| 2020 | 0.55 | 2.03 | 1.61 | 2.06 | 1.43 | 2.03 | 1.61 |
| 2021 | 0.32 | 2.30 | 1.78 | 1.20 | -0.15 | 2.30 | 1.78 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.97

- Top 1% of name-days: 70% of the gross P&L (15% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 1.66% against 1.70%).
- Against the market: long side 0.88% a year (Sharpe 0.81), short side 0.82% (Sharpe 0.79; positive = its names lagged the market); long share 52%. Raw: long 8.74%, short -7.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.29% | 0.31 | 0.34 |
| mid | 61% | 1.04% | 1.10 | 0.34 |
| high | 22% | 0.37% | 0.40 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.058% | -3.4% | 841 |
| GEB@2004-01-02 | INO | 0.045% | 2.7% | 1209 |
| MRTX@2013-07-15 | MRTX | -0.042% | -2.5% | 1016 |
| SPAQ@2018-10-02 | FSR | 0.037% | 2.2% | 203 |
| CCXI@2012-02-08 | CCXI | 0.036% | 2.1% | 435 |
| CARA@2014-01-31 | CARA | 0.035% | 2.1% | 1286 |
| AG@2010-12-15 | AG | -0.034% | -2.0% | 2169 |
| AMTX@2014-06-06 | AMTX | -0.032% | -1.9% | 121 |
| VNDA@2006-04-12 | VNDA | 0.032% | 1.9% | 2050 |
| TRUP@2014-07-18 | TRUP | -0.031% | -1.9% | 898 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00261 | 145.0% | -0.3781% | -2.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00095 | 295.4% | 0.2795% | 1.6% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00277 | 95.9% | 0.2653% | 1.6% |  |
| 2013-11-14 | TTS@2012-08-22 | TTS | 0.00536 | -39.0% | -0.2087% | -1.2% |  |
| 2020-06-01 | MYOV@2016-10-27 | MYOV | -0.00469 | 38.2% | -0.1792% | -1.1% |  |
| 2021-01-19 | LAC@2018-01-25 | LAC | -0.00558 | 30.6% | -0.1710% | -1.0% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.00327 | -50.7% | -0.1660% | -1.0% |  |
| 2020-05-05 | AKBA@2014-03-20 | AKBA | 0.00434 | 38.0% | 0.1648% | 1.0% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00177 | 85.3% | -0.1507% | -0.9% |  |
| 2014-11-04 | SALE@2013-07-19 | SALE | -0.00487 | -29.7% | 0.1445% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.87

- Top 1% of name-days: 63% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 1.91% against 1.90%).
- Against the market: long side 1.01% a year (Sharpe 0.93), short side 0.89% (Sharpe 0.74; positive = its names lagged the market); long share 53%. Raw: long 8.89%, short -6.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.61% | 0.69 | 0.33 |
| mid | 29% | 0.55% | 0.53 | 0.33 |
| high | 39% | 0.74% | 0.76 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GLNG@2004-01-02 | GLNG | 0.039% | 2.1% | 2517 |
| CSTM@2013-05-23 | CSTM | 0.034% | 1.8% | 1558 |
| INSM@2004-01-02 | INSM | 0.034% | 1.8% | 2002 |
| TK@2004-01-02 | TK | -0.032% | -1.7% | 1742 |
| LL@2007-11-09 | LL | 0.032% | 1.7% | 2075 |
| VRX@2004-01-02 | BHC | -0.029% | -1.5% | 2517 |
| GBX@2004-01-02 | GBX | 0.029% | 1.5% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.028% | -1.5% | 1423 |
| HA@2004-01-02 | HA | -0.026% | -1.4% | 2322 |
| VECO@2004-01-02 | VECO | 0.026% | 1.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00092 | 170.8% | 0.1575% | 0.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00093 | 151.2% | 0.1404% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00070 | 193.5% | -0.1352% | -0.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00075 | 172.2% | -0.1291% | -0.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00115 | 112.2% | -0.1287% | -0.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00129 | 98.0% | 0.1264% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00064 | 171.6% | 0.1104% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00089 | 119.6% | 0.1059% | 0.6% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00110 | 89.7% | -0.0984% | -0.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00094 | 99.8% | 0.0939% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.03 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **10,222**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
