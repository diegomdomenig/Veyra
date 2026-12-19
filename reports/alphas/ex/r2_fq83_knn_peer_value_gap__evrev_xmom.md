# r2_fq83_knn_peer_value_gap__evrev_xmom

__evrev (ln(EV / revenue), loss-makers included, the broadest book) at equal 12-1 momentum.

Family FU-Q, catalogue idea FQ83; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.12** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.18 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.11 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 47% / 12% / -113% |
| rank IC (1 session ahead), mean | -0.0022 |
| IC information ratio, annualised | -0.62 |
| IC t-stat (Newey-West, 10 lags) | -1.68 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0022 / -1.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.34 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.31 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | -0.54% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.34% / -0.19% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 72% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | 0.13 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.12 | 0.13 |
| residual Sharpe after momentum and reversal | 0.18 | 0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.11 | 0.09 |
| rank IC x 100 | -0.22 | -0.42 |
| IC t-stat | -1.68 | -2.53 |
| P&L t-stat, gross, unsmoothed | 0.34 | 0.39 |
| Sharpe, gross, best-net half-life | 0.06 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.13 |
| best-net half-life | 2 | 2 |
| style R² | 0.62 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.12 | **0.18** | -0.19 | 0.08 | 0.16 |
| unsmoothed (h0) | 0.12 | 0.18 | -0.19 | 0.08 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.04 | -0.35 | -0.02 | 0.05 | -0.04 | -0.40 | -0.07 | -0.53 | 0.09 | 0.33 | 0.48 | 0.48 | 0.52 | -0.27 | 0.62 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | 0.12 | -0.73% | 0.77% | 6.1% |
| 2 | -0.23 | 0.06 | -0.54% | 0.44% | 3.5% |
| 5 | -0.24 | 0.02 | -0.56% | 0.35% | 2.8% |
| 10 | -0.27 | -0.03 | -0.64% | 0.31% | 2.5% |
| 20 | -0.32 | -0.09 | -0.75% | 0.28% | 2.3% |
| 40 | -0.36 | -0.14 | -0.85% | 0.27% | 2.1% |
| 60 | -0.37 | -0.16 | -0.88% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.22 | -0.23 | -0.25 | -0.26 | -0.26 | -0.27 | -0.27 | -0.27 | -0.28 | -0.30 | -0.30 | -0.32 | -0.32 | -0.34 | -0.34 | -0.34 | -0.34 | -0.35 | -0.36 | -0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | 1.17 | 0.49 | 1.17 | 0.49 | 1.07 | 0.62 |
| 2013 | 0.53 | 1.43 | 0.84 | 1.43 | 0.84 | 1.39 | 0.98 |
| 2014 | 0.32 | 0.87 | 0.39 | 0.87 | 0.39 | 0.92 | 0.59 |
| 2015 | -0.42 | -0.13 | -0.67 | -0.13 | -0.67 | -0.31 | -0.67 |
| 2016 | 0.62 | 2.11 | 1.67 | 2.11 | 1.67 | 2.00 | 1.71 |
| 2017 | -0.51 | -0.72 | -1.19 | -0.72 | -1.19 | -0.88 | -1.20 |
| 2018 | -0.78 | -1.27 | -1.78 | -1.27 | -1.78 | -1.42 | -1.76 |
| 2019 | -1.10 | -1.85 | -2.40 | -1.85 | -2.40 | -1.78 | -2.13 |
| 2020 | -1.12 | -1.76 | -2.16 | -1.76 | -2.16 | -1.94 | -2.21 |
| 2021 | 0.27 | 1.57 | 1.32 | 1.57 | 1.32 | 1.59 | 1.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.12

- Top 1% of name-days: 47% of the gross P&L (12% of the absolute contributions); top 10 names: -113%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.25% against 0.29%).
- Against the market: long side 0.44% a year (Sharpe 0.37), short side -0.15% (Sharpe -0.08; positive = its names lagged the market); long share 151%. Raw: long 8.32%, short -8.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 126% | 0.36% | 0.37 | 0.31 |
| mid | -111% | -0.32% | -0.23 | 0.34 |
| high | 84% | 0.24% | 0.19 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.077% | -26.6% | 544 |
| DPZ@2004-07-13 | DPZ | -0.056% | -19.4% | 2477 |
| TSLA@2010-06-29 | TSLA | -0.056% | -19.4% | 2477 |
| SKX@2004-01-02 | SKX | 0.049% | 17.0% | 2455 |
| POOL@2004-01-02 | POOL | -0.047% | -16.4% | 2517 |
| AAON@2004-01-02 | AAON | -0.047% | -16.3% | 2455 |
| EXAS@2004-01-02 | EXAS | -0.047% | -16.2% | 2454 |
| MPWR@2004-11-19 | MPWR | -0.044% | -15.3% | 2455 |
| LYV@2005-12-22 | LYV | 0.044% | 15.2% | 2477 |
| UBNT@2011-10-14 | UI | -0.044% | -15.1% | 2287 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00217 | 151.2% | -0.3280% | -11.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00165 | 170.8% | 0.2824% | 9.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00131 | 130.4% | 0.1707% | 5.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00155 | 99.8% | -0.1542% | -5.3% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00148 | 95.9% | 0.1423% | 4.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00060 | 230.9% | 0.1393% | 4.8% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | 0.00171 | -78.8% | -0.1351% | -4.7% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00166 | 80.4% | -0.1333% | -4.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00078 | 168.1% | 0.1306% | 4.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00111 | 112.2% | -0.1246% | -4.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | -0.22 | -0.28 |

## Trials

Trials in this window, every evaluation counted: **81,699**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
