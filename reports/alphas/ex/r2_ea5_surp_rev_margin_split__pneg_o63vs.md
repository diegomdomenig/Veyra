# r2_ea5_surp_rev_margin_split__pneg_o63vs

EA5 in percent, own-scaled: rz - 0.5 msz (weights 1, -0.5), held 63 sessions, inverse-volatility sizing.

Family EA, catalogue idea EA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.73 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.86 / 0.86 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -14% / 11% / 13% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 1.78 |
| IC t-stat (Newey-West, 10 lags) | 5.05 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0049 / 5.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.44 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.01 |
| annual return, net of 5 bps | 0.32% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.93% / -0.09% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.57 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.82 | 0.57 |
| residual Sharpe after momentum and reversal | 0.73 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 0.60 |
| rank IC x 100 | 0.33 | 0.34 |
| IC t-stat | 5.05 | 4.87 |
| P&L t-stat, gross, unsmoothed | 2.44 | 1.76 |
| Sharpe, gross, best-net half-life | 0.64 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.49 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.82 | **0.73** | 0.15 | 0.01 | 0.39 |
| unsmoothed (h0) | 0.82 | 0.73 | 0.15 | 0.01 | 0.39 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.08 | 0.22 | 0.05 | -0.07 | 0.09 | 0.60 | -0.06 | 0.39 | 0.05 | -0.34 | -0.30 | -0.28 | -0.26 | 0.40 | 0.49 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.02 | 0.82 | -0.02% | 0.71% | 5.6% |
| 2 | -0.01 | 0.65 | -0.01% | 0.51% | 4.0% |
| 5 | -0.01 | 0.57 | -0.01% | 0.45% | 3.5% |
| 10 | 0.02 | 0.54 | 0.02% | 0.41% | 3.2% |
| 20 | 0.08 | 0.55 | 0.10% | 0.37% | 2.9% |
| 40 | 0.19 | 0.61 | 0.24% | 0.33% | 2.6% |
| 60 | 0.24 | 0.64 | 0.32% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.32 | 0.30 | 0.30 | 0.30 | 0.29 | 0.27 | 0.29 | 0.29 | 0.30 | 0.29 | 0.29 | 0.29 | 0.29 | 0.28 | 0.28 | 0.28 | 0.28 | 0.29 | 0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.51 | 1.66 | 0.90 | 1.66 | 0.90 | 1.49 | 1.05 |
| 2014 | 0.25 | 1.66 | 0.20 | 1.66 | 0.20 | 2.02 | 1.30 |
| 2015 | 0.47 | 1.50 | 0.52 | 1.50 | 0.52 | 1.66 | 1.16 |
| 2016 | -0.09 | -1.82 | -2.87 | -1.82 | -2.87 | -1.76 | -2.21 |
| 2017 | 0.54 | 1.80 | 0.68 | 1.80 | 0.68 | 2.40 | 1.88 |
| 2018 | 0.34 | 1.30 | 0.19 | 1.30 | 0.19 | 0.59 | 0.06 |
| 2019 | 0.32 | -0.11 | -0.98 | -0.11 | -0.98 | -0.75 | -1.20 |
| 2020 | 0.29 | 0.70 | 0.11 | 0.70 | 0.11 | 0.41 | 0.12 |
| 2021 | 0.45 | 1.61 | 0.80 | 1.61 | 0.80 | 1.34 | 0.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.82

- Top 1% of name-days: -14% of the gross P&L (11% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 0.94% against 0.90%).
- Against the market: long side 1.07% a year (Sharpe 0.57), short side -0.18% (Sharpe -0.09; positive = its names lagged the market); long share 120%. Raw: long 7.45%, short -6.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.23% | 0.45 | 0.23 |
| mid | 36% | 0.33% | 0.54 | 0.27 |
| high | 38% | 0.34% | 0.54 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOBE@2004-01-02 |  | 0.103% | 11.5% | 1085 |
| SONC@2004-01-02 |  | -0.083% | -9.2% | 1215 |
| IHS@2005-11-11 | INFO | -0.057% | -6.4% | 1957 |
| VRNT@2004-01-02 | VRNT | 0.057% | 6.3% | 1859 |
| WOR@2004-01-02 | WOR | 0.053% | 5.9% | 1915 |
| GIS@2004-01-02 | GIS | 0.053% | 5.9% | 2085 |
| SJM@2004-01-02 | SJM | -0.050% | -5.6% | 2055 |
| AYI@2004-01-02 | AYI | 0.042% | 4.7% | 2086 |
| RHAT@2004-01-02 |  | 0.042% | 4.6% | 1389 |
| CMC@2004-01-02 | CMC | -0.039% | -4.4% | 1938 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-27 | VRNT@2004-01-02 | VRNT | 0.11018 | 3.1% | 0.3362% | 3.7% |  |
| 2013-06-26 | SONC@2004-01-02 | SONC | -0.13320 | 2.5% | -0.3351% | -3.7% |  |
| 2013-07-05 | SONC@2004-01-02 | SONC | -0.07019 | 4.0% | -0.2785% | -3.1% |  |
| 2013-06-26 | BOBE@2004-01-02 | BOBE | 0.13320 | 2.0% | 0.2599% | 2.9% |  |
| 2013-07-01 | WOR@2004-01-02 | WOR | 0.07274 | 3.5% | 0.2546% | 2.8% |  |
| 2013-06-26 | ALOG@2004-01-02 | ALOG | -0.11965 | -2.1% | 0.2496% | 2.8% |  |
| 2013-07-08 | ALOG@2004-01-02 | ALOG | -0.05286 | -4.7% | 0.2484% | 2.8% |  |
| 2013-07-09 | WOR@2004-01-02 | WOR | 0.06437 | 3.5% | 0.2232% | 2.5% |  |
| 2013-07-01 | ALOG@2004-01-02 | ALOG | -0.05810 | 3.8% | -0.2218% | -2.5% |  |
| 2013-06-27 | BOBE@2004-01-02 | BOBE | 0.11582 | 1.6% | 0.1868% | 2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.29 | 0.52 |

## Trials

Trials in this window, every evaluation counted: **40,000**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
