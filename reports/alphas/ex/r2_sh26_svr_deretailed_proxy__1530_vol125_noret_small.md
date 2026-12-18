# r2_sh26_svr_deretailed_proxy__1530_vol125_noret_small

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; __1530_vol125_noret in the less liquid half only (63-session dollar volume through t-1; gated).

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.81** |
| Sharpe, gross, unsmoothed | 1.81 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.77 / 1.77 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.07 / 2.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 21% / -5% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 2.32 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 70% |
| event IC (scored names only), mean / t-stat | 0.0083 / 5.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.46 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.68 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -1.36 |
| annual return, net of 5 bps | 0.33% |
| daily turnover | 8.0% |
| cost-model cost a year | 3.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.09% / 0.50% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.81 | 1.79 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.81 | 1.79 |
| residual Sharpe after momentum and reversal | 1.77 | 1.77 |
| Sharpe, gross, returns clipped at ±30% | 2.07 | 2.05 |
| rank IC x 100 | 0.18 | 0.28 |
| IC t-stat | 2.32 | 3.24 |
| P&L t-stat, gross, unsmoothed | 5.46 | 5.33 |
| Sharpe, gross, best-net half-life | 0.89 | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.81 | **1.77** | 0.01 | 0.04 | 0.00 |
| unsmoothed (h0) | 1.81 | 1.77 | 0.01 | 0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.05 | -0.05 | 0.02 | 0.02 | 0.02 | -0.02 | -0.20 | 0.01 | 0.03 | -0.05 | -0.01 | 0.02 | 0.00 | 0.01 | 0.07 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.68 | 1.81 | -12.65% | 17.29% | 137.2% |
| 2 | -1.97 | 1.22 | -4.33% | 6.78% | 53.8% |
| 5 | -1.05 | 0.94 | -2.15% | 3.80% | 30.2% |
| 10 | -0.56 | 0.86 | -1.07% | 2.48% | 19.6% |
| 20 | -0.22 | 0.83 | -0.40% | 1.67% | 13.3% |
| 40 | 0.06 | 0.87 | 0.11% | 1.19% | 9.5% |
| 60 | 0.19 | 0.89 | 0.33% | 1.01% | 8.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.02 | -0.07 | 0.07 | -0.04 | -0.14 | -0.13 | -0.02 | -0.12 | -0.04 | 0.08 | 0.07 | 0.11 | -0.06 | 0.00 | 0.02 | 0.03 | 0.02 | 0.13 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 4.26 | -3.73 | 4.26 | -3.73 | 1.85 | 0.99 |
| 2013 | 0.46 | 2.71 | -5.62 | 2.71 | -5.62 | 1.27 | 0.29 |
| 2014 | 0.24 | 1.99 | -5.80 | 1.99 | -5.80 | 3.44 | 2.56 |
| 2015 | 0.02 | 2.66 | -4.20 | 2.66 | -4.20 | 1.21 | 0.36 |
| 2016 | 0.15 | 3.10 | -3.73 | 3.10 | -3.73 | 0.43 | -0.36 |
| 2017 | 0.33 | 2.65 | -3.23 | 2.65 | -3.23 | 2.09 | 1.23 |
| 2018 | 0.02 | 1.28 | -5.33 | 1.28 | -5.33 | 1.07 | 0.31 |
| 2019 | 0.39 | 2.41 | -3.54 | 2.41 | -3.54 | 0.69 | 0.05 |
| 2020 | 0.37 | 0.09 | -4.84 | 0.09 | -4.84 | 0.18 | -0.26 |
| 2021 | -0.34 | -1.49 | -7.61 | -1.49 | -7.61 | -1.25 | -1.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.81

- Top 1% of name-days: 48% of the gross P&L (21% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 2.07 (return a year 5.21% against 4.88%).
- Against the market: long side 4.33% a year (Sharpe 1.77), short side 0.55% (Sharpe 0.21; positive = its names lagged the market); long share 89%. Raw: long 12.21%, short -7.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 1.91% | 0.83 | 0.64 |
| mid | 61% | 2.96% | 1.79 | 0.35 |
| high | 0% | 0.01% | 0.16 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGI@2004-01-02 | TGI | -0.122% | -2.5% | 1503 |
| GSM@2009-07-30 | GSM | 0.119% | 2.4% | 1742 |
| STRP@2013-08-01 |  | -0.119% | -2.4% | 458 |
| MGNX@2013-10-10 | MGNX | -0.112% | -2.3% | 1626 |
| FLXN@2014-02-12 |  | -0.097% | -2.0% | 1143 |
| AIR@2004-01-02 | AIR | -0.084% | -1.7% | 2513 |
| ANAB@2017-01-26 | ANAB | -0.084% | -1.7% | 840 |
| HNR@2004-01-02 | HNR | 0.083% | 1.7% | 311 |
| UNFI@2004-01-02 | UNFI | 0.083% | 1.7% | 1524 |
| IMGN@2004-01-02 | IMGN | 0.081% | 1.7% | 1453 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00900 | 151.2% | -1.3613% | -2.8% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00794 | 86.9% | 0.6895% | 1.4% |  |
| 2020-11-30 | MSTR@2004-01-02 | MSTR | 0.02408 | 26.4% | 0.6348% | 1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00367 | 170.8% | -0.6259% | -1.3% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00655 | 92.4% | -0.6051% | -1.2% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | -0.00985 | 58.7% | -0.5777% | -1.2% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00678 | 83.4% | -0.5654% | -1.2% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | 0.00643 | -78.8% | -0.5069% | -1.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00385 | 130.4% | -0.5024% | -1.0% |  |
| 2018-11-27 | GSM@2009-07-30 | GSM | -0.00771 | -62.3% | 0.4804% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.31 | 0.49 |

## Trials

Trials in this window, every evaluation counted: **66,173**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
