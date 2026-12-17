# r2_pr2_lowrisk_short_leg_kink__iv_xsty

iv63 hinge, neutral also to residual volatility and turnover (liquidity).

Family PX-R, catalogue idea PR2; neutralisation: industry+style:beta,vol,size,resvol,liquidity; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.51 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.68 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -149% / 13% / -36% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.32 |
| IC t-stat (Newey-West, 10 lags) | 4.17 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 4.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.75 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.33 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | 0.34% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.94% / -0.01% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style:beta,vol,size,resvol,liquidity** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.57.

| metric | **industry+style:beta,vol,size,resvol,liquidity** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | -0.01 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.56 | -0.01 |
| residual Sharpe after momentum and reversal | 0.51 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.11 |
| rank IC x 100 | 0.31 | 0.74 |
| IC t-stat | 4.17 | 5.11 |
| P&L t-stat, gross, unsmoothed | 1.75 | -0.03 |
| Sharpe, gross, best-net half-life | 0.54 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | -0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.33 | 0.87 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style:beta,vol,size,resvol,liquidity): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.56 | **0.51** | 0.04 | 0.00 | 0.01 |
| unsmoothed (h0) | 0.56 | 0.51 | 0.04 | 0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.07 | -0.42 | 0.20 | -0.03 | -0.30 | -0.02 | -0.04 | 0.07 | 0.13 | -0.03 | 0.07 | 0.30 | 0.06 | -0.12 | 0.33 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.33 | 0.56 | -0.52% | 1.15% | 9.1% |
| 2 | -0.11 | 0.51 | -0.17% | 0.72% | 5.7% |
| 5 | 0.01 | 0.52 | 0.01% | 0.58% | 4.6% |
| 10 | 0.07 | 0.53 | 0.12% | 0.50% | 3.9% |
| 20 | 0.13 | 0.54 | 0.23% | 0.43% | 3.4% |
| 40 | 0.18 | 0.54 | 0.31% | 0.38% | 3.1% |
| 60 | 0.19 | 0.54 | 0.34% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.31 | 0.29 | 0.29 | 0.31 | 0.31 | 0.32 | 0.30 | 0.30 | 0.32 | 0.30 | 0.31 | 0.32 | 0.31 | 0.30 | 0.32 | 0.31 | 0.31 | 0.30 | 0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.51 | 2.13 | 0.95 | 2.13 | 0.95 | 1.65 | 1.19 |
| 2013 | 0.23 | 0.23 | -0.89 | 0.23 | -0.89 | 0.74 | 0.32 |
| 2014 | 0.23 | 0.62 | -0.50 | 0.62 | -0.50 | 0.83 | 0.45 |
| 2015 | 0.23 | 1.66 | 0.81 | 1.66 | 0.81 | 1.05 | 0.72 |
| 2016 | 0.10 | -0.83 | -1.65 | -0.83 | -1.65 | 0.24 | -0.09 |
| 2017 | 0.26 | -0.64 | -1.72 | -0.64 | -1.72 | 0.32 | -0.09 |
| 2018 | 0.29 | 1.97 | 0.85 | 1.97 | 0.85 | 1.13 | 0.74 |
| 2019 | 0.38 | 0.57 | -0.46 | 0.57 | -0.46 | -0.35 | -0.73 |
| 2020 | 0.21 | -0.47 | -1.17 | -0.47 | -1.17 | -0.74 | -1.05 |
| 2021 | 0.66 | 1.20 | 0.57 | 1.20 | 0.57 | 1.19 | 0.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.56

- Top 1% of name-days: -149% of the gross P&L (13% of the absolute contributions); top 10 names: -36%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.03% against 0.87%).
- Against the market: long side 0.81% a year (Sharpe 0.63), short side 0.03% (Sharpe 0.02; positive = its names lagged the market); long share 97%. Raw: long 8.66%, short -7.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.38% | 0.36 | 0.34 |
| mid | 26% | 0.23% | 0.24 | 0.34 |
| high | 31% | 0.27% | 0.31 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SKYW@2004-01-02 | SKYW | -0.045% | -5.1% | 2517 |
| MGNX@2013-10-10 | MGNX | -0.044% | -5.0% | 1696 |
| EXAS@2004-01-02 | EXAS | -0.042% | -4.8% | 2517 |
| SM@2004-01-02 | SM | -0.041% | -4.7% | 2307 |
| ANAB@2017-01-26 | ANAB | 0.040% | 4.6% | 940 |
| PTLA@2013-05-22 |  | -0.037% | -4.2% | 1399 |
| BLI@2004-01-02 | BIG | -0.036% | -4.1% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.036% | -4.1% | 2517 |
| PCR@2004-01-02 | TPC | -0.035% | -4.0% | 2517 |
| MBI@2004-01-02 | MBI | -0.035% | -4.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00115 | 230.9% | -0.2651% | -3.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00192 | 112.2% | 0.2157% | 2.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00156 | 120.1% | 0.1877% | 2.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00099 | 171.6% | 0.1707% | 2.0% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00144 | 106.0% | 0.1531% | 1.8% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | -0.00074 | 188.8% | -0.1395% | -1.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00070 | 193.5% | -0.1356% | -1.6% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00148 | 89.7% | 0.1330% | 1.5% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00163 | -81.4% | -0.1330% | -1.5% | yes |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00118 | 112.4% | -0.1321% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.58 | 0.34 | 0.00 |

## Trials

Trials in this window, every evaluation counted: **2,340**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
