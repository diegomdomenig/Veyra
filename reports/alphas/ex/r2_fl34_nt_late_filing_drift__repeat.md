# r2_fl34_nt_late_filing_drift__repeat

FL34 late-filing drift: minus the sum over the firm's NT 10-K / NT 10-Q notices (known by 15:30, member on the known day, same form within 5 sessions counted once) of weight x 0.5^((t - t0)/h), weight 1.5 for an NT 10-Q and 1 for an NT 10-K, traded from the close of the known day; others 0, sessions with no live notice NaN; only repeat notices (another NT on rows t0-504 .. t0-1); half-life 42 sessions, kernel cut at 210.

Family FL, catalogue idea FL34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.37** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.28 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.31 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -150% / 51% / -87% |
| rank IC (1 session ahead), mean | -0.0047 |
| IC information ratio, annualised | -0.73 |
| IC t-stat (Newey-West, 10 lags) | -2.29 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0078 / -1.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.15 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -0.07 |
| annual return, net of 5 bps | 1.15% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.92% / 2.69% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.37 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.35 | 0.32 |
| residual Sharpe after momentum and reversal | 0.28 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.33 |
| rank IC x 100 | -0.47 | 0.04 |
| IC t-stat | -2.29 | 0.22 |
| P&L t-stat, gross, unsmoothed | 1.15 | 1.04 |
| Sharpe, gross, best-net half-life | 0.37 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.28 |
| best-net half-life | 5 | 5 |
| style R² | 0.06 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.37 | **0.28** | 0.25 | 0.01 | 0.05 |
| unsmoothed (h0) | 0.35 | 0.25 | 0.26 | 0.02 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.03 | 0.02 | 0.03 | -0.01 | 0.01 | 0.22 | 0.01 | 0.07 | 0.08 | -0.12 | -0.08 | -0.02 | -0.08 | 0.05 | 0.06 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.19 | 0.35 | 0.91% | 0.54% | 4.3% |
| 2 | 0.23 | 0.37 | 1.11% | 0.46% | 3.6% |
| 5 | 0.24 | 0.37 | 1.15% | 0.42% | 3.4% |
| 10 | 0.22 | 0.35 | 1.06% | 0.40% | 3.2% |
| 20 | 0.16 | 0.29 | 0.77% | 0.38% | 3.0% |
| 40 | 0.08 | 0.22 | 0.37% | 0.36% | 2.9% |
| 60 | 0.03 | 0.17 | 0.12% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.47 | -0.51 | -0.47 | -0.46 | -0.44 | -0.43 | -0.43 | -0.45 | -0.46 | -0.44 | -0.43 | -0.41 | -0.41 | -0.41 | -0.39 | -0.38 | -0.38 | -0.42 | -0.46 | -0.44 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.81 | -1.16 | -1.28 | -1.41 | -1.56 | -1.16 | -1.28 |
| 2013 | -0.15 | 1.76 | 1.60 | 1.88 | 1.70 | 1.76 | 1.60 |
| 2014 | -0.90 | -0.27 | -0.47 | -0.15 | -0.38 | -0.27 | -0.47 |
| 2015 | -1.15 | -0.10 | -0.24 | -0.09 | -0.26 | -0.10 | -0.24 |
| 2016 | 0.15 | 0.63 | 0.48 | 0.64 | 0.46 | 0.63 | 0.48 |
| 2017 | -0.58 | 1.99 | 1.81 | 2.01 | 1.81 | 1.99 | 1.81 |
| 2018 | 0.56 | 1.96 | 1.80 | 2.17 | 1.98 | 1.96 | 1.80 |
| 2019 | 0.89 | -0.18 | -0.32 | -0.49 | -0.67 | -0.18 | -0.32 |
| 2020 | -0.22 | 0.95 | 0.84 | 0.99 | 0.86 | 0.95 | 0.84 |
| 2021 | -1.52 | -0.44 | -0.56 | -0.53 | -0.66 | -0.44 | -0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.37

