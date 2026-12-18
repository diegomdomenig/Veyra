# r2_ea4_rev_surp_z__own42_vs

EA4 on releases with their own scale, held 42 sessions, inverse-volatility sizing (plateau of the hold).

Family EA, catalogue idea EA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.56 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.72 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -57% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0049 |
| IC information ratio, annualised | 2.08 |
| IC t-stat (Newey-West, 10 lags) | 5.58 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0061 / 5.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.81 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | 0.14 |
| annual return, net of 5 bps | 0.66% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.24% / -0.04% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.56 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.58 | 0.50 |
| residual Sharpe after momentum and reversal | 0.56 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.61 |
| rank IC x 100 | 0.49 | 0.52 |
| IC t-stat | 5.58 | 5.55 |
| P&L t-stat, gross, unsmoothed | 1.81 | 1.60 |
| Sharpe, gross, best-net half-life | 0.67 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.61 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.67 | **0.56** | 0.30 | 0.01 | 0.57 |
| unsmoothed (h0) | 0.58 | 0.48 | 0.22 | -0.01 | 0.39 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.12 | 0.18 | 0.06 | -0.06 | 0.07 | 0.69 | -0.03 | 0.41 | 0.12 | -0.39 | -0.34 | -0.28 | -0.26 | 0.42 | 0.61 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.59 | 0.58 | -0.95% | 1.67% | 13.2% |
| 2 | -0.26 | 0.59 | -0.39% | 1.06% | 8.4% |
| 5 | 0.01 | 0.66 | 0.01% | 0.73% | 5.8% |
| 10 | 0.16 | 0.65 | 0.24% | 0.53% | 4.2% |
| 20 | 0.23 | 0.62 | 0.37% | 0.42% | 3.4% |
| 40 | 0.31 | 0.64 | 0.55% | 0.37% | 2.9% |
| 60 | 0.36 | 0.67 | 0.66% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.49 | 0.47 | 0.47 | 0.45 | 0.47 | 0.50 | 0.51 | 0.52 | 0.48 | 0.48 | 0.48 | 0.47 | 0.45 | 0.44 | 0.43 | 0.43 | 0.43 | 0.42 | 0.42 | 0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.41 | 0.19 | -0.22 | 1.69 | 0.78 | 0.19 | -0.22 |
| 2014 | 0.32 | 1.97 | 1.35 | 1.70 | -0.60 | 1.97 | 1.35 |
| 2015 | 0.64 | 1.60 | 1.25 | 0.80 | -0.51 | 1.60 | 1.25 |
| 2016 | 0.16 | -2.02 | -2.37 | -1.79 | -3.47 | -2.02 | -2.37 |
| 2017 | 0.61 | 2.19 | 1.78 | 1.08 | -0.60 | 2.19 | 1.78 |
| 2018 | 0.42 | 1.59 | 1.19 | 0.15 | -1.29 | 1.59 | 1.19 |
| 2019 | 0.43 | -0.65 | -0.99 | 0.28 | -1.08 | -0.65 | -0.99 |
| 2020 | 0.66 | 0.78 | 0.57 | 1.23 | 0.42 | 0.78 | 0.57 |
| 2021 | 0.71 | 1.77 | 1.46 | 0.40 | -0.64 | 1.77 | 1.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.67

