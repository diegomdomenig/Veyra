# r2_fc35_inventory_surprise_10q__builds_rneg_z

Doubt test: __builds_z where revenue_sue <= 0 (builds with weak revenue); other names neutral; no position on sessions with fewer than 30 live names.

Family FU-C, catalogue idea FC35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.16** |
| Sharpe, gross, unsmoothed | 0.00 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.12 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.07 / -0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -112% / 24% / -42% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.39 |
| IC t-stat (Newey-West, 10 lags) | -1.18 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 43% |
| event IC (scored names only), mean / t-stat | -0.0012 / -0.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.00 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.18 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | -0.50% |
| daily turnover | 5.7% |
| cost-model cost a year | 2.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.32% / 0.73% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.16 | 0.30 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.00 | 0.09 |
| residual Sharpe after momentum and reversal | 0.12 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.07 | 0.26 |
| rank IC x 100 | -0.06 | -0.07 |
| IC t-stat | -1.18 | -1.36 |
| P&L t-stat, gross, unsmoothed | 0.00 | 0.31 |
| Sharpe, gross, best-net half-life | 0.13 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | 0.01 |
| best-net half-life | 10 | 10 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.16 | **0.12** | 0.01 | 0.05 | 0.00 |
| unsmoothed (h0) | 0.00 | -0.03 | 0.01 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.02 | -0.03 | -0.04 | 0.03 | -0.03 | 0.01 | -0.05 | -0.04 | 0.02 | 0.03 | -0.01 | 0.02 | 0.02 | 0.07 | 0.02 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.59 | 0.00 | -2.29% | 2.08% | 16.5% |
| 2 | -0.42 | -0.00 | -1.58% | 1.35% | 10.7% |
| 5 | -0.18 | 0.16 | -0.66% | 1.01% | 8.0% |
| 10 | -0.14 | 0.13 | -0.50% | 0.72% | 5.7% |
| 20 | -0.19 | 0.04 | -0.62% | 0.51% | 4.0% |
| 40 | -0.27 | -0.05 | -0.79% | 0.41% | 3.2% |
| 60 | -0.28 | -0.06 | -0.77% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.07 | -0.06 | -0.04 | -0.05 | -0.05 | -0.08 | -0.05 | -0.06 | -0.06 | -0.07 | -0.06 | -0.06 | -0.05 | -0.05 | -0.07 | -0.09 | -0.06 | -0.04 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 1.70 | 1.46 | 1.24 | 0.84 | 1.59 | 1.34 |
| 2013 | -0.07 | -0.21 | -0.68 | -0.43 | -1.08 | 0.16 | -0.21 |
| 2014 | 0.07 | 1.59 | 1.33 | 0.90 | 0.20 | 1.50 | 1.30 |
| 2015 | -0.35 | -0.54 | -0.94 | -1.86 | -2.51 | -0.23 | -0.56 |
| 2016 | 0.28 | 0.22 | -0.33 | 0.21 | -0.69 | 0.77 | 0.34 |
| 2017 | 0.07 | -0.09 | -0.52 | 0.65 | -0.02 | -0.63 | -0.98 |
| 2018 | -0.28 | 0.06 | -0.23 | -0.21 | -0.68 | -0.38 | -0.59 |
| 2019 | -0.30 | -1.21 | -1.64 | -0.80 | -1.49 | -0.36 | -0.66 |
| 2020 | -0.05 | 0.33 | -0.01 | 0.34 | -0.23 | 0.17 | -0.13 |
| 2021 | -0.01 | -0.24 | -0.53 | 0.47 | 0.07 | -0.87 | -1.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.16

