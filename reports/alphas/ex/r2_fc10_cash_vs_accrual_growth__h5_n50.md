# r2_fc10_cash_vs_accrual_growth__h5_n50

The main score held 5 sessions from the 10-Q, on sessions where at least 50 names have one (no position otherwise).

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.48** |
| Sharpe, gross, unsmoothed | 1.48 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.39 / 1.39 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.60 / 1.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 40% / 23% / 7% |
| rank IC (1 session ahead), mean | 0.0183 |
| IC information ratio, annualised | 3.33 |
| IC t-stat (Newey-West, 10 lags) | 6.85 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0184 / 6.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.83 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | 0.39% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.06% / 0.04% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 6% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.48 | 1.45 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.48 | 1.45 |
| residual Sharpe after momentum and reversal | 1.39 | 1.42 |
| Sharpe, gross, returns clipped at ±30% | 1.60 | 1.56 |
| rank IC x 100 | 1.83 | 1.85 |
| IC t-stat | 6.85 | 6.51 |
| P&L t-stat, gross, unsmoothed | 4.83 | 4.49 |
| Sharpe, gross, best-net half-life | 0.67 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.03 |
| best-net half-life | 40 | 40 |
| style R² | 0.06 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.48 | **1.39** | 0.04 | 0.07 | 0.01 |
| unsmoothed (h0) | 1.48 | 1.39 | 0.04 | 0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.02 | 0.01 | -0.01 | -0.02 | -0.09 | 0.17 | -0.02 | 0.07 | 0.01 | -0.04 | -0.06 | -0.03 | -0.09 | 0.11 | 0.06 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 1.48 | -0.28% | 4.32% | 34.3% |
| 2 | -0.20 | 1.18 | -0.55% | 3.68% | 29.2% |
| 5 | -0.24 | 1.18 | -0.59% | 3.38% | 26.8% |
| 10 | -0.66 | 0.68 | -1.51% | 2.86% | 22.7% |
| 20 | -0.81 | 0.32 | -1.55% | 1.91% | 15.2% |
| 40 | 0.24 | 0.67 | 0.39% | 0.46% | 3.7% |
| 60 | 0.05 | 0.45 | 0.09% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.83 | 1.15 | 0.78 | 0.66 | 0.54 | 0.73 | 0.45 | 0.32 | 0.47 | 0.27 | 0.23 | 0.03 | 0.25 | -0.22 | -0.03 | -0.31 | -0.30 | 0.04 | -0.07 | 0.52 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.96 | 1.31 | -1.30 | 1.31 | -1.30 | 1.91 | 1.38 |
| 2013 | 2.27 | 2.06 | -0.57 | 2.06 | -0.57 | 0.81 | 0.20 |
| 2014 | 1.80 | 2.10 | -0.19 | 2.10 | -0.19 | -0.10 | -0.62 |
| 2015 | 2.54 | 2.72 | 0.68 | 2.72 | 0.68 | 2.07 | 1.52 |
| 2016 | 2.69 | 3.46 | 1.58 | 3.46 | 1.58 | 1.15 | 0.68 |
| 2017 | 3.99 | 3.21 | 1.27 | 3.21 | 1.27 | 0.94 | 0.52 |
| 2018 | 2.37 | 1.88 | 0.34 | 1.88 | 0.34 | 1.21 | 0.78 |
| 2019 | 0.37 | 0.14 | -1.95 | 0.14 | -1.95 | 1.12 | 0.67 |
| 2020 | 0.03 | 0.69 | -0.18 | 0.69 | -0.18 | -2.04 | -2.40 |
| 2021 | 0.47 | 0.10 | -1.32 | 0.10 | -1.32 | 1.13 | 0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.48

- Top 1% of name-days: 40% of the gross P&L (23% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.60 (return a year 4.31% against 4.15%).
- Against the market: long side 3.03% a year (Sharpe 1.30), short side 1.12% (Sharpe 0.49; positive = its names lagged the market); long share 73%. Raw: long 4.04%, short 0.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 2.27% | 1.25 | 0.13 |
| mid | 25% | 1.03% | 0.57 | 0.13 |
| high | 21% | 0.86% | 0.55 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LE@2014-04-07 | LE | -0.191% | -4.6% | 79 |
| DOMO@2018-06-29 | DOMO | 0.168% | 4.0% | 14 |
| CTRN@2005-05-18 | CTRN | 0.160% | 3.9% | 87 |
| VSLR@2014-10-01 | VSLR | 0.147% | 3.5% | 10 |
| AVM@2004-01-02 |  | -0.144% | -3.5% | 159 |
| COHU@2004-01-02 | COHU | 0.137% | 3.3% | 58 |
| PLCE@2004-01-02 | PLCE | -0.136% | -3.3% | 102 |
| NAV@2004-01-02 | NAV | 0.132% | 3.2% | 97 |
| KMRT@2004-01-02 | SHLD | 0.131% | 3.2% | 40 |
| UNFI@2004-01-02 | UNFI | -0.131% | -3.2% | 16 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.04039 | 46.8% | -1.8915% | -4.6% |  |
| 2020-03-16 | REGI@2012-01-19 | REGI | -0.05465 | -26.6% | 1.4535% | 3.5% |  |
| 2020-03-16 | AXSM@2015-11-19 | AXSM | 0.04620 | -29.9% | -1.3806% | -3.3% |  |
| 2020-03-18 | LORL@2005-12-08 | LORL | -0.04350 | -26.2% | 1.1398% | 2.7% |  |
| 2020-03-16 | COHU@2004-01-02 | COHU | -0.05749 | -19.7% | 1.1303% | 2.7% |  |
| 2021-06-02 | PETS@2004-01-23 | PETS | -0.01895 | 58.4% | -1.1066% | -2.7% |  |
| 2018-03-20 | ARNA@2004-01-02 | ARNA | 0.03800 | 28.7% | 1.0899% | 2.6% |  |
| 2020-12-14 | DOMO@2018-06-29 | DOMO | 0.04798 | 20.8% | 0.9998% | 2.4% |  |
| 2020-03-16 | FLXN@2014-02-12 | FLXN | -0.02643 | -32.2% | 0.8519% | 2.1% |  |
| 2020-03-13 | CCRN@2004-01-02 | CCRN | -0.03551 | 22.7% | -0.8062% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 2.74 | 0.84 | 1.33 |

## Trials

Trials in this window, every evaluation counted: **49,352**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
