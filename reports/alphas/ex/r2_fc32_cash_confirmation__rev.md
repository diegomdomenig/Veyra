# r2_fc32_cash_confirmation__rev

The main with revenue_sue in place of eps_sue; other names neutral; no position on sessions with fewer than 50 live names (FC32 c).

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.35 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.65 / 0.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -69% / 13% / -2% |
| rank IC (1 session ahead), mean | 0.0073 |
| IC information ratio, annualised | 2.07 |
| IC t-stat (Newey-West, 10 lags) | 6.08 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0097 / 6.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.63 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | 0.24 |
| annual return, net of 5 bps | 1.09% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.31% / 0.31% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.41 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.53 | 0.35 |
| residual Sharpe after momentum and reversal | 0.35 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.46 |
| rank IC x 100 | 0.73 | 0.78 |
| IC t-stat | 6.08 | 5.73 |
| P&L t-stat, gross, unsmoothed | 1.63 | 1.08 |
| Sharpe, gross, best-net half-life | 0.58 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.26 |
| best-net half-life | 40 | 40 |
| style R² | 0.76 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.58 | **0.35** | 0.47 | 0.06 | 0.57 |
| unsmoothed (h0) | 0.53 | 0.28 | 0.49 | 0.06 | 0.61 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.15 | 0.18 | 0.03 | -0.03 | 0.06 | 0.67 | -0.10 | 0.51 | 0.09 | -0.42 | -0.41 | -0.26 | -0.31 | 0.58 | 0.76 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.09 | 0.53 | 0.25% | 1.00% | 7.9% |
| 2 | 0.21 | 0.53 | 0.58% | 0.66% | 5.2% |
| 5 | 0.27 | 0.53 | 0.77% | 0.49% | 3.9% |
| 10 | 0.32 | 0.55 | 0.89% | 0.39% | 3.1% |
| 20 | 0.36 | 0.57 | 1.02% | 0.33% | 2.6% |
| 40 | 0.38 | 0.58 | 1.09% | 0.30% | 2.4% |
| 60 | 0.38 | 0.57 | 1.08% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.73 | 0.72 | 0.71 | 0.71 | 0.70 | 0.68 | 0.67 | 0.67 | 0.68 | 0.65 | 0.66 | 0.65 | 0.64 | 0.64 | 0.64 | 0.64 | 0.65 | 0.65 | 0.64 | 0.66 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 2.02 | 1.74 | 1.54 | 0.91 | 2.02 | 1.74 |
| 2013 | 0.06 | -1.31 | -1.68 | -2.02 | -2.91 | -1.31 | -1.68 |
| 2014 | 0.64 | 1.87 | 1.47 | 1.56 | 0.63 | 1.87 | 1.47 |
| 2015 | 1.50 | 2.09 | 1.88 | 2.12 | 1.65 | 2.09 | 1.88 |
| 2016 | -0.14 | -1.56 | -1.75 | -1.72 | -2.15 | -1.56 | -1.75 |
| 2017 | 1.47 | 2.27 | 2.05 | 2.54 | 1.98 | 2.27 | 2.05 |
| 2018 | 1.09 | 1.43 | 1.18 | 1.82 | 1.17 | 1.43 | 1.18 |
| 2019 | 0.50 | -0.72 | -0.95 | -0.69 | -1.21 | -0.72 | -0.95 |
| 2020 | 0.80 | 0.52 | 0.39 | 0.17 | -0.07 | 0.52 | 0.39 |
| 2021 | 1.11 | 0.46 | 0.30 | 1.09 | 0.68 | 0.46 | 0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.58

