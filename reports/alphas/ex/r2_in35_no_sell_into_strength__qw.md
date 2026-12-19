# r2_in35_no_sell_into_strength__qw

IN35: the price is up, the window is open, and the usual sellers are absent. (i) at least 3 distinct officers or directors (people) with a sale (code S, VLINK excluded) known in each of the 3 previous years; (ii) Z(t - 63, t - 1) >= 1.5 (industry-relative log return over sigma63 sqrt(63)); (iii) the firm's usual trading window (catalogue I11: the densest run of its insiders' non-plan trade days by session of the quarter, over 12 previous quarters) opened 10 to 40 sessions before t; (iv) no such sale known in the last 40 sessions; score +1 while all hold, for at most 40 sessions of a run, 0 elsewhere; (iv) replaced by: no such sale known since the window opened (the WINSTART session).

Family IN, catalogue idea IN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **-0.02** |
| Sharpe, gross, unsmoothed | -0.25 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.21 / 0.07 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | -0.03 / -0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -6328% / 28% / -1969% |
| rank IC (1 session ahead), mean | 0.0123 |
| IC information ratio, annualised | 1.63 |
| IC t-stat (Newey-West, 10 lags) | 1.21 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0163 / 0.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.70 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | -0.21% |
| daily turnover | 1.1% |
| cost-model cost a year | 0.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.40% / 0.40% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 6% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.02 | -0.32 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.25 | -0.44 |
| residual Sharpe after momentum and reversal | 0.21 | -0.11 |
| Sharpe, gross, returns clipped at ±30% | -0.03 | -0.30 |
| rank IC x 100 | 1.23 | 0.09 |
| IC t-stat | 1.21 | 0.18 |
| P&L t-stat, gross, unsmoothed | -0.70 | -1.46 |
| Sharpe, gross, best-net half-life | -0.02 | -0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | -0.37 |
| best-net half-life | 20 | 20 |
| style R² | 0.24 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | -0.02 | **0.21** | 0.03 | -0.11 | 0.13 |
| unsmoothed (h0) | -0.25 | 0.07 | 0.00 | -0.11 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.30 | -0.28 | -0.06 | 0.12 | -0.07 | -0.19 | 0.12 | 0.37 | 0.02 | 0.09 | -0.06 | -0.16 | -0.15 | -0.13 | -0.01 | 0.24 | 0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | -0.25 | -0.57% | 0.29% | 2.3% |
| 2 | -0.50 | -0.31 | -0.51% | 0.18% | 1.4% |
| 5 | -0.49 | -0.31 | -0.52% | 0.16% | 1.3% |
| 10 | -0.26 | -0.09 | -0.29% | 0.15% | 1.2% |
| 20 | -0.17 | -0.02 | -0.21% | 0.14% | 1.1% |
| 40 | -0.25 | -0.07 | -0.33% | 0.17% | 1.3% |
| 60 | -0.31 | -0.12 | -0.45% | 0.19% | 1.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.23 | 1.09 | 0.59 | 0.85 | 1.01 | 0.06 | -0.23 | -0.45 | 0.24 | 0.02 | -0.01 | -0.14 | 0.04 | -0.09 | -0.80 | -0.20 | -0.20 | 0.23 | 0.02 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 3.82 | -0.03 | -0.29 | 0.07 | -0.47 | -0.03 | -0.29 |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 3.31 | -0.09 | -0.29 | -0.43 | -0.76 | -0.09 | -0.29 |
| 2015 | -0.84 | 0.94 | 0.67 | 1.40 | 0.56 | 0.94 | 0.67 |
| 2016 | 13.52 | -0.30 | -0.52 | -0.31 | -1.60 | -0.30 | -0.52 |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | -0.95 | -0.21 | -0.46 | 0.56 | -0.11 | -0.21 | -0.46 |
| 2019 | 18.72 | -1.65 | -1.84 | -1.69 | -1.79 | -1.65 | -1.84 |
| 2020 | 1.16 | -0.14 | -0.31 | -1.23 | -1.50 | -0.14 | -0.31 |
| 2021 | nan | n/a | n/a | n/a | n/a | n/a | n/a |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe -0.02

