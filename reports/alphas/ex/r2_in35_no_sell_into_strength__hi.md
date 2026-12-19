# r2_in35_no_sell_into_strength__hi

IN35: the price is up, the window is open, and the usual sellers are absent. (i) at least 3 distinct officers or directors (people) with a sale (code S, VLINK excluded) known in each of the 3 previous years; (ii) Z(t - 63, t - 1) >= 1.5 (industry-relative log return over sigma63 sqrt(63)); (iii) the firm's usual trading window (catalogue I11: the densest run of its insiders' non-plan trade days by session of the quarter, over 12 previous quarters) opened 10 to 40 sessions before t; (iv) no such sale known in the last 40 sessions; score +1 while all hold, for at most 40 sessions of a run, 0 elsewhere; (ii) replaced by: the log total return index at t - 1 within 3% of its high over the 252 sessions before t (variant a).

Family IN, catalogue idea IN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.42 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.41 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 313% / 33% / 88% |
| rank IC (1 session ahead), mean | -0.0171 |
| IC information ratio, annualised | -2.65 |
| IC t-stat (Newey-West, 10 lags) | -2.95 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0011 / 0.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.77 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -1.08 |
| annual return, net of 5 bps | -0.21% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / -0.39% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 17% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.38 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.25 | 0.37 |
| residual Sharpe after momentum and reversal | 0.42 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.42 |
| rank IC x 100 | -1.71 | -0.81 |
| IC t-stat | -2.95 | -2.13 |
| P&L t-stat, gross, unsmoothed | 0.77 | 1.24 |
| Sharpe, gross, best-net half-life | 0.40 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.03 |
| best-net half-life | 5 | 5 |
| style R² | 0.01 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.40 | **0.42** | 0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.25 | 0.25 | 0.01 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.05 | -0.05 | 0.02 | -0.04 | -0.02 | 0.04 | 0.02 | 0.02 | 0.04 | -0.01 | -0.01 | -0.02 | 0.02 | 0.01 | 0.01 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.64 | 0.25 | -1.19% | 1.32% | 10.4% |
| 2 | -0.63 | 0.21 | -0.53% | 0.64% | 5.1% |
| 5 | -0.23 | 0.40 | -0.21% | 0.50% | 4.0% |
| 10 | -0.52 | 0.03 | -0.51% | 0.44% | 3.5% |
| 20 | -0.46 | -0.05 | -0.48% | 0.30% | 2.4% |
| 40 | -0.50 | -0.15 | -0.56% | 0.24% | 1.9% |
| 60 | -0.59 | -0.24 | -0.71% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -1.71 | -1.67 | -1.06 | -1.12 | -1.00 | -0.81 | -0.28 | -0.65 | -1.47 | -1.43 | -1.48 | -1.87 | -1.69 | -1.47 | -1.23 | -1.03 | -1.41 | -1.19 | -1.24 | -1.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.90 | -0.55 | -0.91 | 1.27 | -0.62 | -0.55 | -0.91 |
| 2013 | -1.56 | -1.58 | -2.82 | -0.76 | -3.68 | -1.58 | -2.82 |
| 2014 | -2.12 | 1.72 | 0.85 | 1.83 | -0.77 | 1.72 | 0.85 |
| 2015 | -2.02 | 1.41 | 0.78 | 0.99 | -1.64 | 1.41 | 0.78 |
| 2016 | -3.30 | -1.37 | -1.80 | -0.54 | -1.69 | -1.37 | -1.80 |
| 2017 | -1.59 | 0.25 | -0.72 | -0.55 | -2.80 | 0.25 | -0.72 |
| 2018 | -1.10 | 0.90 | 0.40 | 0.82 | -1.20 | 0.90 | 0.40 |
| 2019 | 3.39 | 1.28 | 0.86 | -1.53 | -2.80 | 1.28 | 0.86 |
| 2020 | nan | -0.03 | -0.33 | n/a | n/a | -0.03 | -0.33 |
| 2021 | 17.86 | 1.35 | 1.13 | 1.00 | 0.06 | 1.35 | 1.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.40

