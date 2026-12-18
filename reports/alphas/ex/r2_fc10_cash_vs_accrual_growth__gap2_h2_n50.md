# r2_fc10_cash_vs_accrual_growth__gap2_h2_n50

__h2_n50 where the 10-Q came 2 or more business days after the release (names outside at 0): the catalogue's prediction at the event horizon.

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.79** |
| Sharpe, gross, unsmoothed | 1.79 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.79 / 1.79 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.83 / 1.83 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 12% / 14% / 5% |
| rank IC (1 session ahead), mean | 0.0049 |
| IC information ratio, annualised | 4.13 |
| IC t-stat (Newey-West, 10 lags) | 6.14 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0295 / 5.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 6.04 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.39 |
| Sharpe, net, traded one session later | -1.46 |
| Sharpe, net of the cost model ($100M) | -4.15 |
| annual return, net of 5 bps | -0.23% |
| daily turnover | 16.4% |
| cost-model cost a year | 12.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.76% / 0.14% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 21% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.12.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.79 | 1.48 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.79 | 1.48 |
| residual Sharpe after momentum and reversal | 1.79 | 1.49 |
| Sharpe, gross, returns clipped at ±30% | 1.83 | 1.52 |
| rank IC x 100 | 0.49 | 0.52 |
| IC t-stat | 6.14 | 6.92 |
| P&L t-stat, gross, unsmoothed | 6.04 | 4.73 |
| Sharpe, gross, best-net half-life | 1.32 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.13 |
| best-net half-life | 2 | 60 |
| style R² | 0.01 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.79 | **1.79** | 0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 1.79 | 1.79 | 0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.02 | 0.01 | 0.03 | -0.02 | 0.02 | 0.05 | -0.01 | 0.01 | 0.03 | -0.02 | -0.06 | -0.01 | -0.06 | 0.02 | 0.01 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.39 | 1.79 | -0.62% | 3.48% | 27.6% |
| 2 | -0.16 | 1.32 | -0.23% | 2.06% | 16.4% |
| 5 | -0.28 | 1.09 | -0.37% | 1.76% | 14.0% |
| 10 | -0.17 | 1.07 | -0.25% | 1.68% | 13.4% |
| 20 | -0.28 | 0.73 | -0.44% | 1.38% | 10.9% |
| 40 | -0.26 | 0.20 | -0.38% | 0.41% | 3.3% |
| 60 | -0.24 | 0.19 | -0.36% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.49 | 0.24 | 0.15 | 0.13 | 0.18 | 0.17 | 0.09 | -0.00 | -0.05 | 0.19 | 0.02 | -0.07 | 0.05 | 0.04 | 0.04 | 0.11 | 0.02 | 0.02 | 0.06 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 2.45 | -0.57 | 2.45 | -0.57 | 1.95 | 0.14 |
| 2013 | 0.30 | 1.14 | -1.41 | 1.14 | -1.41 | 0.88 | -1.16 |
| 2014 | 0.29 | 1.93 | -0.41 | 1.93 | -0.41 | 1.23 | -0.42 |
| 2015 | 0.67 | 2.63 | 0.04 | 2.63 | 0.04 | 2.33 | 1.12 |
| 2016 | 0.83 | 2.81 | 0.14 | 2.81 | 0.14 | 2.60 | 0.45 |
| 2017 | 0.84 | 2.39 | 0.40 | 2.39 | 0.40 | 3.18 | 1.65 |
| 2018 | 0.75 | 1.95 | -0.39 | 1.95 | -0.39 | 0.91 | -0.94 |
| 2019 | 0.74 | 1.61 | -0.85 | 1.61 | -0.85 | 1.83 | 0.13 |
| 2020 | 0.03 | 0.91 | -0.69 | 0.91 | -0.69 | -1.02 | -2.11 |
| 2021 | 0.11 | 1.28 | -0.28 | 1.28 | -0.28 | 1.04 | -0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.79

- Top 1% of name-days: 12% of the gross P&L (14% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.83 (return a year 2.96% against 2.92%).
- Against the market: long side 2.04% a year (Sharpe 1.22), short side 0.87% (Sharpe 0.54; positive = its names lagged the market); long share 70%. Raw: long 2.80%, short 0.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.74% | 0.69 | 0.06 |
| mid | 46% | 1.34% | 1.14 | 0.06 |
| high | 29% | 0.83% | 0.80 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LAZ@2005-05-05 | LAZ | -0.128% | -4.4% | 62 |
| ONB@2004-01-02 | ONB | 0.114% | 3.9% | 75 |
| LPLA@2010-11-18 | LPLA | 0.088% | 3.0% | 43 |
| VNDA@2006-04-12 | VNDA | -0.086% | -3.0% | 17 |
| ONE@2010-06-17 | ONE | 0.079% | 2.7% | 6 |
| UAG@2004-01-02 | PAG | 0.074% | 2.5% | 53 |
| BMRN@2004-01-02 | BMRN | -0.073% | -2.5% | 46 |
| UNM@2004-01-02 | UNM | -0.073% | -2.5% | 20 |
| CSL@2004-01-02 | CSL | 0.073% | 2.5% | 8 |
| LECO@2004-01-02 | LECO | 0.071% | 2.4% | 42 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-04-29 | ORB@2004-01-02 | ORB | 0.06017 | 16.5% | 0.9942% | 3.4% |  |
| 2020-05-01 | ONB@2004-01-02 | ONB | -0.16375 | -4.7% | 0.7685% | 2.6% |  |
| 2020-05-01 | CMA@2004-01-02 | CMA | 0.13064 | -5.8% | -0.7607% | -2.6% |  |
| 2014-05-15 | ONE@2010-06-17 | ONE | -0.02822 | -24.9% | 0.7013% | 2.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00722 | 95.9% | -0.6931% | -2.4% |  |
| 2020-10-27 | CSL@2004-01-02 | CSL | -0.17803 | -3.2% | 0.5781% | 2.0% |  |
| 2012-05-04 | FWLT@2005-06-03 | FWLT | -0.09931 | -5.1% | 0.5068% | 1.7% |  |
| 2019-08-01 | LAZ@2005-05-05 | LAZ | 0.09578 | -5.2% | -0.4949% | -1.7% |  |
| 2019-02-13 | ENTA@2013-03-21 | ENTA | 0.07873 | 6.1% | 0.4824% | 1.7% |  |
| 2015-10-28 | FTI@2004-01-02 | FTI | 0.08750 | 5.3% | 0.4623% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.56 | 0.42 | 0.49 |

## Trials

Trials in this window, every evaluation counted: **50,388**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
