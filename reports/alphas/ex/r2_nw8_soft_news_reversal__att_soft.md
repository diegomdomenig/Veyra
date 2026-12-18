# r2_nw8_soft_news_reversal__att_soft

As __att, only names whose 3 sessions hold a SOFTONLY day and no CORP or analyst item (others 0).

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.17 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.42 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -288% / 40% / -39% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.50 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0114 / -2.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.24 |
| Sharpe, net, traded one session later | -0.43 |
| Sharpe, net of the cost model ($100M) | -1.05 |
| annual return, net of 5 bps | -1.02% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.30% / 0.14% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.43 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.43 | 0.43 |
| residual Sharpe after momentum and reversal | 0.17 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.43 |
| rank IC x 100 | 0.09 | 0.10 |
| IC t-stat | 0.50 | 0.66 |
| P&L t-stat, gross, unsmoothed | 1.22 | 1.19 |
| Sharpe, gross, best-net half-life | -0.07 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 | -0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.27 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.43 | **0.17** | 0.01 | 0.29 | 0.11 |
| unsmoothed (h0) | 0.43 | 0.17 | 0.01 | 0.29 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.10 | -0.27 | 0.15 | -0.08 | -0.29 | -0.23 | -0.15 | -0.07 | 0.05 | 0.08 | 0.20 | 0.26 | 0.20 | -0.14 | 0.27 | -0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.24 | 0.43 | -10.23% | 11.33% | 89.9% |
| 2 | -2.08 | 0.02 | -5.01% | 4.80% | 38.1% |
| 5 | -1.54 | -0.17 | -3.24% | 2.62% | 20.8% |
| 10 | -1.15 | -0.20 | -2.28% | 1.63% | 12.9% |
| 20 | -0.83 | -0.16 | -1.61% | 1.05% | 8.3% |
| 40 | -0.59 | -0.10 | -1.19% | 0.73% | 5.8% |
| 60 | -0.49 | -0.07 | -1.02% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.00 | 0.19 | 0.28 | 0.35 | 0.20 | 0.22 | 0.27 | 0.31 | 0.18 | 0.14 | 0.08 | 0.11 | 0.17 | 0.06 | -0.10 | 0.02 | 0.19 | 0.33 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.73 | 2.03 | -2.57 | 2.03 | -2.57 | 2.27 | 1.82 |
| 2013 | -0.23 | 0.58 | -4.58 | 0.58 | -4.58 | -2.66 | -3.26 |
| 2014 | -0.84 | -1.51 | -6.80 | -1.51 | -6.80 | -0.82 | -1.51 |
| 2015 | -0.16 | -1.34 | -5.67 | -1.34 | -5.67 | -1.31 | -1.76 |
| 2016 | 0.47 | 1.76 | -2.49 | 1.76 | -2.49 | 1.72 | 1.26 |
| 2017 | 0.93 | 1.20 | -3.26 | 1.20 | -3.26 | 0.36 | -0.26 |
| 2018 | 0.29 | -1.04 | -4.67 | -1.04 | -4.67 | 1.30 | 0.75 |
| 2019 | 0.95 | 0.63 | -2.99 | 0.63 | -2.99 | -1.19 | -1.64 |
| 2020 | 0.26 | 2.22 | -0.17 | 2.22 | -0.17 | -1.00 | -1.33 |
| 2021 | -0.04 | -0.90 | -3.53 | -0.90 | -3.53 | 0.38 | 0.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.43

- Top 1% of name-days: -288% of the gross P&L (40% of the absolute contributions); top 10 names: -39%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 1.28% against 1.35%).
- Against the market: long side 0.03% a year (Sharpe 0.02), short side 1.35% (Sharpe 0.39; positive = its names lagged the market); long share 2%. Raw: long 7.89%, short -6.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | 0.90% | 0.56 | 0.22 |
| mid | 49% | 0.66% | 0.34 | 0.29 |
| high | -16% | -0.22% | -0.09 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IPOA@2017-09-29 | SPCE | -0.161% | -12.0% | 545 |
| RAD@2004-01-02 | RAD | -0.145% | -10.7% | 1488 |
| ARWR@2004-09-03 | ARWR | -0.130% | -9.6% | 1429 |
| TDSC@2004-01-02 | DDD | 0.120% | 8.9% | 2434 |
| DB@2004-01-02 | DB | -0.117% | -8.7% | 2517 |
| FSLR@2006-11-17 | FSLR | -0.105% | -7.8% | 2517 |
| UAUA@2006-02-02 | UAL | 0.097% | 7.2% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.092% | 6.9% | 1742 |
| RIMM@2004-01-02 | BB | -0.092% | -6.8% | 2307 |
| AMD@2004-01-02 | AMD | -0.089% | -6.6% | 1532 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-09-06 | ARWR@2004-09-03 | ARWR | -0.02492 | 37.5% | -0.9349% | -7.0% |  |
| 2017-12-29 | WATT@2014-03-28 | WATT | -0.02154 | -38.4% | 0.8268% | 6.1% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00932 | 87.0% | -0.8104% | -6.0% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | -0.01571 | -49.7% | 0.7803% | 5.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00788 | 98.0% | -0.7720% | -5.7% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | -0.00986 | -69.4% | 0.6838% | 5.1% |  |
| 2015-11-17 | ARG@2004-01-02 | ARG | -0.02180 | 29.4% | -0.6399% | -4.8% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00927 | 68.6% | -0.6358% | -4.7% |  |
| 2021-07-23 | VNE@2018-07-02 | VNE | -0.01095 | 56.4% | -0.6176% | -4.6% |  |
| 2018-05-01 | PNR@2004-01-02 | PNR | -0.01845 | -33.4% | 0.6161% | 4.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.10 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **66,747**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
