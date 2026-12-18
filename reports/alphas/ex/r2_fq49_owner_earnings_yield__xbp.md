# r2_fq49_owner_earnings_yield__xbp

Rank of the main score less its fit on the rank of book-to-price within industry (__ctrl_bp_ind).

Family FU-Q, catalogue idea FQ49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.17** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.33 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.23 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -147% / 12% / 23% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 0.82 |
| IC t-stat (Newey-West, 10 lags) | 2.40 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 2.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.49 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | -0.23% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / 0.05% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.17 | 0.14 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.17 | 0.14 |
| residual Sharpe after momentum and reversal | 0.33 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.23 | 0.23 |
| rank IC x 100 | 0.39 | 0.61 |
| IC t-stat | 2.40 | 3.20 |
| P&L t-stat, gross, unsmoothed | 0.49 | 0.41 |
| Sharpe, gross, best-net half-life | 0.17 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | -0.04 |
| best-net half-life | 0 | 0 |
| style R² | 0.70 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.17 | **0.33** | -0.32 | 0.05 | 0.21 |
| unsmoothed (h0) | 0.17 | 0.33 | -0.32 | 0.05 | 0.21 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.05 | -0.43 | -0.02 | 0.05 | -0.14 | -0.44 | -0.05 | -0.46 | 0.12 | 0.40 | 0.37 | 0.67 | 0.43 | -0.34 | 0.70 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.07 | 0.17 | -0.23% | 0.49% | 3.9% |
| 2 | -0.15 | 0.04 | -0.47% | 0.36% | 2.8% |
| 5 | -0.22 | -0.03 | -0.67% | 0.32% | 2.6% |
| 10 | -0.26 | -0.08 | -0.81% | 0.31% | 2.4% |
| 20 | -0.30 | -0.12 | -0.92% | 0.29% | 2.3% |
| 40 | -0.33 | -0.16 | -1.03% | 0.29% | 2.3% |
| 60 | -0.33 | -0.16 | -1.03% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.34 | 0.30 | 0.28 | 0.27 | 0.26 | 0.25 | 0.24 | 0.22 | 0.22 | 0.23 | 0.22 | 0.21 | 0.21 | 0.21 | 0.19 | 0.18 | 0.18 | 0.17 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.54 | 1.01 | 0.47 | 1.01 | 0.47 | 1.01 | 0.47 |
| 2013 | 1.19 | 2.41 | 1.92 | 2.41 | 1.92 | 2.41 | 1.92 |
| 2014 | 1.00 | 0.59 | 0.21 | 0.59 | 0.21 | 0.59 | 0.21 |
| 2015 | 0.20 | 0.08 | -0.19 | 0.08 | -0.19 | 0.08 | -0.19 |
| 2016 | 1.34 | 2.79 | 2.50 | 2.79 | 2.50 | 2.79 | 2.50 |
| 2017 | 0.11 | -1.45 | -1.75 | -1.45 | -1.75 | -1.45 | -1.75 |
| 2018 | -0.11 | -0.51 | -0.78 | -0.51 | -0.78 | -0.51 | -0.78 |
| 2019 | -0.54 | -1.02 | -1.26 | -1.02 | -1.26 | -1.02 | -1.26 |
| 2020 | -1.41 | -1.74 | -1.89 | -1.74 | -1.89 | -1.74 | -1.89 |
| 2021 | 1.58 | 2.17 | 2.00 | 2.17 | 2.00 | 2.17 | 2.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.17

- Top 1% of name-days: -147% of the gross P&L (12% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.69% against 0.52%).
- Against the market: long side 0.47% a year (Sharpe 0.24), short side 0.05% (Sharpe 0.03; positive = its names lagged the market); long share 90%. Raw: long 8.35%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 110% | 0.57% | 0.43 | 0.35 |
| mid | -34% | -0.17% | -0.12 | 0.32 |
| high | 24% | 0.12% | 0.11 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | 0.071% | 13.8% | 2517 |
| HEES@2006-01-31 | HEES | 0.061% | 11.8% | 2412 |
| TSLA@2010-06-29 | TSLA | -0.058% | -11.3% | 2478 |
| AVII@2004-01-02 | SRPT | -0.050% | -9.6% | 2327 |
| MOV@2004-01-02 | MOV | 0.048% | 9.3% | 2454 |
| USNA@2004-01-02 | USNA | 0.046% | 8.9% | 2466 |
| MNK@2013-07-01 | MNK | -0.044% | -8.4% | 1302 |
| SGMS@2004-01-02 | SGMS | 0.043% | 8.4% | 2517 |
| X@2004-01-02 | X | -0.042% | -8.0% | 2517 |
| DO@2004-01-02 | DO | 0.041% | 8.0% | 2034 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00098 | 230.9% | -0.2270% | -4.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00230 | 87.7% | 0.2018% | 3.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00118 | 168.1% | -0.1977% | -3.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00148 | 124.5% | -0.1845% | -3.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00101 | 171.6% | -0.1737% | -3.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00086 | 193.5% | -0.1673% | -3.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00144 | 112.4% | -0.1613% | -3.1% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00182 | 86.9% | -0.1585% | -3.1% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00139 | 108.3% | 0.1502% | 2.9% |  |
| 2020-03-17 | LE@2014-04-07 | LE | -0.00242 | 60.2% | -0.1457% | -2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.68 | 0.25 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **58,760**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
