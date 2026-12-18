# r2_fl28_rare_item_reaction_drift__level_h5

FL28 rarity level: u - 0.5 summed over non-earnings 8-Ks (no reaction), u the rank of the filing's item surprisal for the firm among the prior 231 sessions' filings; held sessions t0+1 .. t0+5.

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.79 / 0.78 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.87 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 21% / 24% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.11 |
| IC t-stat (Newey-West, 10 lags) | 0.34 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | 0.0047 / 3.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.71 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.01 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | 0.07% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.37% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.17% / 0.75% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.88 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.85 | 0.87 |
| residual Sharpe after momentum and reversal | 0.79 | 0.88 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.88 |
| rank IC x 100 | 0.04 | 0.07 |
| IC t-stat | 0.34 | 0.58 |
| P&L t-stat, gross, unsmoothed | 2.71 | 2.80 |
| Sharpe, gross, best-net half-life | 0.69 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.85 | **0.79** | 0.02 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.85 | 0.78 | 0.01 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.12 | -0.08 | 0.09 | 0.01 | -0.18 | 0.15 | 0.09 | 0.19 | 0.07 | -0.12 | -0.14 | 0.01 | -0.17 | 0.04 | 0.12 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.84 | 0.85 | -4.56% | 5.67% | 45.0% |
| 2 | -2.01 | 0.85 | -2.87% | 3.84% | 30.4% |
| 5 | -1.44 | 0.67 | -1.87% | 2.49% | 19.8% |
| 10 | -0.97 | 0.54 | -1.20% | 1.62% | 12.9% |
| 20 | -0.52 | 0.52 | -0.65% | 1.04% | 8.2% |
| 40 | -0.15 | 0.59 | -0.19% | 0.68% | 5.4% |
| 60 | 0.06 | 0.69 | 0.07% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.01 | -0.09 | -0.10 | -0.16 | -0.06 | -0.05 | -0.05 | -0.00 | 0.02 | -0.04 | -0.04 | -0.00 | -0.09 | -0.11 | -0.05 | -0.02 | 0.04 | 0.03 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.41 | 0.24 | -2.97 | 1.14 | -2.81 | -0.20 | -0.97 |
| 2013 | -0.16 | 1.00 | -2.57 | 0.66 | -3.71 | 0.11 | -0.70 |
| 2014 | 0.28 | 1.24 | -2.31 | 0.99 | -3.62 | 0.49 | -0.25 |
| 2015 | 0.03 | 0.54 | -2.61 | -0.13 | -4.14 | 2.36 | 1.79 |
| 2016 | 0.09 | 0.92 | -2.00 | 1.27 | -2.82 | 0.50 | -0.13 |
| 2017 | -0.27 | 0.47 | -2.83 | 0.82 | -3.14 | -0.59 | -1.36 |
| 2018 | 0.14 | 0.38 | -2.54 | 0.17 | -3.42 | 1.90 | 1.24 |
| 2019 | 0.52 | 1.68 | -1.17 | 1.66 | -1.72 | -0.27 | -0.89 |
| 2020 | -0.08 | 0.41 | -1.56 | 0.65 | -2.04 | 1.09 | 0.56 |
| 2021 | 0.24 | 1.79 | -0.70 | 1.34 | -2.10 | 0.77 | 0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.85

- Top 1% of name-days: 51% of the gross P&L (21% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 1.18% against 1.22%).
- Against the market: long side 0.36% a year (Sharpe 0.30), short side 0.93% (Sharpe 0.78; positive = its names lagged the market); long share 28%. Raw: long 8.17%, short -6.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.42% | 0.46 | 0.30 |
| mid | 22% | 0.27% | 0.28 | 0.32 |
| high | 43% | 0.53% | 0.60 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| X@2004-01-02 | X | -0.069% | -5.6% | 2517 |
| ZGNX@2010-11-23 | ZGNX | 0.057% | 4.6% | 1574 |
| PENN@2004-01-02 | PENN | 0.054% | 4.4% | 2517 |
| GME@2004-01-02 | GME | 0.052% | 4.3% | 2285 |
| WFR@2004-01-02 | SUNE | 0.052% | 4.3% | 671 |
| PBYI@2012-10-19 | PBYI | 0.050% | 4.1% | 1951 |
| SM@2004-01-02 | SM | -0.049% | -4.1% | 2307 |
| BLUE@2013-06-19 | BLUE | 0.047% | 3.9% | 1868 |
| PCG@2004-01-02 | PCG | 0.047% | 3.8% | 2517 |
| VVUS@2004-01-02 | VVUS | 0.047% | 3.8% | 628 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00208 | 230.9% | -0.4793% | -3.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00255 | 172.2% | 0.4385% | 3.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00240 | 130.4% | 0.3133% | 2.6% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00363 | -81.2% | 0.2950% | 2.4% | yes |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00325 | -85.4% | 0.2775% | 2.3% | yes |
| 2014-11-07 | ZONA@2004-01-02 | RPRX | -0.00452 | 56.9% | -0.2571% | -2.1% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00314 | 64.9% | -0.2037% | -1.7% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00273 | -72.0% | -0.1962% | -1.6% |  |
| 2019-08-02 | ACOR@2006-02-10 | ACOR | -0.00386 | -48.9% | 0.1888% | 1.5% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00205 | 87.0% | -0.1780% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.85

- Top 1% of name-days: 27% of the gross P&L (24% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 1.32% against 1.36%).
- Against the market: long side 0.41% a year (Sharpe 0.29), short side 1.03% (Sharpe 0.73; positive = its names lagged the market); long share 28%. Raw: long 8.21%, short -6.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.59% | 0.54 | 0.30 |
| mid | 48% | 0.65% | 0.59 | 0.32 |
| high | 9% | 0.13% | 0.13 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | 0.080% | 5.9% | 1574 |
| VVUS@2004-01-02 | VVUS | 0.078% | 5.7% | 628 |
| X@2004-01-02 | X | -0.074% | -5.4% | 2517 |
| RF@2004-01-02 | RF | -0.065% | -4.7% | 2496 |
| WDC@2004-01-02 | WDC | 0.062% | 4.6% | 2517 |
| LCC@2005-09-27 | AAL | -0.059% | -4.3% | 2516 |
| TEX@2004-01-02 | TEX | -0.057% | -4.1% | 2517 |
| FLR@2004-01-02 | FLR | 0.056% | 4.1% | 2517 |
| CADE@2017-04-13 | CADE | 0.051% | 3.8% | 775 |
| ACTG@2004-01-02 | ACTG | 0.049% | 3.6% | 1007 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00342 | 172.2% | 0.5887% | 4.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00221 | 230.9% | -0.5102% | -3.7% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00365 | -81.2% | 0.2963% | 2.2% | yes |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00405 | 66.3% | 0.2689% | 2.0% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.00452 | 57.0% | 0.2574% | 1.9% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00283 | -85.4% | 0.2415% | 1.8% | yes |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00368 | 64.9% | -0.2390% | -1.8% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00313 | 74.6% | -0.2332% | -1.7% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | 0.00419 | -55.0% | -0.2306% | -1.7% |  |
| 2021-01-13 | GME@2004-01-02 | GME | 0.00395 | 57.4% | 0.2266% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | -0.02 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **23,312**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
