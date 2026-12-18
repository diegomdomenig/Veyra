# r2_ea4_rev_surp_z__own_vs

EA4 on releases with their own scale, linear decay over 42 sessions, inverse-volatility sizing: lever by lever.

Family EA, catalogue idea EA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.51 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.69 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -58% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 1.70 |
| IC t-stat (Newey-West, 10 lags) | 4.54 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0051 / 4.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.74 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.33 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 0.62% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.23% / -0.06% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.55 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.57 | 0.51 |
| residual Sharpe after momentum and reversal | 0.51 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.59 |
| rank IC x 100 | 0.40 | 0.44 |
| IC t-stat | 4.54 | 4.70 |
| P&L t-stat, gross, unsmoothed | 1.74 | 1.60 |
| Sharpe, gross, best-net half-life | 0.64 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.63 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.64 | **0.51** | 0.31 | 0.01 | 0.58 |
| unsmoothed (h0) | 0.57 | 0.48 | 0.22 | -0.02 | 0.40 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.11 | 0.20 | 0.06 | -0.06 | 0.08 | 0.69 | -0.03 | 0.42 | 0.11 | -0.39 | -0.35 | -0.29 | -0.27 | 0.42 | 0.63 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.65 | 0.57 | -1.02% | 1.70% | 13.5% |
| 2 | -0.34 | 0.55 | -0.50% | 1.09% | 8.7% |
| 5 | -0.09 | 0.58 | -0.13% | 0.76% | 6.1% |
| 10 | 0.09 | 0.59 | 0.13% | 0.55% | 4.4% |
| 20 | 0.19 | 0.58 | 0.31% | 0.44% | 3.5% |
| 40 | 0.28 | 0.61 | 0.50% | 0.37% | 3.0% |
| 60 | 0.33 | 0.64 | 0.62% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.43 | 0.40 | 0.39 | 0.41 | 0.43 | 0.43 | 0.44 | 0.42 | 0.42 | 0.42 | 0.41 | 0.40 | 0.40 | 0.35 | 0.35 | 0.35 | 0.34 | 0.36 | 0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.39 | 0.24 | -0.18 | 1.75 | 0.82 | 0.24 | -0.18 |
| 2014 | 0.18 | 1.80 | 1.19 | 2.01 | -0.37 | 1.80 | 1.19 |
| 2015 | 0.56 | 1.60 | 1.25 | 0.80 | -0.49 | 1.60 | 1.25 |
| 2016 | 0.10 | -2.02 | -2.37 | -2.07 | -3.75 | -2.02 | -2.37 |
| 2017 | 0.43 | 2.14 | 1.73 | 0.83 | -0.89 | 2.14 | 1.73 |
| 2018 | 0.46 | 1.68 | 1.29 | 0.24 | -1.32 | 1.68 | 1.29 |
| 2019 | 0.44 | -0.64 | -0.98 | 0.24 | -1.08 | -0.64 | -0.98 |
| 2020 | 0.53 | 0.80 | 0.60 | 1.17 | 0.34 | 0.80 | 0.60 |
| 2021 | 0.51 | 1.40 | 1.10 | 0.52 | -0.83 | 1.40 | 1.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.64

