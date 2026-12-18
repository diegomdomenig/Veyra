# r2_fq49_owner_earnings_yield__xval

Rank of the main score less its fit on the ranks of EBIT / EV, E/P and book-to-price within industry: owner earnings beyond the plain value yields.

Family FU-Q, catalogue idea FQ49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.72 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.55 / 0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 0% / 12% / 5% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 1.06 |
| IC t-stat (Newey-West, 10 lags) | 3.06 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 3.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.46 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | 0.36% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.73% / 0.39% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 69% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.44 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.50 | 0.44 |
| residual Sharpe after momentum and reversal | 0.72 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.51 |
| rank IC x 100 | 0.36 | 0.51 |
| IC t-stat | 3.06 | 3.72 |
| P&L t-stat, gross, unsmoothed | 1.46 | 1.26 |
| Sharpe, gross, best-net half-life | 0.50 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.17 |
| best-net half-life | 0 | 0 |
| style R² | 0.55 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.50 | **0.72** | -0.18 | -0.02 | 0.14 |
| unsmoothed (h0) | 0.50 | 0.72 | -0.18 | -0.02 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.00 | -0.36 | -0.02 | 0.04 | -0.15 | -0.37 | 0.02 | -0.50 | 0.14 | 0.35 | 0.33 | 0.55 | 0.40 | -0.31 | 0.55 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.16 | 0.50 | 0.36% | 0.51% | 4.0% |
| 2 | 0.08 | 0.35 | 0.17% | 0.36% | 2.9% |
| 5 | 0.00 | 0.27 | 0.01% | 0.33% | 2.6% |
| 10 | -0.04 | 0.21 | -0.09% | 0.31% | 2.5% |
| 20 | -0.08 | 0.16 | -0.18% | 0.30% | 2.3% |
| 40 | -0.16 | 0.08 | -0.35% | 0.28% | 2.2% |
| 60 | -0.18 | 0.06 | -0.40% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.31 | 0.28 | 0.26 | 0.25 | 0.23 | 0.22 | 0.21 | 0.20 | 0.20 | 0.20 | 0.20 | 0.20 | 0.20 | 0.20 | 0.19 | 0.18 | 0.18 | 0.17 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.44 | 1.08 | 0.49 | 1.08 | 0.49 | 1.08 | 0.49 |
| 2013 | 0.91 | 2.82 | 2.24 | 2.82 | 2.24 | 2.82 | 2.24 |
| 2014 | 0.92 | 1.41 | 0.92 | 1.41 | 0.92 | 1.41 | 0.92 |
| 2015 | 0.06 | 0.02 | -0.35 | 0.02 | -0.35 | 0.02 | -0.35 |
| 2016 | 1.05 | 2.91 | 2.55 | 2.91 | 2.55 | 2.91 | 2.55 |
| 2017 | 0.23 | -0.97 | -1.39 | -0.97 | -1.39 | -0.97 | -1.39 |
| 2018 | 0.32 | 0.40 | 0.02 | 0.40 | 0.02 | 0.40 | 0.02 |
| 2019 | -0.59 | -1.65 | -2.04 | -1.65 | -2.04 | -1.65 | -2.04 |
| 2020 | -0.89 | -1.47 | -1.72 | -1.47 | -1.72 | -1.47 | -1.72 |
| 2021 | 1.14 | 2.28 | 2.03 | 2.28 | 2.03 | 2.28 | 2.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.50

- Top 1% of name-days: 0% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.20% against 1.12%).
- Against the market: long side 0.73% a year (Sharpe 0.50), short side 0.39% (Sharpe 0.26; positive = its names lagged the market); long share 65%. Raw: long 8.62%, short -7.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.52% | 0.46 | 0.37 |
| mid | 16% | 0.18% | 0.16 | 0.32 |
| high | 38% | 0.42% | 0.50 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOOT@2014-10-30 | BOOT | -0.062% | -5.5% | 1471 |
| MNK@2013-07-01 | MNK | -0.053% | -4.7% | 1302 |
| SGMS@2004-01-02 | SGMS | 0.050% | 4.5% | 2100 |
| MOV@2004-01-02 | MOV | 0.048% | 4.2% | 2454 |
| AVII@2004-01-02 | SRPT | -0.045% | -4.0% | 2327 |
| KNDI@2008-03-18 | KNDI | 0.042% | 3.7% | 1007 |
| ABFS@2004-01-02 | ARCB | 0.041% | 3.7% | 2517 |
| ESV@2004-01-02 |  | 0.041% | 3.6% | 1658 |
| AMD@2004-01-02 | AMD | -0.041% | -3.6% | 1532 |
| HEES@2006-01-31 | HEES | 0.040% | 3.6% | 2412 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00090 | 230.9% | -0.2075% | -1.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00229 | 87.7% | 0.2011% | 1.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00174 | 112.4% | -0.1955% | -1.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00140 | 124.5% | -0.1748% | -1.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00092 | 171.6% | -0.1574% | -1.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00090 | 168.1% | -0.1512% | -1.4% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00182 | 83.0% | 0.1507% | 1.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00127 | 114.4% | 0.1450% | 1.3% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00167 | 86.9% | -0.1449% | -1.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00071 | 199.7% | -0.1421% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.46 | 0.31 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **58,816**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
