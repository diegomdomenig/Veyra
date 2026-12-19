# r2_in35_no_sell_into_strength__np

IN35: the price is up, the window is open, and the usual sellers are absent. (i) at least 3 distinct officers or directors (people) with a sale (code S, VLINK excluded) known in each of the 3 previous years; (ii) Z(t - 63, t - 1) >= 1.5 (industry-relative log return over sigma63 sqrt(63)); (iii) the firm's usual trading window (catalogue I11: the densest run of its insiders' non-plan trade days by session of the quarter, over 12 previous quarters) opened 10 to 40 sessions before t; (iv) no such sale known in the last 40 sessions; score +1 while all hold, for at most 40 sessions of a run, 0 elsewhere; (iv) on sales without a 10b5-1 flag only (plan sales do not break the silence; variant c).

Family IN, catalogue idea IN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.44** |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.72 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.44 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 316% / 27% / 96% |
| rank IC (1 session ahead), mean | 0.0149 |
| IC information ratio, annualised | 2.14 |
| IC t-stat (Newey-West, 10 lags) | 1.51 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0240 / 1.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.11 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | 0.06 |
| annual return, net of 5 bps | 0.41% |
| daily turnover | 1.2% |
| cost-model cost a year | 0.47% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.24% / 0.40% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 6% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | -0.06 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | -0.03 | -0.34 |
| residual Sharpe after momentum and reversal | 0.72 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | -0.04 |
| rank IC x 100 | 1.49 | -0.04 |
| IC t-stat | 1.51 | -0.09 |
| P&L t-stat, gross, unsmoothed | -0.11 | -1.14 |
| Sharpe, gross, best-net half-life | 0.44 | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | -0.11 |
| best-net half-life | 40 | 20 |
| style R² | 0.27 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.44 | **0.72** | 0.06 | -0.14 | 0.16 |
| unsmoothed (h0) | -0.03 | 0.33 | 0.00 | -0.14 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.30 | -0.30 | -0.05 | 0.10 | -0.05 | -0.21 | 0.17 | 0.39 | 0.04 | 0.11 | -0.08 | -0.17 | -0.17 | -0.13 | 0.01 | 0.27 | 0.99 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | -0.03 | -0.40% | 0.35% | 2.8% |
| 2 | -0.29 | -0.11 | -0.35% | 0.20% | 1.6% |
| 5 | -0.15 | 0.01 | -0.18% | 0.17% | 1.3% |
| 10 | 0.07 | 0.22 | 0.09% | 0.15% | 1.2% |
| 20 | 0.18 | 0.30 | 0.23% | 0.13% | 1.0% |
| 40 | 0.29 | 0.44 | 0.41% | 0.15% | 1.2% |
| 60 | 0.18 | 0.34 | 0.27% | 0.17% | 1.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.49 | 1.07 | 1.40 | 1.51 | 1.46 | 0.80 | 0.02 | -0.18 | 0.53 | 0.28 | -0.14 | -0.11 | -0.16 | -0.20 | -0.01 | 0.53 | 0.18 | 0.05 | -0.31 | -0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | 0.28 | -0.00 | n/a | n/a | 0.28 | -0.00 |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 5.01 | 0.90 | 0.76 | 1.12 | 0.69 | 0.90 | 0.76 |
| 2015 | -0.54 | 1.70 | 1.45 | 1.43 | 0.56 | 1.70 | 1.45 |
| 2016 | 9.32 | 1.25 | 0.95 | -0.71 | -1.89 | 1.25 | 0.95 |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | -1.10 | 0.11 | -0.16 | 1.06 | 0.42 | 0.11 | -0.16 |
| 2019 | 12.88 | -1.22 | -1.48 | -1.83 | -1.95 | -1.22 | -1.48 |
| 2020 | 1.21 | 0.15 | -0.00 | -0.89 | -1.14 | 0.15 | -0.00 |
| 2021 | -4.18 | 0.59 | 0.49 | 0.80 | 0.35 | 0.59 | 0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.44

