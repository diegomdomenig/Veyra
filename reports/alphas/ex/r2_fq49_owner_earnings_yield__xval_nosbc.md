# r2_fq49_owner_earnings_yield__xval_nosbc

Rank of the yield without the stock-pay charge (__nosbc) less its fit on the ranks of EBIT / EV, E/P and book-to-price within industry.

Family FU-Q, catalogue idea FQ49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.89 / 0.89 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.73 / 0.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -10% / 12% / -2% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 1.12 |
| IC t-stat (Newey-West, 10 lags) | 3.19 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 3.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.88 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.16 |
| annual return, net of 5 bps | 0.66% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.90% / 0.52% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 69% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.56 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.65 | 0.56 |
| residual Sharpe after momentum and reversal | 0.89 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.64 |
| rank IC x 100 | 0.36 | 0.46 |
| IC t-stat | 3.19 | 3.57 |
| P&L t-stat, gross, unsmoothed | 1.88 | 1.61 |
| Sharpe, gross, best-net half-life | 0.65 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.28 |
| best-net half-life | 0 | 0 |
| style R² | 0.51 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.65 | **0.89** | -0.18 | -0.01 | 0.15 |
| unsmoothed (h0) | 0.65 | 0.89 | -0.18 | -0.01 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.02 | -0.36 | -0.01 | 0.06 | -0.11 | -0.39 | 0.02 | -0.49 | 0.13 | 0.31 | 0.29 | 0.54 | 0.36 | -0.28 | 0.51 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.30 | 0.65 | 0.66% | 0.51% | 4.1% |
| 2 | 0.21 | 0.49 | 0.45% | 0.36% | 2.9% |
| 5 | 0.14 | 0.41 | 0.30% | 0.33% | 2.6% |
| 10 | 0.10 | 0.36 | 0.21% | 0.31% | 2.5% |
| 20 | 0.06 | 0.31 | 0.13% | 0.29% | 2.3% |
| 40 | -0.00 | 0.25 | -0.00% | 0.28% | 2.2% |
| 60 | -0.02 | 0.23 | -0.04% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.31 | 0.28 | 0.26 | 0.25 | 0.24 | 0.22 | 0.22 | 0.20 | 0.20 | 0.20 | 0.20 | 0.20 | 0.20 | 0.20 | 0.20 | 0.19 | 0.18 | 0.18 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 0.83 | 0.26 | 0.83 | 0.26 | 0.83 | 0.26 |
| 2013 | 0.82 | 2.86 | 2.28 | 2.86 | 2.28 | 2.86 | 2.28 |
| 2014 | 1.13 | 2.11 | 1.62 | 2.11 | 1.62 | 2.11 | 1.62 |
| 2015 | 0.15 | 0.41 | 0.02 | 0.41 | 0.02 | 0.41 | 0.02 |
| 2016 | 1.04 | 3.23 | 2.84 | 3.23 | 2.84 | 3.23 | 2.84 |
| 2017 | 0.28 | -0.80 | -1.25 | -0.80 | -1.25 | -0.80 | -1.25 |
| 2018 | 0.41 | 0.71 | 0.33 | 0.71 | 0.33 | 0.71 | 0.33 |
| 2019 | -0.70 | -1.82 | -2.20 | -1.82 | -2.20 | -1.82 | -2.20 |
| 2020 | -0.88 | -1.37 | -1.63 | -1.37 | -1.63 | -1.37 | -1.63 |
| 2021 | 1.09 | 2.34 | 2.09 | 2.34 | 2.09 | 2.34 | 2.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.65

- Top 1% of name-days: -10% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 1.53% against 1.42%).
- Against the market: long side 0.90% a year (Sharpe 0.65), short side 0.52% (Sharpe 0.34; positive = its names lagged the market); long share 64%. Raw: long 8.78%, short -7.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.56% | 0.52 | 0.36 |
| mid | 23% | 0.33% | 0.30 | 0.32 |
| high | 37% | 0.53% | 0.61 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOOT@2014-10-30 | BOOT | -0.059% | -4.1% | 1471 |
| MNK@2013-07-01 | MNK | -0.052% | -3.7% | 1302 |
| AVII@2004-01-02 | SRPT | -0.049% | -3.5% | 2327 |
| MOV@2004-01-02 | MOV | 0.046% | 3.2% | 2454 |
| AMD@2004-01-02 | AMD | -0.045% | -3.2% | 1532 |
| SGMS@2004-01-02 | SGMS | 0.044% | 3.1% | 2100 |
| ESV@2004-01-02 |  | 0.044% | 3.1% | 1658 |
| EXAS@2004-01-02 | EXAS | -0.043% | -3.0% | 2468 |
| ABFS@2004-01-02 | ARCB | 0.042% | 3.0% | 2517 |
| FTNT@2009-11-18 | FTNT | 0.042% | 2.9% | 2456 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00100 | 230.9% | -0.2306% | -1.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00176 | 112.4% | -0.1984% | -1.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00115 | 168.1% | -0.1940% | -1.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00221 | 87.7% | 0.1939% | 1.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00147 | 124.5% | -0.1829% | -1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00099 | 171.6% | -0.1696% | -1.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00082 | 199.7% | -0.1641% | -1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00078 | 193.5% | -0.1502% | -1.1% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00170 | 86.9% | -0.1479% | -1.0% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00170 | 83.0% | 0.1408% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.31 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **59,712**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