- Top 1% of name-days: -69% of the gross P&L (13% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 1.82% against 1.64%).
- Against the market: long side 1.31% a year (Sharpe 0.73), short side 0.31% (Sharpe 0.21; positive = its names lagged the market); long share 81%. Raw: long 9.18%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.17% | 0.17 | 0.28 |
| mid | 66% | 1.08% | 0.85 | 0.32 |
| high | 24% | 0.39% | 0.27 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.157% | -9.6% | 2285 |
| NFLX@2004-01-02 | NFLX | 0.061% | 3.7% | 2517 |
| STRP@2013-08-01 |  | -0.055% | -3.4% | 565 |
| CSC@2004-01-02 |  | -0.046% | -2.8% | 1340 |
| FTNT@2009-11-18 | FTNT | 0.045% | 2.7% | 2116 |
| JCP@2004-01-02 | JCP | 0.043% | 2.6% | 1385 |
| GPS@2004-01-02 | GPS | -0.043% | -2.6% | 2517 |
| POOL@2004-01-02 | POOL | 0.041% | 2.5% | 2517 |
| MPWR@2004-11-19 | MPWR | 0.038% | 2.4% | 2116 |
| IDXX@2004-01-02 | IDXX | 0.037% | 2.3% | 2377 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.00328 | 103.9% | -0.3408% | -2.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00229 | 134.8% | -0.3084% | -1.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00228 | 92.7% | -0.2111% | -1.3% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00288 | 68.6% | -0.1974% | -1.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00119 | 151.2% | -0.1793% | -1.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00170 | 95.2% | -0.1619% | -1.0% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00234 | 67.9% | -0.1585% | -1.0% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00170 | 92.5% | 0.1569% | 1.0% |  |
| 2012-01-26 | JCP@2004-01-02 | JCP | -0.00794 | 18.8% | -0.1491% | -0.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00160 | -92.8% | 0.1483% | 0.9% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.53

- Top 1% of name-days: -93% of the gross P&L (13% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.64% against 1.50%).
- Against the market: long side 1.41% a year (Sharpe 0.80), short side 0.08% (Sharpe 0.05; positive = its names lagged the market); long share 95%. Raw: long 9.28%, short -7.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.24% | 0.24 | 0.28 |
| mid | 71% | 1.06% | 0.87 | 0.32 |
| high | 13% | 0.20% | 0.14 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.130% | -8.7% | 1858 |
| NFLX@2004-01-02 | NFLX | 0.067% | 4.5% | 2322 |
| CRM@2004-06-23 | CRM | 0.053% | 3.6% | 2348 |
| BID@2004-01-02 |  | -0.047% | -3.1% | 1790 |
| NVCR@2015-10-02 | NVCR | 0.042% | 2.8% | 937 |
| STRP@2013-08-01 |  | -0.041% | -2.8% | 505 |
| ABMD@2004-01-02 | ABMD | 0.041% | 2.7% | 1929 |
| VPRT@2005-09-30 | CMPR | 0.040% | 2.7% | 2164 |
| MARA@2014-07-28 | MARA | 0.039% | 2.6% | 218 |
| FSLR@2006-11-17 | FSLR | 0.038% | 2.6% | 2270 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.00558 | 103.9% | -0.5798% | -3.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00240 | 134.8% | -0.3231% | -2.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00233 | 92.7% | -0.2162% | -1.4% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00353 | -60.0% | 0.2117% | 1.4% |  |
| 2012-02-22 | CHS@2004-01-02 | CHS | 0.01241 | 16.6% | 0.2064% | 1.4% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00300 | 67.9% | -0.2037% | -1.4% |  |
| 2021-02-04 | GME@2004-01-02 | GME | -0.00402 | -42.1% | 0.1694% | 1.1% |  |
| 2021-02-09 | GME@2004-01-02 | GME | -0.01029 | -16.2% | 0.1662% | 1.1% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00236 | 68.6% | -0.1621% | -1.1% |  |
| 2012-01-26 | JCP@2004-01-02 | JCP | -0.00855 | 18.8% | -0.1606% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.65 | 0.85 | 0.76 |

## Trials

Trials in this window, every evaluation counted: **77,352**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