- Top 1% of name-days: 316% of the gross P&L (27% of the absolute contributions); top 10 names: 96%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 0.62% against 0.62%).
- Against the market: long side 0.24% a year (Sharpe 0.14), short side 0.40% (Sharpe 0.39; positive = its names lagged the market); long share 38%. Raw: long 3.76%, short -3.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 0.40% | 0.66 | 0.06 |
| mid | 30% | 0.19% | 0.27 | 0.07 |
| high | 5% | 0.03% | 0.04 | 0.11 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ABMD@2004-01-02 | ABMD | 0.146% | 23.6% | 575 |
| QDEL@2004-01-02 | QDEL | 0.105% | 16.9% | 600 |
| HPY@2005-08-11 |  | 0.080% | 12.9% | 297 |
| STMP@2004-01-02 | STMP | 0.075% | 12.1% | 587 |
| ACTG@2004-01-02 | ACTG | -0.060% | -9.7% | 215 |
| CXO@2007-08-03 | CXO | 0.054% | 8.7% | 587 |
| ALEX@2004-01-02 | MATX | 0.053% | 8.5% | 600 |
| FLWS@2004-01-02 | FLWS | 0.051% | 8.2% | 151 |
| GDOT@2010-07-22 | GDOT | 0.047% | 7.5% | 600 |
| APC@2004-01-02 | APC | 0.046% | 7.4% | 449 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-28 | ABMD@2004-01-02 | ABMD | 0.01999 | 29.3% | 0.5854% | 9.5% |  |
| 2015-03-24 | ABMD@2004-01-02 | ABMD | 0.02196 | 18.0% | 0.3950% | 6.4% |  |
| 2020-03-17 | QDEL@2004-01-02 | QDEL | 0.01497 | 26.2% | 0.3923% | 6.3% |  |
| 2020-07-10 | ALEX@2004-01-02 | MATX | 0.01171 | 33.4% | 0.3908% | 6.3% |  |
| 2015-02-12 | STMP@2004-01-02 | STMP | 0.01809 | 19.5% | 0.3519% | 5.7% |  |
| 2020-05-11 | QDEL@2004-01-02 | QDEL | 0.01107 | 31.7% | 0.3516% | 5.7% |  |
| 2015-03-25 | STMP@2004-01-02 | STMP | 0.01953 | 16.3% | 0.3176% | 5.1% |  |
| 2020-03-13 | ALEX@2004-01-02 | MATX | 0.01640 | 19.3% | 0.3163% | 5.1% |  |
| 2020-03-13 | PXD@2004-01-02 | PXD | 0.01799 | 16.5% | 0.2964% | 4.8% |  |
| 2020-03-16 | AMED@2004-01-02 | AMED | 0.01590 | -17.3% | -0.2754% | -4.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.03

- Top 1% of name-days: -1713% of the gross P&L (35% of the absolute contributions); top 10 names: 481%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.03% against -0.04%).
- Against the market: long side -0.36% a year (Sharpe -0.23), short side 0.34% (Sharpe 0.49; positive = its names lagged the market); long share 2259%. Raw: long 1.46%, short -1.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -543% | 0.23% | 0.46 | 0.02 |
| mid | 303% | -0.13% | -0.22 | 0.02 |
| high | 339% | -0.14% | -0.20 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SMG@2004-01-02 | SMG | -0.064% | 153.4% | 157 |
| IR@2004-01-02 | TT | -0.047% | 113.4% | 157 |
| DOV@2004-01-02 | DOV | -0.045% | 107.7% | 157 |
| WLP@2004-01-02 | ANTM | -0.043% | 103.8% | 157 |
| CERN@2004-01-02 | CERN | 0.041% | -99.6% | 157 |
| CD@2004-01-02 | CAR | -0.037% | 89.9% | 157 |
| PEGA@2004-01-02 | PEGA | -0.037% | 89.2% | 157 |
| HUM@2004-01-02 | HUM | -0.036% | 86.0% | 157 |
| ANSS@2004-01-02 | ANSS | 0.034% | -81.6% | 157 |
| CACC@2004-01-02 | CACC | 0.034% | -81.4% | 157 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-17 | QDEL@2004-01-02 | QDEL | 0.01162 | 26.2% | 0.3044% | -73.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00236 | 124.5% | -0.2941% | 70.9% |  |
| 2021-12-17 | CERN@2004-01-02 | CERN | 0.02270 | 12.9% | 0.2936% | -70.7% |  |
| 2020-03-13 | ALEX@2004-01-02 | MATX | 0.01485 | 19.3% | 0.2866% | -69.1% |  |
| 2020-03-18 | GDOT@2010-07-22 | GDOT | 0.00939 | -29.7% | -0.2789% | 67.2% |  |
| 2020-03-12 | PXD@2004-01-02 | PXD | 0.01995 | -13.6% | -0.2715% | 65.4% |  |
| 2020-03-13 | PXD@2004-01-02 | PXD | 0.01627 | 16.5% | 0.2681% | -64.6% |  |
| 2020-03-12 | PEGA@2004-01-02 | PEGA | 0.02056 | -12.5% | -0.2571% | 62.0% |  |
| 2020-03-12 | GLW@2004-01-02 | GLW | 0.01945 | -11.6% | -0.2251% | 54.3% |  |
| 2020-03-12 | SMG@2004-01-02 | SMG | 0.02043 | -10.9% | -0.2220% | 53.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.25 | 1.51 | 1.15 |

## Trials

Trials in this window, every evaluation counted: **73,537**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