- Top 1% of name-days: -150% of the gross P&L (51% of the absolute contributions); top 10 names: -87%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 1.47% against 1.83%).
- Against the market: long side -0.92% a year (Sharpe -0.47), short side 2.69% (Sharpe 0.53; positive = its names lagged the market); long share -52%. Raw: long 6.95%, short -5.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 1.19% | 0.33 | 0.44 |
| mid | -12% | -0.23% | -0.07 | 0.31 |
| high | 47% | 0.87% | 0.43 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IRTC@2016-10-20 | IRTC | -0.500% | -27.3% | 1048 |
| GVA@2004-01-02 | GVA | -0.409% | -22.4% | 2517 |
| JDAS@2004-01-02 |  | -0.402% | -22.0% | 251 |
| TERP@2014-07-18 |  | -0.358% | -19.6% | 1281 |
| PUMP@2017-03-17 | PUMP | 0.342% | 18.7% | 525 |
| TWGP@2004-10-21 | TWGP | 0.328% | 17.9% | 462 |
| MXWL@2004-01-02 | MXWL | -0.305% | -16.7% | 901 |
| SUPN@2012-05-01 | SUPN | -0.280% | -15.3% | 1638 |
| VREX@2017-01-30 | VREX | -0.273% | -14.9% | 796 |
| APPY@2007-08-28 | RIOT | 0.259% | 14.2% | 439 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-11-27 | RAH@2004-01-02 | RAH | -0.06879 | 26.4% | -1.8189% | -10.0% |  |
| 2012-05-08 | LRN@2007-12-13 | LRN | -0.11824 | -14.1% | 1.6680% | 9.1% |  |
| 2020-03-09 | PUMP@2017-03-17 | PUMP | -0.03543 | -41.8% | 1.4796% | 8.1% |  |
| 2019-03-14 | WAGE@2012-05-10 | WAGE | -0.04801 | 30.5% | -1.4660% | -8.0% |  |
| 2015-02-13 | MX@2011-03-11 | MX | -0.02596 | -49.9% | 1.2964% | 7.1% |  |
| 2012-11-01 | JDAS@2004-01-02 | JDAS | -0.07288 | 17.3% | -1.2627% | -6.9% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.02006 | -62.3% | 1.2505% | 6.8% |  |
| 2012-11-13 | WFT@2004-01-02 | WFT | -0.07686 | -15.9% | 1.2221% | 6.7% |  |
| 2020-03-19 | PUMP@2017-03-17 | PUMP | -0.03056 | 39.7% | -1.2144% | -6.7% |  |
| 2021-02-05 | VREX@2017-01-30 | VREX | -0.06644 | 17.9% | -1.1892% | -6.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.35

- Top 1% of name-days: -162% of the gross P&L (51% of the absolute contributions); top 10 names: -170%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 1.35% against 1.70%).
- Against the market: long side -0.79% a year (Sharpe -0.40), short side 2.44% (Sharpe 0.48; positive = its names lagged the market); long share -48%. Raw: long 7.07%, short -5.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 1.03% | 0.29 | 0.43 |
| mid | -8% | -0.14% | -0.04 | 0.31 |
| high | 48% | 0.81% | 0.40 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IRTC@2016-10-20 | IRTC | -0.547% | -32.1% | 1048 |
| GVA@2004-01-02 | GVA | -0.462% | -27.1% | 2517 |
| JDAS@2004-01-02 |  | -0.411% | -24.1% | 251 |
| FLR@2004-01-02 | FLR | -0.354% | -20.8% | 2517 |
| TWGP@2004-10-21 | TWGP | 0.353% | 20.7% | 462 |
| TERP@2014-07-18 |  | -0.304% | -17.8% | 1281 |
| BABY@2004-01-02 | NTUS | -0.298% | -17.5% | 2475 |
| MXWL@2004-01-02 | MXWL | -0.292% | -17.1% | 901 |
| VREX@2017-01-30 | VREX | -0.289% | -17.0% | 796 |
| SUPN@2012-05-01 | SUPN | -0.285% | -16.7% | 1638 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-11-27 | RAH@2004-01-02 | RAH | -0.06614 | 26.4% | -1.7487% | -10.3% |  |
| 2012-02-06 | LRN@2007-12-13 | LRN | -0.16635 | 8.0% | -1.3248% | -7.8% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.02035 | -62.3% | 1.2680% | 7.5% |  |
| 2012-11-01 | JDAS@2004-01-02 | JDAS | -0.07316 | 17.3% | -1.2677% | -7.5% |  |
| 2019-03-14 | WAGE@2012-05-10 | WAGE | -0.04081 | 30.5% | -1.2460% | -7.3% |  |
| 2015-02-13 | MX@2011-03-11 | MX | -0.02480 | -49.9% | 1.2385% | 7.3% |  |
| 2012-05-08 | LRN@2007-12-13 | LRN | -0.08638 | -14.1% | 1.2186% | 7.2% |  |
| 2020-03-09 | PUMP@2017-03-17 | PUMP | -0.02893 | -41.8% | 1.2081% | 7.1% |  |
| 2021-02-05 | VREX@2017-01-30 | VREX | -0.06723 | 17.9% | -1.2033% | -7.1% |  |
| 2021-09-24 | MDP@2004-01-02 | MDP | -0.04650 | 25.4% | -1.1820% | -6.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.53 | -0.40 | -0.32 |

## Trials

Trials in this window, every evaluation counted: **39,482**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
