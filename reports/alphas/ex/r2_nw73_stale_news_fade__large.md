# r2_nw73_stale_news_fade__large

As main, large half only (market-cap rank <= 1,000).

Family NW, catalogue idea NW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.32 / -0.18 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.46 / 0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 71% / 25% / 50% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.46 |
| IC t-stat (Newey-West, 10 lags) | 1.41 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 9% |
| event IC (scored names only), mean / t-stat | 0.0021 / 1.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.63 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.38 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.49 |
| annual return, net of 5 bps | -0.37% |
| daily turnover | 9.4% |
| cost-model cost a year | 1.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.09% / 0.96% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.46 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.20 | 0.19 |
| residual Sharpe after momentum and reversal | 0.32 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.43 |
| rank IC x 100 | 0.06 | 0.10 |
| IC t-stat | 1.41 | 1.86 |
| P&L t-stat, gross, unsmoothed | 0.63 | 0.61 |
| Sharpe, gross, best-net half-life | 0.50 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | -0.10 |
| best-net half-life | 20 | 20 |
| style R² | 0.25 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.53 | **0.32** | -0.10 | 0.25 | 0.21 |
| unsmoothed (h0) | 0.20 | -0.18 | -0.01 | 0.53 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.27 | 0.04 | -0.08 | 0.02 | 0.15 | -0.27 | -0.31 | -0.11 | -0.15 | 0.16 | 0.22 | 0.15 | 0.16 | -0.10 | 0.25 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.24 | 0.20 | -9.44% | 10.04% | 79.7% |
| 2 | -1.32 | 0.26 | -4.21% | 4.80% | 38.1% |
| 5 | -0.76 | 0.44 | -1.96% | 2.86% | 22.7% |
| 10 | -0.38 | 0.53 | -0.88% | 1.83% | 14.6% |
| 20 | -0.18 | 0.50 | -0.37% | 1.19% | 9.4% |
| 40 | -0.23 | 0.29 | -0.47% | 0.83% | 6.6% |
| 60 | -0.19 | 0.26 | -0.41% | 0.71% | 5.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.07 | 0.01 | -0.02 | 0.01 | -0.03 | 0.00 | 0.01 | 0.01 | -0.01 | 0.01 | -0.03 | -0.02 | -0.02 | -0.02 | 0.01 | -0.01 | -0.01 | 0.04 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | -0.18 | -1.29 | 0.16 | -2.77 | -0.22 | -1.01 |
| 2013 | 0.08 | 0.23 | -1.03 | 1.85 | -1.55 | -0.19 | -1.09 |
| 2014 | 0.17 | 0.21 | -0.97 | 0.32 | -3.09 | -0.04 | -0.94 |
| 2015 | -0.04 | -0.58 | -1.42 | -1.80 | -4.41 | -0.74 | -1.34 |
| 2016 | 0.12 | 2.41 | 1.37 | 0.68 | -1.85 | 2.94 | 2.18 |
| 2017 | 0.14 | -0.10 | -1.11 | -0.62 | -3.42 | -0.36 | -1.11 |
| 2018 | -0.21 | 0.16 | -0.95 | -1.60 | -4.64 | 0.67 | -0.11 |
| 2019 | 0.17 | 1.74 | 0.83 | 1.30 | -1.46 | 1.75 | 1.02 |
| 2020 | 0.14 | 1.09 | 0.52 | 1.54 | -0.05 | 0.90 | 0.46 |
| 2021 | 0.20 | 0.02 | -0.82 | -0.27 | -2.06 | 0.22 | -0.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.53