- Top 1% of name-days: -6328% of the gross P&L (28% of the absolute contributions); top 10 names: -1969%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.03% against -0.02%).
- Against the market: long side -0.40% a year (Sharpe -0.23), short side 0.40% (Sharpe 0.37; positive = its names lagged the market); long share -9648%. Raw: long 3.04%, short -3.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -458% | 0.10% | 0.18 | 0.04 |
| mid | -330% | 0.07% | 0.11 | 0.05 |
| high | 888% | -0.19% | -0.24 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HPY@2005-08-11 | HPY | 0.077% | -367.9% | 282 |
| PXD@2004-01-02 | PXD | 0.063% | -302.7% | 448 |
| ACTG@2004-01-02 | ACTG | -0.063% | 301.0% | 207 |
| ALEX@2004-01-02 | MATX | 0.058% | -276.1% | 448 |
| FLWS@2004-01-02 | FLWS | 0.051% | -244.1% | 96 |
| GGI@2004-01-21 | GEO | 0.047% | -222.9% | 55 |
| MLNX@2007-02-08 |  | 0.046% | -218.4% | 387 |
| GDOT@2010-07-22 | GDOT | 0.045% | -216.2% | 448 |
| CXO@2007-08-03 | CXO | 0.044% | -212.7% | 448 |
| LHCG@2005-06-09 | LHCG | 0.044% | -208.6% | 268 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-07-10 | ALEX@2004-01-02 | MATX | 0.01206 | 33.4% | 0.4023% | -192.9% |  |
| 2020-03-13 | ADBE@2004-01-02 | ADBE | 0.01784 | 17.7% | 0.3161% | -151.5% |  |
| 2012-07-25 | LL@2007-11-09 | LL | 0.01176 | 26.8% | 0.3150% | -151.0% |  |
| 2020-03-13 | ALEX@2004-01-02 | MATX | 0.01607 | 19.3% | 0.3100% | -148.7% |  |
| 2020-03-13 | PXD@2004-01-02 | PXD | 0.01774 | 16.5% | 0.2923% | -140.2% |  |
| 2020-03-16 | LRCX@2004-01-02 | LRCX | 0.01529 | -18.4% | -0.2819% | 135.1% |  |
| 2020-03-16 | WLP@2004-01-02 | ANTM | 0.01536 | -17.1% | -0.2631% | 126.1% |  |
| 2020-03-16 | CBG@2004-06-10 | CBRE | 0.01436 | -17.2% | -0.2472% | 118.5% |  |
| 2020-03-16 | GLW@2004-01-02 | GLW | 0.01498 | -16.4% | -0.2457% | 117.8% |  |
| 2020-03-16 | PXD@2004-01-02 | PXD | 0.01551 | -15.5% | -0.2405% | 115.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.25

- Top 1% of name-days: -266% of the gross P&L (35% of the absolute contributions); top 10 names: -52%.
- Returns clipped at ±30%: gross Sharpe -0.25 (return a year -0.26% against -0.26%).
- Against the market: long side -0.57% a year (Sharpe -0.38), short side 0.33% (Sharpe 0.40; positive = its names lagged the market); long share 236%. Raw: long 1.46%, short -1.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | -0.04% | -0.10 | 0.02 |
| mid | 39% | -0.10% | -0.20 | 0.02 |
| high | 44% | -0.12% | -0.18 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALEX@2004-01-02 | MATX | 0.057% | -21.6% | 153 |
| TYL@2004-01-02 | TYL | 0.038% | -14.7% | 153 |
| SMG@2004-01-02 | SMG | -0.038% | 14.4% | 153 |
| CD@2004-01-02 | CAR | -0.033% | 12.7% | 153 |
| MTH@2004-01-02 | MTH | 0.031% | -11.9% | 153 |
| RRC@2004-01-02 | RRC | -0.029% | 11.1% | 113 |
| NDSN@2004-01-02 | NDSN | 0.028% | -10.6% | 153 |
| CACC@2004-01-02 | CACC | 0.027% | -10.5% | 139 |
| WR@2004-01-02 | EVRG | 0.027% | -10.4% | 153 |
| STRA@2004-01-02 | STRA | 0.027% | -10.3% | 153 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-13 | ADBE@2004-01-02 | ADBE | 0.01784 | 17.7% | 0.3161% | -12.1% |  |
| 2020-03-13 | ALEX@2004-01-02 | MATX | 0.01607 | 19.3% | 0.3100% | -11.8% |  |
| 2020-03-13 | PXD@2004-01-02 | PXD | 0.01774 | 16.5% | 0.2923% | -11.2% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00224 | 124.5% | -0.2783% | 10.6% |  |
| 2020-03-18 | GDOT@2010-07-22 | GDOT | 0.00927 | -29.7% | -0.2755% | 10.5% |  |
| 2020-03-16 | LRCX@2004-01-02 | LRCX | 0.01345 | -18.4% | -0.2479% | 9.5% |  |
| 2020-03-16 | WLP@2004-01-02 | ANTM | 0.01350 | -17.1% | -0.2312% | 8.8% |  |
| 2012-06-25 | VECO@2004-01-02 | VECO | 0.01953 | -11.4% | -0.2219% | 8.5% |  |
| 2020-03-17 | ALGT@2006-12-08 | ALGT | 0.01244 | 17.6% | 0.2192% | -8.4% |  |
| 2020-03-16 | CBG@2004-06-10 | CBRE | 0.01261 | -17.2% | -0.2170% | 8.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.86 | 1.52 | 1.40 |

## Trials

Trials in this window, every evaluation counted: **73,607**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