- Top 1% of name-days: -112% of the gross P&L (24% of the absolute contributions); top 10 names: -42%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.22% against 0.58%).
- Against the market: long side -0.39% a year (Sharpe -0.11), short side 0.94% (Sharpe 0.24; positive = its names lagged the market); long share -69%. Raw: long 6.59%, short -6.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.29% | 0.12 | 0.33 |
| mid | -84% | -0.49% | -0.20 | 0.27 |
| high | 133% | 0.78% | 0.33 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.540% | 92.9% | 60 |
| AIR@2004-01-02 | AIR | -0.301% | -51.8% | 1524 |
| SPB@2010-03-18 | SPB | -0.281% | -48.3% | 982 |
| FNSR@2004-01-02 |  | 0.271% | 46.6% | 968 |
| PLCE@2004-01-02 | PLCE | -0.266% | -45.8% | 1764 |
| HPQ@2004-01-02 | HPQ | 0.264% | 45.4% | 1691 |
| AKN@2004-11-24 | AKRX | -0.258% | -44.3% | 380 |
| GTI@2004-01-02 |  | 0.228% | 39.2% | 411 |
| AMAT@2004-01-02 | AMAT | -0.224% | -38.5% | 1307 |
| ROLL@2005-08-10 | ROLL | -0.217% | -37.3% | 1059 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.03081 | -92.8% | 2.8576% | 49.2% | yes |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.02958 | 51.2% | -1.5160% | -26.1% |  |
| 2018-11-01 | TRN@2004-01-02 | TRN | -0.06136 | -20.4% | 1.2529% | 21.6% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.01680 | 68.6% | -1.1525% | -19.9% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.02219 | -51.9% | 1.1505% | 19.8% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.02049 | -55.0% | 1.1269% | 19.4% |  |
| 2018-04-10 | PAY@2005-04-29 | PAY | 0.02136 | 51.9% | 1.1078% | 19.1% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.01132 | 84.2% | -0.9535% | -16.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00683 | 134.8% | 0.9210% | 15.9% |  |
| 2014-10-10 | SOLR@2008-07-24 | GTAT | -0.02340 | -37.2% | 0.8708% | 15.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.00

- Top 1% of name-days: -38912% of the gross P&L (17% of the absolute contributions); top 10 names: -1851%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.31% against 0.01%).
- Against the market: long side -0.35% a year (Sharpe -0.09), short side 0.33% (Sharpe 0.08; positive = its names lagged the market); long share 2159%. Raw: long 6.80%, short -6.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15184% | 0.81% | 0.29 | 0.32 |
| mid | -26556% | -1.41% | -0.53 | 0.26 |
| high | 11471% | 0.61% | 0.27 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.392% | 7360.2% | 469 |
| MU@2004-01-02 | MU | -0.342% | -6421.7% | 440 |
| SPB@2010-03-18 | SPB | -0.302% | -5680.4% | 336 |
| AKN@2004-11-24 | AKRX | -0.277% | -5213.6% | 276 |
| ROLL@2005-08-10 | ROLL | -0.257% | -4831.7% | 337 |
| AMBA@2012-10-10 | AMBA | 0.240% | 4517.4% | 54 |
| JOYG@2004-01-02 |  | 0.232% | 4361.2% | 605 |
| PLCE@2004-01-02 | PLCE | -0.228% | -4288.3% | 639 |
| GTI@2004-01-02 |  | 0.223% | 4184.4% | 249 |
| AA@2016-11-01 | AA | 0.221% | 4161.6% | 317 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.01626 | 134.8% | 2.1926% | 4126.5% |  |
| 2021-09-30 | BLI@2004-01-02 | BIG | -0.12753 | -10.4% | 1.3233% | 2490.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.01379 | 92.7% | 1.2782% | 2405.6% |  |
| 2018-11-01 | TRN@2004-01-02 | TRN | -0.05972 | -20.4% | 1.2195% | 2295.1% |  |
| 2020-01-27 | VIVO@2004-01-02 | VIVO | 0.05803 | 20.7% | 1.1996% | 2257.7% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.01655 | 68.6% | -1.1355% | -2137.1% |  |
| 2018-04-23 | AKN@2004-11-24 | AKRX | 0.03250 | -33.8% | -1.0969% | -2064.4% |  |
| 2018-10-05 | AMBA@2012-10-10 | AMBA | -0.29541 | -3.6% | 1.0556% | 1986.7% |  |
| 2013-04-18 | CY@2004-01-02 | CY | -0.10647 | -9.6% | 1.0254% | 1929.7% |  |
| 2014-10-28 | MXWL@2004-01-02 | MXWL | -0.07647 | 13.2% | -1.0066% | -1894.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | -0.13 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **85,430**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