- Top 1% of name-days: 71% of the gross P&L (25% of the absolute contributions); top 10 names: 50%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 1.01% against 1.21%).
- Against the market: long side 0.19% a year (Sharpe 0.08), short side 1.01% (Sharpe 0.39; positive = its names lagged the market); long share 16%. Raw: long 8.06%, short -6.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -10% | -0.12% | -0.25 | 0.03 |
| mid | 3% | 0.04% | 0.04 | 0.23 |
| high | 107% | 1.29% | 0.62 | 0.74 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WFR@2004-01-02 | SUNE | -0.115% | -9.6% | 536 |
| GMCR@2004-01-02 |  | 0.112% | 9.3% | 1068 |
| ROKU@2017-09-28 | ROKU | 0.089% | 7.4% | 818 |
| IPOC@2020-06-12 | CLOV | 0.087% | 7.2% | 128 |
| TXMD@2013-04-23 | TXMD | 0.078% | 6.4% | 107 |
| PCG@2004-01-02 | PCG | 0.076% | 6.3% | 2517 |
| HLF@2004-12-16 | HLF | 0.072% | 5.9% | 2517 |
| PAH@2014-01-23 | ESI | 0.071% | 5.9% | 1742 |
| CXO@2007-08-03 |  | 0.067% | 5.5% | 2285 |
| UAUA@2006-02-02 | UAL | 0.066% | 5.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.01191 | 74.6% | 0.8881% | 7.4% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.01687 | 51.7% | 0.8721% | 7.2% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.01149 | 71.9% | 0.8264% | 6.8% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00786 | 85.8% | 0.6743% | 5.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00580 | 95.2% | -0.5523% | -4.6% |  |
| 2016-01-07 | WFR@2004-01-02 | SUNE | 0.01346 | -39.4% | -0.5299% | -4.4% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.00836 | 63.2% | 0.5285% | 4.4% |  |
| 2018-06-05 | TXMD@2013-04-23 | TXMD | 0.03943 | 13.2% | 0.5217% | 4.3% |  |
| 2015-09-03 | SCMP@2007-08-02 | SCMP | -0.04508 | -11.3% | 0.5081% | 4.2% |  |
| 2021-02-02 | RIMM@2004-01-02 | BB | 0.02332 | -21.1% | -0.4910% | -4.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.20

- Top 1% of name-days: -104% of the gross P&L (15% of the absolute contributions); top 10 names: -64%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.85% against 0.85%).
- Against the market: long side 0.10% a year (Sharpe 0.03), short side 0.75% (Sharpe 0.19; positive = its names lagged the market); long share 12%. Raw: long 7.97%, short -7.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -38% | -0.32% | -0.44 | 0.02 |
| mid | 17% | 0.15% | 0.08 | 0.19 |
| high | 121% | 1.03% | 0.28 | 0.78 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.340% | -40.0% | 158 |
| SQ@2015-11-19 | SQ | -0.195% | -23.0% | 548 |
| WFR@2004-01-02 | SUNE | -0.191% | -22.4% | 217 |
| TLRY@2018-07-19 | TLRY | 0.177% | 20.8% | 24 |
| FB@2012-05-18 | FB | 0.175% | 20.6% | 1602 |
| ISIS@2004-01-02 | IONS | -0.169% | -19.9% | 548 |
| LNKD@2011-05-19 |  | -0.159% | -18.7% | 378 |
| WYNN@2004-01-02 | WYNN | 0.155% | 18.2% | 1061 |
| ICPT@2012-10-11 | ICPT | 0.153% | 18.0% | 162 |
| TWLO@2016-06-23 | TWLO | -0.149% | -17.5% | 179 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.02616 | 95.2% | -2.4907% | -29.3% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | -0.03011 | -49.7% | 1.4960% | 17.6% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.02143 | 63.2% | 1.3553% | 16.0% |  |
| 2016-02-05 | LNKD@2011-05-19 | LNKD | 0.02920 | -43.6% | -1.2743% | -15.0% |  |
| 2012-01-04 | PRC@2006-08-29 | MHR | -0.14044 | 7.7% | -1.0843% | -12.8% |  |
| 2020-11-06 | GBT@2015-08-12 | GBT | -0.02861 | -36.7% | 1.0488% | 12.4% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.01939 | -51.9% | 1.0052% | 11.8% |  |
| 2020-05-07 | TWLO@2016-06-23 | TWLO | -0.02479 | 39.6% | -0.9820% | -11.6% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.01659 | 51.7% | 0.8580% | 10.1% |  |
| 2017-01-03 | MBLY@2014-08-01 | MBLY | -0.10620 | 7.9% | -0.8441% | -9.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.07 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **84,093**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
