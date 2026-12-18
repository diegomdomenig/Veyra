# r2_pm33_hi52_recency__xnear_w504_small

__xnear on the 504-session high, less liquid half only.

Family PM, catalogue idea PM33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.68 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.75 / 0.75 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 100% / 14% / -4% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.46 |
| IC t-stat (Newey-West, 10 lags) | 1.52 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 2.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.37 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.41 |
| Sharpe, net, traded one session later | 0.42 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | 0.82% |
| daily turnover | 4.2% |
| cost-model cost a year | 2.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.02% / 0.57% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.74 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.79 | 0.71 |
| residual Sharpe after momentum and reversal | 0.68 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.75 | 0.68 |
| rank IC x 100 | 0.12 | 0.12 |
| IC t-stat | 1.52 | 1.47 |
| P&L t-stat, gross, unsmoothed | 2.37 | 2.12 |
| Sharpe, gross, best-net half-life | 0.80 | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.43 |
| best-net half-life | 2 | 5 |
| style R² | 0.26 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.80 | **0.68** | 0.12 | 0.03 | 0.08 |
| unsmoothed (h0) | 0.79 | 0.64 | 0.13 | 0.05 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.16 | 0.22 | -0.07 | -0.06 | 0.20 | 0.31 | -0.05 | 0.38 | -0.20 | -0.14 | -0.15 | -0.18 | -0.20 | 0.18 | 0.26 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.25 | 0.79 | 0.50% | 0.84% | 6.7% |
| 2 | 0.41 | 0.80 | 0.82% | 0.53% | 4.2% |
| 5 | 0.40 | 0.75 | 0.79% | 0.44% | 3.5% |
| 10 | 0.35 | 0.68 | 0.69% | 0.39% | 3.1% |
| 20 | 0.28 | 0.59 | 0.54% | 0.35% | 2.8% |
| 40 | 0.23 | 0.53 | 0.45% | 0.32% | 2.6% |
| 60 | 0.24 | 0.52 | 0.46% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.13 | 0.14 | 0.13 | 0.15 | 0.13 | 0.12 | 0.12 | 0.11 | 0.11 | 0.10 | 0.09 | 0.09 | 0.09 | 0.09 | 0.08 | 0.10 | 0.10 | 0.07 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | 0.42 | -0.12 | 0.53 | -0.22 | 0.42 | -0.12 |
| 2013 | 0.30 | 1.08 | 0.54 | 0.84 | 0.06 | 1.08 | 0.54 |
| 2014 | -0.29 | 0.60 | 0.18 | 0.58 | -0.04 | 0.60 | 0.18 |
| 2015 | 0.36 | 0.88 | 0.46 | 1.06 | 0.49 | 0.88 | 0.46 |
| 2016 | -0.26 | -0.69 | -1.02 | -0.81 | -1.25 | -0.69 | -1.02 |
| 2017 | 0.18 | 1.54 | 1.09 | 1.39 | 0.74 | 1.54 | 1.09 |
| 2018 | 0.24 | 0.39 | -0.01 | 0.45 | -0.13 | 0.39 | -0.01 |
| 2019 | -0.10 | -0.75 | -1.11 | -0.72 | -1.22 | -0.75 | -1.11 |
| 2020 | 0.29 | 2.12 | 1.77 | 2.28 | 1.81 | 2.12 | 1.77 |
| 2021 | 0.45 | 2.06 | 1.75 | 1.90 | 1.48 | 2.06 | 1.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.80

- Top 1% of name-days: 100% of the gross P&L (14% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 1.44% against 1.59%).
- Against the market: long side 1.02% a year (Sharpe 0.53), short side 0.57% (Sharpe 0.26; positive = its names lagged the market); long share 64%. Raw: long 8.89%, short -7.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | 1.07% | 0.70 | 0.68 |
| mid | 33% | 0.53% | 0.49 | 0.32 |
| high | -0% | -0.00% | -0.26 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.067% | 4.2% | 1662 |
| BAS@2005-12-09 | BAS | -0.050% | -3.1% | 1382 |
| OLG@2004-01-02 | BRS | 0.049% | 3.1% | 1742 |
| ZGNX@2010-11-23 | ZGNX | -0.048% | -3.0% | 1573 |
| SGMS@2004-01-02 | SGMS | 0.047% | 2.9% | 2342 |
| ACOR@2006-02-10 | ACOR | -0.045% | -2.9% | 1929 |
| EDMC@2009-10-02 | EDMC | -0.045% | -2.8% | 147 |
| SGY@2004-01-02 | SGY | -0.045% | -2.8% | 901 |
| IMGN@2004-01-02 | IMGN | -0.044% | -2.8% | 1506 |
| ASPS@2009-08-10 | ASPS | 0.042% | 2.6% | 2222 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00358 | 172.2% | -0.6159% | -3.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00246 | 171.6% | 0.4215% | 2.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00129 | 230.9% | 0.2971% | 1.9% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00261 | 95.9% | 0.2506% | 1.6% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00261 | 89.7% | 0.2343% | 1.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00155 | 146.0% | 0.2265% | 1.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00223 | 96.0% | 0.2140% | 1.3% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00229 | 92.5% | 0.2118% | 1.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00217 | 95.1% | 0.2061% | 1.3% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | 0.00265 | 74.6% | 0.1974% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.79

- Top 1% of name-days: 89% of the gross P&L (12% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 1.46% against 1.59%).
- Against the market: long side 1.03% a year (Sharpe 0.53), short side 0.56% (Sharpe 0.26; positive = its names lagged the market); long share 65%. Raw: long 8.91%, short -7.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 1.03% | 0.67 | 0.68 |
| mid | 35% | 0.56% | 0.52 | 0.32 |
| high | 0% | 0.00% | 0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.064% | 4.0% | 1569 |
| BAS@2005-12-09 | BAS | -0.049% | -3.1% | 1042 |
| ZGNX@2010-11-23 | ZGNX | -0.049% | -3.1% | 1315 |
| OLG@2004-01-02 | BRS | 0.049% | 3.1% | 1730 |
| SGMS@2004-01-02 | SGMS | 0.047% | 3.0% | 1782 |
| ACOR@2006-02-10 | ACOR | -0.047% | -2.9% | 1867 |
| IMGN@2004-01-02 | IMGN | -0.045% | -2.8% | 1478 |
| CRC@2014-12-01 | CRC | -0.044% | -2.8% | 331 |
| EDMC@2009-10-02 | EDMC | -0.044% | -2.7% | 147 |
| BTE@2006-03-27 | BTE | -0.043% | -2.7% | 982 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00373 | 172.2% | -0.6419% | -4.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00249 | 171.6% | 0.4280% | 2.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00125 | 230.9% | 0.2879% | 1.8% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00276 | 95.9% | 0.2647% | 1.7% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00259 | 89.7% | 0.2325% | 1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00113 | 193.5% | -0.2177% | -1.4% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00225 | 92.5% | 0.2084% | 1.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00213 | 96.0% | 0.2049% | 1.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00215 | 95.1% | 0.2047% | 1.3% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | 0.00268 | 74.6% | 0.1999% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.19 | 3.02 |

## Trials

Trials in this window, every evaluation counted: **28,758**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