- Top 1% of name-days: 313% of the gross P&L (33% of the absolute contributions); top 10 names: 88%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 0.37% against 0.37%).
- Against the market: long side 0.78% a year (Sharpe 0.64), short side -0.39% (Sharpe -0.47; positive = its names lagged the market); long share 201%. Raw: long 1.40%, short -1.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.04% | 0.09 | 0.08 |
| mid | -13% | -0.05% | -0.08 | 0.10 |
| high | 101% | 0.37% | 0.62 | 0.13 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HCC@2004-01-02 | HCC | 0.065% | 17.7% | 509 |
| SIG@2004-11-16 | SIG | 0.058% | 15.6% | 795 |
| CSGP@2004-01-02 | CSGP | 0.055% | 15.0% | 795 |
| BA@2004-01-02 | BA | 0.052% | 14.2% | 795 |
| DPS@2008-05-07 | KDP | 0.051% | 13.8% | 795 |
| MRTN@2004-01-02 | MRTN | 0.050% | 13.6% | 795 |
| WOR@2004-01-02 | WOR | -0.040% | -10.9% | 795 |
| ALGN@2004-01-02 | ALGN | 0.037% | 10.1% | 795 |
| UFPI@2004-01-02 | UFPI | -0.036% | -9.7% | 795 |
| CMN@2004-01-02 | CMD | 0.033% | 8.9% | 795 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-06-10 | HCC@2004-01-02 | HCC | 0.01965 | 36.4% | 0.7162% | 19.4% |  |
| 2018-01-29 | DPS@2008-05-07 | DPS | 0.02043 | 22.4% | 0.4575% | 12.4% |  |
| 2014-02-19 | SIG@2004-11-16 | SIG | 0.02154 | 18.1% | 0.3907% | 10.6% |  |
| 2015-07-24 | MMSI@2004-01-02 | MMSI | 0.02342 | 13.8% | 0.3229% | 8.8% |  |
| 2014-01-08 | FRX@2004-01-02 | FRX | 0.01542 | 17.9% | 0.2766% | 7.5% |  |
| 2021-03-23 | BRKS@2004-01-02 | BRKS | 0.01872 | -11.3% | -0.2112% | -5.7% |  |
| 2012-09-28 | AZZ@2004-01-02 | AZZ | 0.02261 | 9.3% | 0.2094% | 5.7% |  |
| 2015-07-23 | VAC@2011-11-22 | VAC | 0.02188 | -8.9% | -0.1958% | -5.3% |  |
| 2018-01-30 | SNHY@2004-01-02 | SNHY | 0.01984 | -9.4% | -0.1861% | -5.1% |  |
| 2014-02-21 | CSGP@2004-01-02 | CSGP | 0.02214 | 8.2% | 0.1811% | 4.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.25

- Top 1% of name-days: 311% of the gross P&L (37% of the absolute contributions); top 10 names: 153%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.18% against 0.17%).
- Against the market: long side 0.51% a year (Sharpe 0.56), short side -0.34% (Sharpe -0.61; positive = its names lagged the market); long share 301%. Raw: long 0.51%, short -0.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -23% | -0.04% | -0.10 | 0.04 |
| mid | 42% | 0.07% | 0.17 | 0.06 |
| high | 81% | 0.14% | 0.31 | 0.07 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRX@2004-01-02 |  | 0.061% | 35.2% | 202 |
| CSGP@2004-01-02 | CSGP | 0.049% | 28.1% | 434 |
| SIG@2004-11-16 | SIG | 0.047% | 27.1% | 434 |
| CMN@2004-01-02 | CMD | 0.046% | 26.6% | 434 |
| SNHY@2004-01-02 | HLIO | 0.036% | 20.8% | 434 |
| KMX@2004-01-02 | KMX | -0.036% | -20.6% | 434 |
| CXO@2007-08-03 | CXO | 0.034% | 19.7% | 433 |
| BA@2004-01-02 | BA | 0.029% | 17.0% | 434 |
| FRED@2004-01-02 | FRED | -0.029% | -16.9% | 388 |
| WDR@2004-01-02 | WDR | 0.028% | 16.3% | 434 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-19 | SIG@2004-11-16 | SIG | 0.02154 | 18.1% | 0.3907% | 22.6% |  |
| 2014-01-08 | FRX@2004-01-02 | FRX | 0.02149 | 17.9% | 0.3856% | 22.3% |  |
| 2014-02-21 | CSGP@2004-01-02 | CSGP | 0.02347 | 8.2% | 0.1920% | 11.1% |  |
| 2014-02-24 | HUM@2004-01-02 | HUM | 0.01795 | 10.6% | 0.1897% | 11.0% |  |
| 2016-08-25 | SXI@2004-01-02 | SXI | 0.02043 | -8.8% | -0.1794% | -10.4% |  |
| 2014-02-28 | TESOF@2004-01-02 | TESO | 0.01726 | -10.0% | -0.1728% | -10.0% |  |
| 2015-04-01 | SSP@2004-01-02 | SSP | 0.01471 | -11.5% | -0.1686% | -9.8% |  |
| 2019-11-27 | TTGT@2007-05-17 | TTGT | 0.02143 | -7.8% | -0.1682% | -9.7% |  |
| 2017-03-21 | FFBC@2004-01-02 | FFBC | 0.02043 | -8.1% | -0.1649% | -9.6% |  |
| 2014-01-06 | VRNT@2004-01-02 | VRNT | 0.01765 | 9.2% | 0.1627% | 9.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -1.16 | -1.78 | -2.20 |

## Trials

Trials in this window, every evaluation counted: **73,481**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
