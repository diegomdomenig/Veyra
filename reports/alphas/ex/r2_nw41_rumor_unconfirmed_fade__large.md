# r2_nw41_rumor_unconfirmed_fade__large

As main, large half only (market-cap rank <= 1,000).

Family NW, catalogue idea NW41; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.48 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.60 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -163% / 34% / -80% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.90 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0026 / 0.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.93 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.11 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | 0.31% |
| daily turnover | 7.8% |
| cost-model cost a year | 1.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.39% / 1.94% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.49 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.29 | 0.37 |
| residual Sharpe after momentum and reversal | 0.48 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.53 |
| rank IC x 100 | 0.16 | -0.09 |
| IC t-stat | 0.90 | -0.59 |
| P&L t-stat, gross, unsmoothed | 0.93 | 1.26 |
| Sharpe, gross, best-net half-life | 0.53 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.21 |
| best-net half-life | 5 | 5 |
| style R² | 0.05 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.53 | **0.48** | -0.01 | 0.06 | 0.01 |
| unsmoothed (h0) | 0.29 | 0.21 | -0.02 | 0.11 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.15 | -0.05 | 0.03 | -0.08 | -0.05 | -0.00 | -0.08 | 0.03 | -0.05 | 0.02 | 0.06 | 0.07 | 0.02 | 0.01 | 0.05 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.37 | 0.29 | -1.27% | 2.03% | 16.1% |
| 2 | -0.01 | 0.48 | -0.02% | 1.29% | 10.3% |
| 5 | 0.11 | 0.53 | 0.31% | 0.98% | 7.8% |
| 10 | 0.10 | 0.47 | 0.28% | 0.75% | 5.9% |
| 20 | -0.01 | 0.31 | -0.03% | 0.55% | 4.3% |
| 40 | -0.21 | 0.07 | -0.50% | 0.42% | 3.4% |
| 60 | -0.35 | -0.08 | -0.82% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.17 | 0.19 | 0.18 | 0.23 | 0.24 | 0.23 | 0.23 | 0.19 | 0.21 | 0.21 | 0.23 | 0.18 | 0.26 | 0.24 | 0.20 | 0.19 | 0.20 | 0.14 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.38 | 2.14 | 1.74 | 1.60 | 0.92 | 2.14 | 1.74 |
| 2013 | -0.55 | 0.12 | -0.31 | 0.17 | -0.56 | 0.12 | -0.31 |
| 2014 | 0.62 | 1.09 | 0.53 | 0.79 | -0.09 | 1.09 | 0.53 |
| 2015 | 0.20 | 0.53 | 0.01 | -0.58 | -1.34 | 0.53 | 0.01 |
| 2016 | -0.52 | 0.67 | 0.18 | 0.75 | -0.10 | 0.67 | 0.18 |
| 2017 | 1.06 | 1.13 | 0.63 | 0.70 | -0.09 | 1.13 | 0.63 |
| 2018 | 0.26 | 0.18 | -0.34 | -0.16 | -1.01 | 0.18 | -0.34 |
| 2019 | 0.78 | 1.22 | 0.74 | 1.61 | 0.83 | 1.22 | 0.74 |
| 2020 | 0.28 | -0.73 | -1.10 | -0.63 | -1.16 | -0.73 | -1.10 |
| 2021 | -0.14 | -0.16 | -0.42 | -0.36 | -0.74 | -0.16 | -0.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.53

