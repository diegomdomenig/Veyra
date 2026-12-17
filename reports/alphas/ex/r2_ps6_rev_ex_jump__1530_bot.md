# r2_ps6_rev_ex_jump__1530_bot

__1530 within the less liquid half.

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.19** |
| Sharpe, gross, unsmoothed | 1.19 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.96 / 0.96 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.26 / 1.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 12% / 6% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.71 |
| IC t-stat (Newey-West, 10 lags) | 1.95 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 1.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.21 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.14 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -1.38 |
| annual return, net of 5 bps | 0.10% |
| daily turnover | 13.3% |
| cost-model cost a year | 6.24% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.38% / 0.64% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.19 | 0.98 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.19 | 0.98 |
| residual Sharpe after momentum and reversal | 0.96 | 0.79 |
| Sharpe, gross, returns clipped at ±30% | 1.26 | 1.04 |
| rank IC x 100 | 0.20 | 0.26 |
| IC t-stat | 1.95 | 2.24 |
| P&L t-stat, gross, unsmoothed | 3.21 | 2.82 |
| Sharpe, gross, best-net half-life | 0.62 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | 0.09 |
| best-net half-life | 20 | 20 |
| style R² | 0.48 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.19 | **0.96** | 0.02 | 0.72 | 0.63 |
| unsmoothed (h0) | 1.19 | 0.96 | 0.02 | 0.72 | 0.63 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.32 | 0.06 | -0.10 | 0.04 | 0.19 | -0.31 | -0.55 | -0.10 | -0.26 | 0.14 | 0.25 | 0.14 | 0.06 | -0.04 | 0.48 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.14 | 1.19 | -3.88% | 7.67% | 60.9% |
| 2 | -0.43 | 0.89 | -1.47% | 4.27% | 33.9% |
| 5 | -0.21 | 0.77 | -0.70% | 3.03% | 24.1% |
| 10 | -0.04 | 0.73 | -0.12% | 2.26% | 18.0% |
| 20 | 0.03 | 0.62 | 0.10% | 1.67% | 13.3% |
| 40 | -0.02 | 0.43 | -0.07% | 1.25% | 9.9% |
| 60 | -0.08 | 0.31 | -0.27% | 1.07% | 8.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | -0.12 | -0.12 | -0.15 | -0.20 | -0.27 | -0.20 | -0.14 | -0.12 | -0.03 | 0.09 | 0.07 | 0.05 | -0.03 | -0.06 | -0.07 | -0.05 | -0.10 | -0.11 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 3.35 | -1.06 | 3.35 | -1.06 | 2.04 | 1.04 |
| 2013 | 0.37 | 4.03 | -1.07 | 4.03 | -1.07 | 0.59 | -0.56 |
| 2014 | 0.11 | 0.78 | -2.77 | 0.78 | -2.77 | -0.71 | -1.40 |
| 2015 | 0.33 | 1.02 | -2.14 | 1.02 | -2.14 | -0.36 | -1.01 |
| 2016 | 0.25 | 1.35 | -1.85 | 1.35 | -1.85 | 0.89 | 0.11 |
| 2017 | 0.34 | 0.80 | -2.98 | 0.80 | -2.98 | 1.43 | 0.56 |
| 2018 | -0.02 | -0.43 | -4.41 | -0.43 | -4.41 | -0.70 | -1.57 |
| 2019 | -0.32 | -0.83 | -4.27 | -0.83 | -4.27 | 1.15 | 0.40 |
| 2020 | 0.86 | 2.53 | 1.52 | 2.53 | 1.52 | 1.16 | 0.88 |
| 2021 | -0.07 | 0.33 | -1.90 | 0.33 | -1.90 | 0.99 | 0.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.19

- Top 1% of name-days: 48% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.26 (return a year 4.06% against 4.05%).
- Against the market: long side 2.06% a year (Sharpe 0.83), short side 1.99% (Sharpe 0.86; positive = its names lagged the market); long share 51%. Raw: long 9.92%, short -5.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 75% | 3.03% | 1.28 | 0.66 |
| mid | 25% | 1.02% | 0.67 | 0.34 |
| high | 0% | 0.00% | 0.29 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2004-01-02 | ICPT | -0.077% | -1.9% | 297 |
| INSM@2004-01-02 | INSM | 0.053% | 1.3% | 1992 |
| KOP@2006-02-01 | KOP | 0.050% | 1.2% | 2496 |
| WVE@2015-11-11 | WVE | 0.049% | 1.2% | 631 |
| BZH@2004-01-02 | BZH | 0.047% | 1.2% | 2144 |
| TGI@2004-01-02 | TGI | -0.046% | -1.1% | 1489 |
| NAHC@2005-04-21 | HOLI | 0.045% | 1.1% | 2390 |
| LGIH@2013-11-07 | LGIH | 0.044% | 1.1% | 1486 |
| GCO@2004-01-02 | GCO | 0.044% | 1.1% | 2257 |
| CENX@2004-01-02 | CENX | 0.044% | 1.1% | 1532 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00163 | 281.1% | -0.4591% | -1.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00270 | 121.7% | -0.3279% | -0.8% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00119 | 229.0% | -0.2730% | -0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00184 | 145.0% | 0.2671% | 0.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00113 | 230.9% | -0.2604% | -0.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00256 | 99.8% | -0.2550% | -0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00131 | 193.5% | 0.2529% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00190 | 130.4% | 0.2480% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00195 | 119.6% | 0.2327% | 0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00186 | 109.7% | 0.2045% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.07 | -0.51 |

## Trials

Trials in this window, every evaluation counted: **2,634**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
