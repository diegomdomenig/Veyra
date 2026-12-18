# r2_fl28_rare_item_reaction_drift__level_h21

FL28 rarity level: u - 0.5 summed over non-earnings 8-Ks (no reaction), u the rank of the filing's item surprisal for the firm among the prior 231 sessions' filings; held sessions t0+1 .. t0+21.

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.47 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.54 / 0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -45% / 14% / -27% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.11 |
| IC t-stat (Newey-West, 10 lags) | -0.35 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 59% |
| event IC (scored names only), mean / t-stat | 0.0018 / 2.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.63 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -0.07% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.09% / 0.52% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.40 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.20 | 0.20 |
| residual Sharpe after momentum and reversal | 0.47 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.44 |
| rank IC x 100 | -0.02 | -0.05 |
| IC t-stat | -0.35 | -0.77 |
| P&L t-stat, gross, unsmoothed | 0.63 | 0.64 |
| Sharpe, gross, best-net half-life | 0.49 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.49 | **0.47** | 0.04 | -0.01 | 0.03 |
| unsmoothed (h0) | 0.20 | 0.17 | 0.02 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.11 | -0.08 | 0.07 | 0.01 | -0.15 | 0.15 | 0.05 | 0.19 | 0.08 | -0.13 | -0.13 | 0.03 | -0.16 | 0.05 | 0.11 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.58 | 0.20 | -1.76% | 1.72% | 13.7% |
| 2 | -1.31 | 0.04 | -1.46% | 1.26% | 10.0% |
| 5 | -1.22 | -0.05 | -1.36% | 1.05% | 8.4% |
| 10 | -1.02 | -0.03 | -1.14% | 0.85% | 6.8% |
| 20 | -0.70 | 0.09 | -0.79% | 0.64% | 5.1% |
| 40 | -0.31 | 0.31 | -0.36% | 0.46% | 3.7% |
| 60 | -0.06 | 0.49 | -0.07% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.01 | -0.01 | -0.02 | -0.03 | -0.04 | -0.01 | -0.03 | -0.01 | -0.05 | -0.05 | -0.02 | -0.03 | 0.00 | -0.01 | 0.01 | 0.01 | -0.01 | -0.02 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.14 | 0.23 | -0.43 | -0.51 | -2.68 | 0.23 | -0.43 |
| 2013 | -0.04 | 0.40 | -0.31 | -0.92 | -3.34 | 0.40 | -0.31 |
| 2014 | 0.10 | -0.08 | -0.74 | -0.83 | -3.09 | -0.08 | -0.74 |
| 2015 | 0.05 | 2.29 | 1.79 | 1.97 | 0.01 | 2.29 | 1.79 |
| 2016 | -0.04 | 0.14 | -0.39 | 0.78 | -0.90 | 0.14 | -0.39 |
| 2017 | -0.30 | -1.17 | -1.83 | -0.94 | -2.97 | -1.17 | -1.83 |
| 2018 | 0.17 | 1.49 | 0.92 | 0.77 | -1.08 | 1.49 | 0.92 |
| 2019 | -0.03 | -0.64 | -1.18 | -0.17 | -1.81 | -0.64 | -1.18 |
| 2020 | -0.00 | 0.87 | 0.39 | 0.28 | -1.06 | 0.87 | 0.39 |
| 2021 | 0.04 | 0.70 | 0.22 | 0.75 | -0.73 | 0.70 | 0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.49

- Top 1% of name-days: -45% of the gross P&L (14% of the absolute contributions); top 10 names: -27%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 0.60% against 0.57%).
- Against the market: long side 0.09% a year (Sharpe 0.12), short side 0.52% (Sharpe 0.55; positive = its names lagged the market); long share 14%. Raw: long 7.93%, short -7.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -9% | -0.05% | -0.07 | 0.31 |
| mid | 29% | 0.17% | 0.21 | 0.32 |
| high | 80% | 0.46% | 0.62 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DW@2004-01-02 | LCII | -0.056% | -9.8% | 2517 |
| GME@2004-01-02 | GME | 0.056% | 9.7% | 2285 |
| TDW@2004-01-02 | TDW | 0.047% | 8.1% | 1465 |
| GPI@2004-01-02 | GPI | -0.045% | -7.8% | 2517 |
| PATK@2004-01-02 | PATK | -0.042% | -7.3% | 1491 |
| SKYW@2004-01-02 | SKYW | 0.041% | 7.1% | 2517 |
| FOLD@2007-05-31 | FOLD | -0.040% | -7.1% | 1783 |
| BR.Tw@2007-03-22 | BR | -0.040% | -7.0% | 2517 |
| IMMU@2004-01-02 |  | -0.040% | -6.9% | 926 |
| ROL@2004-01-02 | ROL | -0.038% | -6.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00141 | 134.8% | 0.1902% | 3.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00194 | 98.0% | -0.1898% | -3.3% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00168 | 108.0% | 0.1816% | 3.2% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00193 | 86.9% | -0.1680% | -2.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00085 | 193.5% | -0.1654% | -2.9% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00225 | 70.5% | -0.1587% | -2.8% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00198 | 77.5% | -0.1534% | -2.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00153 | 99.8% | -0.1532% | -2.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00133 | 103.9% | 0.1378% | 2.4% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00142 | 92.6% | -0.1313% | -2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.20

- Top 1% of name-days: 91% of the gross P&L (14% of the absolute contributions); top 10 names: -29%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.18% against 0.22%).
- Against the market: long side -0.09% a year (Sharpe -0.10), short side 0.36% (Sharpe 0.41; positive = its names lagged the market); long share -35%. Raw: long 7.73%, short -7.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.05% | 0.06 | 0.31 |
| mid | -3% | -0.01% | -0.01 | 0.32 |
| high | 82% | 0.18% | 0.27 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ADNT@2016-10-31 | ADNT | 0.035% | 16.2% | 1048 |
| X@2004-01-02 | X | -0.035% | -16.2% | 2517 |
| LC@2014-12-11 | LC | -0.033% | -15.0% | 819 |
| ROL@2004-01-02 | ROL | -0.032% | -14.9% | 2517 |
| AVII@2004-01-02 | SRPT | 0.032% | 14.7% | 2328 |
| FLR@2004-01-02 | FLR | 0.032% | 14.7% | 2517 |
| RRGB@2004-01-02 | RRGB | -0.032% | -14.6% | 2517 |
| WFR@2004-01-02 | SUNE | 0.031% | 14.4% | 671 |
| UAUA@2006-02-02 | UAL | -0.031% | -14.4% | 2517 |
| GPI@2004-01-02 | GPI | -0.031% | -14.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00090 | 230.9% | -0.2076% | -9.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00119 | 172.2% | 0.2049% | 9.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00145 | 134.8% | 0.1962% | 9.1% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00139 | 103.9% | 0.1448% | 6.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00109 | 130.4% | 0.1419% | 6.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00147 | 92.7% | 0.1360% | 6.3% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00142 | 92.6% | -0.1318% | -6.1% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00154 | -85.4% | 0.1312% | 6.1% | yes |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00128 | 98.0% | -0.1252% | -5.8% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00131 | -89.9% | 0.1182% | 5.5% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | -0.11 | 0.00 |

## Trials

Trials in this window, every evaluation counted: **23,368**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