- Top 1% of name-days: -163% of the gross P&L (34% of the absolute contributions); top 10 names: -80%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.66% against 1.55%).
- Against the market: long side -0.39% a year (Sharpe -0.23), short side 1.94% (Sharpe 0.59; positive = its names lagged the market); long share -25%. Raw: long 7.47%, short -5.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -76% | -1.17% | -0.80 | 0.16 |
| mid | 72% | 1.11% | 0.59 | 0.21 |
| high | 104% | 1.61% | 0.57 | 0.63 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.580% | -37.5% | 2517 |
| AAPL@2004-01-02 | AAPL | -0.254% | -16.4% | 2517 |
| RIMM@2004-01-02 | BB | 0.226% | 14.6% | 2307 |
| AMC@2013-12-18 | AMC | -0.221% | -14.3% | 1491 |
| NFLX@2004-01-02 | NFLX | -0.197% | -12.7% | 2517 |
| FB@2012-05-18 | FB | -0.195% | -12.6% | 2162 |
| GME@2004-01-02 | GME | -0.186% | -12.0% | 2285 |
| JCP@2004-01-02 | JCP | 0.159% | 10.3% | 1385 |
| P@2011-06-15 |  | 0.135% | 8.7% | 1635 |
| AMZN@2004-01-02 | AMZN | -0.124% | -8.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.01412 | 103.9% | -1.4676% | -9.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01386 | 95.2% | -1.3201% | -8.6% |  |
| 2021-03-25 | GME@2004-01-02 | GME | -0.01823 | 52.7% | -0.9606% | -6.2% |  |
| 2012-07-12 | SVU@2004-01-02 | SVU | -0.01748 | -49.1% | 0.8592% | 5.6% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.01710 | -41.2% | 0.7046% | 4.6% |  |
| 2021-03-08 | GME@2004-01-02 | GME | -0.01536 | 41.2% | -0.6331% | -4.1% |  |
| 2021-03-24 | GME@2004-01-02 | GME | -0.01773 | -33.8% | 0.5991% | 3.9% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | -0.00986 | 56.9% | -0.5615% | -3.6% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00861 | 64.9% | -0.5585% | -3.6% |  |
| 2014-08-25 | ITMN@2004-01-02 | ITMN | -0.01560 | 35.4% | -0.5525% | -3.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.29

- Top 1% of name-days: -321% of the gross P&L (39% of the absolute contributions); top 10 names: -141%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 1.16% against 1.01%).
- Against the market: long side -0.24% a year (Sharpe -0.13), short side 1.25% (Sharpe 0.32; positive = its names lagged the market); long share -24%. Raw: long 7.58%, short -6.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -104% | -1.05% | -0.70 | 0.17 |
| mid | 74% | 0.75% | 0.40 | 0.21 |
| high | 130% | 1.31% | 0.39 | 0.62 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.540% | -53.5% | 2509 |
| PLUG@2004-01-02 | PLUG | -0.348% | -34.5% | 434 |
| AMC@2013-12-18 | AMC | -0.246% | -24.3% | 1483 |
| AAPL@2004-01-02 | AAPL | -0.244% | -24.1% | 2509 |
| GME@2004-01-02 | GME | -0.178% | -17.6% | 2277 |
| AMD@2004-01-02 | AMD | -0.154% | -15.3% | 1524 |
| RIMM@2004-01-02 | BB | 0.145% | 14.4% | 2299 |
| P@2011-06-15 |  | 0.140% | 13.9% | 1635 |
| VIA.B@2004-01-02 | VIAC | 0.138% | 13.7% | 2509 |
| RIG@2004-01-02 | RIG | -0.134% | -13.3% | 1950 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.01614 | 103.9% | -1.6772% | -16.6% |  |
| 2021-01-07 | PLUG@2004-01-02 | PLUG | -0.04144 | 35.1% | -1.4551% | -14.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01337 | 95.2% | -1.2734% | -12.6% |  |
| 2021-01-12 | PLUG@2004-01-02 | PLUG | -0.04741 | 22.3% | -1.0586% | -10.5% |  |
| 2021-03-25 | GME@2004-01-02 | GME | -0.02006 | 52.7% | -1.0570% | -10.5% |  |
| 2012-07-12 | SVU@2004-01-02 | SVU | -0.01952 | -49.1% | 0.9592% | 9.5% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.01412 | 67.9% | -0.9583% | -9.5% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | -0.01652 | 55.9% | -0.9240% | -9.2% |  |
| 2014-08-25 | ITMN@2004-01-02 | ITMN | -0.02280 | 35.4% | -0.8072% | -8.0% |  |
| 2021-01-28 | GME@2004-01-02 | GME | -0.01581 | -44.3% | 0.7001% | 6.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.30 | -0.33 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **79,697**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
