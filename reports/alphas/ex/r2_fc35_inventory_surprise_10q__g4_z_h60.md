# r2_fc35_inventory_surprise_10q__g4_z_h60

__g4_h60 with a winsorised z-score instead of rank.

Family FU-C, catalogue idea FC35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.69 / 0.69 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.82 / 0.82 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -38% / 16% / 32% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 1.70 |
| IC t-stat (Newey-West, 10 lags) | 5.05 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0064 / 5.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.32 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -1.23 |
| annual return, net of 5 bps | 0.72% |
| daily turnover | 10.1% |
| cost-model cost a year | 5.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.78% / 0.45% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.77 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.77 | 0.77 |
| residual Sharpe after momentum and reversal | 0.69 | 0.85 |
| Sharpe, gross, returns clipped at ±30% | 0.82 | 0.81 |
| rank IC x 100 | 0.30 | 0.37 |
| IC t-stat | 5.05 | 5.84 |
| P&L t-stat, gross, unsmoothed | 2.32 | 2.31 |
| Sharpe, gross, best-net half-life | 0.77 | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.32 |
| best-net half-life | 0 | 0 |
| style R² | 0.30 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.77 | **0.69** | 0.33 | -0.01 | 0.26 |
| unsmoothed (h0) | 0.77 | 0.69 | 0.33 | -0.01 | 0.26 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.09 | -0.02 | 0.01 | -0.00 | -0.07 | 0.46 | 0.00 | 0.04 | 0.18 | -0.16 | -0.13 | -0.05 | -0.02 | 0.21 | 0.30 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.25 | 0.77 | 0.72% | 1.28% | 10.1% |
| 2 | 0.24 | 0.62 | 0.67% | 0.86% | 6.8% |
| 5 | 0.23 | 0.55 | 0.67% | 0.66% | 5.2% |
| 10 | 0.21 | 0.48 | 0.61% | 0.52% | 4.1% |
| 20 | 0.14 | 0.38 | 0.42% | 0.42% | 3.3% |
| 40 | 0.06 | 0.27 | 0.17% | 0.36% | 2.9% |
| 60 | 0.02 | 0.23 | 0.06% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.26 | 0.23 | 0.25 | 0.26 | 0.28 | 0.28 | 0.27 | 0.26 | 0.28 | 0.26 | 0.22 | 0.23 | 0.21 | 0.23 | 0.22 | 0.21 | 0.21 | 0.21 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.44 | 2.11 | 1.38 | 2.11 | 1.38 | 2.11 | 1.38 |
| 2013 | 0.22 | 0.44 | -0.31 | 0.44 | -0.31 | 0.44 | -0.31 |
| 2014 | 0.52 | 2.43 | 1.79 | 2.43 | 1.79 | 2.43 | 1.79 |
| 2015 | 0.34 | 1.26 | 0.62 | 1.26 | 0.62 | 1.26 | 0.62 |
| 2016 | 0.20 | -0.58 | -1.15 | -0.58 | -1.15 | -0.58 | -1.15 |
| 2017 | 0.43 | 1.86 | 1.16 | 1.86 | 1.16 | 1.86 | 1.16 |
| 2018 | 0.40 | 2.32 | 1.72 | 2.32 | 1.72 | 2.32 | 1.72 |
| 2019 | 0.01 | 0.05 | -0.54 | 0.05 | -0.54 | 0.05 | -0.54 |
| 2020 | 0.03 | -1.00 | -1.30 | -1.00 | -1.30 | -1.00 | -1.30 |
| 2021 | 0.43 | 1.72 | 1.23 | 1.72 | 1.23 | 1.72 | 1.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.77

- Top 1% of name-days: -38% of the gross P&L (16% of the absolute contributions); top 10 names: 32%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 2.34% against 2.24%).
- Against the market: long side 1.78% a year (Sharpe 0.72), short side 0.45% (Sharpe 0.18; positive = its names lagged the market); long share 80%. Raw: long 9.65%, short -7.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.67% | 0.38 | 0.39 |
| mid | 40% | 0.91% | 0.58 | 0.32 |
| high | 30% | 0.67% | 0.47 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.217% | 9.7% | 270 |
| GME@2004-01-02 | GME | -0.164% | -7.3% | 2087 |
| BLNK@2018-02-14 | BLNK | -0.154% | -6.9% | 138 |
| SPWRA@2008-09-30 | SPWR | 0.139% | 6.2% | 2049 |
| NVCR@2015-10-02 | NVCR | 0.133% | 6.0% | 624 |
| FSLR@2006-11-17 | FSLR | 0.125% | 5.6% | 1806 |
| FUV@2017-09-21 | FUV | 0.113% | 5.1% | 193 |
| UCTT@2004-03-25 | UCTT | 0.110% | 4.9% | 1066 |
| AAOI@2013-09-26 | AAOI | 0.100% | 4.5% | 1399 |
| TMSTw@2014-06-19 | TMST | 0.096% | 4.3% | 1035 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00930 | -92.8% | 0.8626% | 3.9% | yes |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00589 | 134.8% | -0.7940% | -3.5% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00972 | -55.0% | 0.5344% | 2.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00560 | 92.7% | -0.5195% | -2.3% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00934 | -51.9% | 0.4842% | 2.2% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00804 | -60.0% | 0.4826% | 2.2% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.00936 | 51.2% | -0.4797% | -2.1% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00698 | 67.9% | -0.4738% | -2.1% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | -0.00785 | 55.5% | -0.4352% | -1.9% |  |
| 2020-03-26 | TLRY@2018-07-19 | TLRY | -0.00702 | 56.7% | -0.3983% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.37 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **86,445**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