- Top 1% of name-days: -58% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 1.27% against 1.18%).
- Against the market: long side 1.23% a year (Sharpe 0.76), short side -0.06% (Sharpe -0.04; positive = its names lagged the market); long share 105%. Raw: long 7.46%, short -6.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.11% | 0.16 | 0.25 |
| mid | 48% | 0.56% | 0.69 | 0.28 |
| high | 43% | 0.51% | 0.55 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ADSK@2004-01-02 | ADSK | 0.055% | 4.7% | 2154 |
| IHS@2005-11-11 | INFO | -0.054% | -4.6% | 2149 |
| ESL@2004-01-02 |  | -0.048% | -4.0% | 1459 |
| SNX@2004-01-02 | SNX | 0.044% | 3.7% | 2144 |
| WAG@2004-01-02 | WBA | -0.043% | -3.6% | 2146 |
| SONC@2004-01-02 |  | -0.042% | -3.5% | 1390 |
| BOBE@2004-01-02 |  | 0.042% | 3.5% | 1160 |
| RHAT@2004-01-02 |  | 0.034% | 2.8% | 1539 |
| GME@2004-01-02 | GME | -0.033% | -2.8% | 1873 |
| FIVN@2014-04-04 | FIVN | 0.033% | 2.8% | 1299 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-25 | MW@2004-01-02 | MW | 0.11094 | 5.7% | 0.6316% | 5.3% |  |
| 2013-06-14 | ADSK@2004-01-02 | ADSK | -0.17240 | -2.2% | 0.3796% | 3.2% |  |
| 2013-06-24 | VRNT@2004-01-02 | VRNT | 0.10540 | -3.2% | -0.3327% | -2.8% |  |
| 2013-07-11 | CIEN@2004-01-02 | CIEN | 0.03164 | 10.2% | 0.3223% | 2.7% |  |
| 2013-06-21 | VRNT@2004-01-02 | VRNT | 0.10912 | 2.7% | 0.2959% | 2.5% |  |
| 2013-06-20 | ADSK@2004-01-02 | ADSK | -0.10303 | -2.7% | 0.2742% | 2.3% |  |
| 2013-06-20 | MW@2004-01-02 | MW | 0.12341 | -2.2% | -0.2732% | -2.3% |  |
| 2013-06-14 | VRNT@2004-01-02 | VRNT | 0.17240 | -1.5% | -0.2647% | -2.2% |  |
| 2013-06-27 | VRNT@2004-01-02 | VRNT | 0.08287 | 3.1% | 0.2529% | 2.1% |  |
| 2013-06-24 | DBRN@2004-01-02 | ASNA | -0.11323 | -2.1% | 0.2337% | 2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.57

- Top 1% of name-days: -34% of the gross P&L (14% of the absolute contributions); top 10 names: -26%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 1.01% against 0.90%).
- Against the market: long side 1.21% a year (Sharpe 0.69), short side -0.32% (Sharpe -0.19; positive = its names lagged the market); long share 136%. Raw: long 7.45%, short -6.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.22% | 0.30 | 0.25 |
| mid | 24% | 0.22% | 0.26 | 0.27 |
| high | 52% | 0.47% | 0.52 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.094% | -10.5% | 1255 |
| IHS@2005-11-11 | INFO | -0.068% | -7.5% | 1386 |
| BOBE@2004-01-02 |  | 0.065% | 7.3% | 773 |
| OXM@2004-01-02 | OXM | -0.055% | -6.1% | 1401 |
| BBBY@2004-01-02 | BBBY | -0.051% | -5.6% | 1313 |
| KMX@2004-01-02 | KMX | 0.050% | 5.5% | 1416 |
| AVAV@2007-01-23 | AVAV | 0.048% | 5.4% | 1442 |
| PKE@2004-01-02 | PKE | -0.046% | -5.2% | 43 |
| SONC@2004-01-02 |  | -0.042% | -4.7% | 882 |
| WAG@2004-01-02 | WBA | -0.041% | -4.5% | 1428 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-25 | MW@2004-01-02 | MW | 0.09170 | 5.7% | 0.5221% | 5.8% |  |
| 2013-06-21 | IHS@2005-11-11 | IHS | -0.09585 | -3.2% | 0.3051% | 3.4% |  |
| 2021-01-14 | AVAV@2007-01-23 | AVAV | 0.01000 | 30.3% | 0.3029% | 3.4% |  |
| 2013-06-20 | MW@2004-01-02 | MW | 0.13280 | -2.2% | -0.2940% | -3.3% |  |
| 2013-06-25 | IHS@2005-11-11 | IHS | -0.10216 | 2.9% | -0.2926% | -3.3% |  |
| 2013-06-18 | MW@2004-01-02 | MW | 0.15872 | 1.8% | 0.2890% | 3.2% |  |
| 2013-06-14 | ADSK@2004-01-02 | ADSK | -0.13000 | -2.2% | 0.2862% | 3.2% |  |
| 2013-06-24 | VRNT@2004-01-02 | VRNT | 0.08080 | -3.2% | -0.2550% | -2.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00188 | 134.8% | -0.2530% | -2.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00260 | 92.7% | -0.2414% | -2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.43 | 0.60 |

## Trials

Trials in this window, every evaluation counted: **30,970**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