- Top 1% of name-days: -57% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.30% against 1.22%).
- Against the market: long side 1.24% a year (Sharpe 0.76), short side -0.04% (Sharpe -0.02; positive = its names lagged the market); long share 103%. Raw: long 7.47%, short -6.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.15% | 0.22 | 0.25 |
| mid | 44% | 0.53% | 0.67 | 0.27 |
| high | 44% | 0.54% | 0.58 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IHS@2005-11-11 | INFO | -0.052% | -4.3% | 2149 |
| ESL@2004-01-02 |  | -0.051% | -4.2% | 1459 |
| SNX@2004-01-02 | SNX | 0.046% | 3.8% | 2144 |
| SONC@2004-01-02 |  | -0.041% | -3.3% | 1390 |
| WAG@2004-01-02 | WBA | -0.040% | -3.3% | 2146 |
| ADSK@2004-01-02 | ADSK | 0.039% | 3.2% | 2154 |
| BOBE@2004-01-02 |  | 0.038% | 3.1% | 1160 |
| FIVN@2014-04-04 | FIVN | 0.035% | 2.8% | 1299 |
| HUBS@2014-10-09 | HUBS | 0.034% | 2.8% | 1483 |
| WCN@2004-01-02 | WCN | 0.034% | 2.8% | 2126 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-25 | MW@2004-01-02 | MW | 0.09546 | 5.7% | 0.5435% | 4.5% |  |
| 2013-06-14 | ADSK@2004-01-02 | ADSK | -0.15806 | -2.2% | 0.3480% | 2.9% |  |
| 2013-07-11 | CIEN@2004-01-02 | CIEN | 0.03288 | 10.2% | 0.3350% | 2.8% |  |
| 2013-06-24 | VRNT@2004-01-02 | VRNT | 0.10251 | -3.2% | -0.3235% | -2.7% |  |
| 2013-06-20 | FO@2004-01-02 | BEAM | 0.09534 | -3.3% | -0.3150% | -2.6% |  |
| 2013-06-20 | ADSK@2004-01-02 | ADSK | -0.11090 | -2.7% | 0.2952% | 2.4% |  |
| 2013-06-21 | VRNT@2004-01-02 | VRNT | 0.10650 | 2.7% | 0.2888% | 2.4% |  |
| 2013-06-27 | VRNT@2004-01-02 | VRNT | 0.08151 | 3.1% | 0.2487% | 2.0% |  |
| 2013-06-14 | VRNT@2004-01-02 | VRNT | 0.15806 | -1.5% | -0.2427% | -2.0% |  |
| 2013-06-20 | SJM@2004-01-02 | SJM | -0.09534 | -2.3% | 0.2235% | 1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.58

- Top 1% of name-days: -49% of the gross P&L (14% of the absolute contributions); top 10 names: -40%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.08% against 0.94%).
- Against the market: long side 1.19% a year (Sharpe 0.69), short side -0.27% (Sharpe -0.15; positive = its names lagged the market); long share 129%. Raw: long 7.43%, short -6.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.22% | 0.32 | 0.24 |
| mid | 36% | 0.33% | 0.40 | 0.27 |
| high | 41% | 0.38% | 0.40 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.121% | -12.9% | 1255 |
| BBBY@2004-01-02 | BBBY | -0.070% | -7.4% | 1313 |
| IHS@2005-11-11 | INFO | -0.068% | -7.2% | 1386 |
| BOBE@2004-01-02 |  | 0.061% | 6.5% | 773 |
| OXM@2004-01-02 | OXM | -0.054% | -5.8% | 1401 |
| SONC@2004-01-02 |  | -0.044% | -4.7% | 882 |
| PKE@2004-01-02 | PKE | -0.044% | -4.7% | 43 |
| WAG@2004-01-02 | WBA | -0.037% | -3.9% | 1428 |
| AVAV@2007-01-23 | AVAV | 0.036% | 3.8% | 1442 |
| FO@2004-01-02 | BEAM | -0.034% | -3.7% | 139 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-25 | MW@2004-01-02 | MW | 0.08592 | 5.7% | 0.4891% | 5.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00298 | 134.8% | -0.4013% | -4.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00344 | 92.7% | -0.3191% | -3.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00303 | 96.0% | -0.2905% | -3.1% |  |
| 2013-06-14 | ADSK@2004-01-02 | ADSK | -0.12807 | -2.2% | 0.2820% | 3.0% |  |
| 2013-06-21 | IHS@2005-11-11 | IHS | -0.08619 | -3.2% | 0.2743% | 2.9% |  |
| 2021-01-14 | AVAV@2007-01-23 | AVAV | 0.00897 | 30.3% | 0.2715% | 2.9% |  |
| 2013-06-20 | MW@2004-01-02 | MW | 0.11688 | -2.2% | -0.2587% | -2.8% |  |
| 2013-06-25 | IHS@2005-11-11 | IHS | -0.09023 | 2.9% | -0.2584% | -2.8% |  |
| 2013-07-11 | CIEN@2004-01-02 | CIEN | 0.02534 | 10.2% | 0.2581% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.48 | 0.70 |

## Trials

Trials in this window, every evaluation counted: **30,998**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
