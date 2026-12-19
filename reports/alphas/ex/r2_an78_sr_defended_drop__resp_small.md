# r2_an78_sr_defended_drop__resp_small

As ctrl_resp, ranks 1,001-2,000 only.

Family AN, catalogue idea AN78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.75 / 0.75 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.92 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 286% / 38% / 21% |
| rank IC (1 session ahead), mean | 0.0061 |
| IC information ratio, annualised | 0.87 |
| IC t-stat (Newey-West, 10 lags) | 2.59 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0053 / 1.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.52 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.09 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | 1.02% |
| daily turnover | 6.0% |
| cost-model cost a year | 3.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.80% / 0.22% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.60 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.78 | 0.60 |
| residual Sharpe after momentum and reversal | 0.75 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.66 |
| rank IC x 100 | 0.61 | -0.26 |
| IC t-stat | 2.59 | -1.62 |
| P&L t-stat, gross, unsmoothed | 2.52 | 1.98 |
| Sharpe, gross, best-net half-life | 0.77 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.25 |
| best-net half-life | 10 | 10 |
| style R² | 0.12 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.78 | **0.75** | -0.09 | 0.10 | 0.04 |
| unsmoothed (h0) | 0.78 | 0.75 | -0.09 | 0.10 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.05 | -0.18 | 0.00 | 0.05 | 0.04 | -0.28 | -0.05 | -0.07 | 0.02 | 0.10 | 0.12 | 0.16 | 0.13 | -0.08 | 0.12 | 0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.09 | 0.78 | 0.27% | 1.85% | 14.7% |
| 2 | 0.13 | 0.64 | 0.38% | 1.27% | 10.1% |
| 5 | 0.27 | 0.72 | 0.74% | 1.03% | 8.2% |
| 10 | 0.39 | 0.77 | 1.02% | 0.76% | 6.0% |
| 20 | 0.25 | 0.58 | 0.60% | 0.56% | 4.5% |
| 40 | 0.17 | 0.48 | 0.39% | 0.44% | 3.5% |
| 60 | 0.15 | 0.44 | 0.32% | 0.40% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.61 | 0.58 | 0.59 | 0.68 | 0.57 | 0.65 | 0.61 | 0.59 | 0.51 | 0.51 | 0.51 | 0.55 | 0.52 | 0.50 | 0.57 | 0.59 | 0.54 | 0.48 | 0.50 | 0.49 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.66 | 2.12 | 1.44 | 2.12 | 1.44 | 2.08 | 1.66 |
| 2013 | 0.48 | -0.70 | -1.43 | -0.70 | -1.43 | -0.66 | -1.16 |
| 2014 | 1.37 | 2.11 | 1.31 | 2.11 | 1.31 | 1.68 | 1.34 |
| 2015 | 0.62 | 0.32 | -0.44 | 0.32 | -0.44 | 1.08 | 0.68 |
| 2016 | -0.37 | 1.35 | 0.59 | 1.35 | 0.59 | 1.12 | 0.69 |
| 2017 | 0.61 | -1.35 | -2.09 | -1.35 | -2.09 | -0.71 | -1.12 |
| 2018 | -0.41 | 3.06 | 2.20 | 3.06 | 2.20 | 1.92 | 1.50 |
| 2019 | 0.91 | 0.59 | -0.07 | 0.59 | -0.07 | -0.26 | -0.71 |
| 2020 | 0.92 | 0.67 | 0.18 | 0.67 | 0.18 | 0.23 | -0.07 |
| 2021 | 0.44 | 0.01 | -0.50 | 0.01 | -0.50 | 0.97 | 0.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.78

- Top 1% of name-days: 286% of the gross P&L (38% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 2.58% against 2.33%).
- Against the market: long side 2.11% a year (Sharpe 0.58), short side 0.22% (Sharpe 0.10; positive = its names lagged the market); long share 91%. Raw: long 8.91%, short -6.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.19% | 0.08 | 0.35 |
| mid | 43% | 0.99% | 0.40 | 0.32 |
| high | 49% | 1.15% | 0.76 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRTX@2013-07-15 | MRTX | -0.159% | -6.8% | 854 |
| TSRO@2012-06-28 |  | 0.158% | 6.8% | 1275 |
| JELD@2017-01-27 | JELD | 0.133% | 5.7% | 728 |
| MWK@2019-06-12 | ATER | 0.132% | 5.7% | 89 |
| WVE@2015-11-11 | WVE | -0.124% | -5.3% | 410 |
| PCG@2004-01-02 | PCG | 0.119% | 5.1% | 2123 |
| KBH@2004-01-02 | KBH | 0.115% | 4.9% | 2123 |
| P@2011-06-15 |  | 0.112% | 4.8% | 1506 |
| RUN@2015-08-05 | RUN | 0.111% | 4.7% | 985 |
| ZONA@2004-01-02 | RPRX | -0.110% | -4.7% | 632 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.01557 | -92.8% | -1.4439% | -6.2% | yes |
| 2019-12-30 | WVE@2015-11-11 | WVE | 0.02123 | -49.5% | -1.0501% | -4.5% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00969 | 87.0% | 0.8429% | 3.6% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | 0.01620 | 51.2% | 0.8302% | 3.6% |  |
| 2020-09-02 | CORT@2004-04-14 | CORT | 0.01377 | 58.5% | 0.8050% | 3.5% |  |
| 2017-08-07 | ZYNE@2015-08-05 | ZYNE | 0.01386 | -55.7% | -0.7724% | -3.3% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.01517 | -50.7% | -0.7693% | -3.3% |  |
| 2021-10-18 | RVNC@2014-02-06 | RVNC | 0.01921 | -39.2% | -0.7529% | -3.2% |  |
| 2018-07-25 | NVRO@2014-11-06 | NVRO | 0.02003 | 35.7% | 0.7152% | 3.1% |  |
| 2017-10-03 | TTS@2012-08-22 | TTS | 0.01904 | -36.0% | -0.6852% | -2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.76 | 0.29 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **94,299**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
