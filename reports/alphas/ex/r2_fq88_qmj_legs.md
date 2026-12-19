# r2_fq88_qmj_legs

Quality minus junk: PROF + SAFE + PAY, each leg the z of the mean z-scored rank of its components (profitability ratios; -debt / assets, -O-score, -earnings volatility; -equity issued / market cap, net payout yield, 3-year net payout / gross profit); ex-financials (variant a).

Family FU-Q, catalogue idea FQ88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.75 / 0.75 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.64 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -68% / 12% / 25% |
| rank IC (1 session ahead), mean | 0.0060 |
| IC information ratio, annualised | 1.91 |
| IC t-stat (Newey-West, 10 lags) | 5.29 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0060 / 5.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.44 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.51% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.91% / 0.25% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.59.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.03 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.55 | 0.03 |
| residual Sharpe after momentum and reversal | 0.75 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.14 |
| rank IC x 100 | 0.60 | 0.95 |
| IC t-stat | 5.29 | 4.63 |
| P&L t-stat, gross, unsmoothed | 1.44 | 0.09 |
| Sharpe, gross, best-net half-life | 0.55 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | -0.10 |
| best-net half-life | 0 | 0 |
| style R² | 0.48 | 0.84 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.55 | **0.75** | -0.12 | -0.05 | 0.07 |
| unsmoothed (h0) | 0.55 | 0.75 | -0.12 | -0.05 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.09 | -0.40 | 0.04 | 0.07 | -0.29 | -0.26 | 0.11 | -0.22 | 0.16 | 0.28 | 0.13 | 0.54 | -0.02 | -0.27 | 0.48 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.24 | 0.55 | 0.51% | 0.40% | 3.2% |
| 2 | 0.20 | 0.47 | 0.42% | 0.32% | 2.5% |
| 5 | 0.16 | 0.42 | 0.34% | 0.29% | 2.3% |
| 10 | 0.14 | 0.39 | 0.30% | 0.28% | 2.2% |
| 20 | 0.13 | 0.37 | 0.26% | 0.27% | 2.1% |
| 40 | 0.11 | 0.36 | 0.22% | 0.26% | 2.1% |
| 60 | 0.11 | 0.36 | 0.23% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.60 | 0.57 | 0.55 | 0.54 | 0.54 | 0.53 | 0.53 | 0.52 | 0.51 | 0.50 | 0.50 | 0.50 | 0.49 | 0.49 | 0.49 | 0.50 | 0.50 | 0.50 | 0.49 | 0.49 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | -1.28 | -1.71 | -1.28 | -1.71 | -1.28 | -1.71 |
| 2013 | 0.11 | -1.84 | -2.31 | -1.84 | -2.31 | -1.84 | -2.31 |
| 2014 | 0.86 | 0.66 | 0.28 | 0.66 | 0.28 | 0.66 | 0.28 |
| 2015 | 0.56 | 1.00 | 0.67 | 1.00 | 0.67 | 1.00 | 0.67 |
| 2016 | 0.91 | 2.57 | 2.25 | 2.57 | 2.25 | 2.57 | 2.25 |
| 2017 | 0.58 | -0.43 | -0.83 | -0.43 | -0.83 | -0.43 | -0.83 |
| 2018 | 1.12 | 2.37 | 2.01 | 2.37 | 2.01 | 2.37 | 2.01 |
| 2019 | -0.20 | -1.25 | -1.62 | -1.25 | -1.62 | -1.25 | -1.62 |
| 2020 | -0.21 | -0.57 | -0.79 | -0.57 | -0.79 | -0.57 | -0.79 |
| 2021 | 1.75 | 2.92 | 2.67 | 2.92 | 2.67 | 2.92 | 2.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.55

- Top 1% of name-days: -68% of the gross P&L (12% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 1.33% against 1.16%).
- Against the market: long side 0.91% a year (Sharpe 0.72), short side 0.25% (Sharpe 0.16; positive = its names lagged the market); long share 78%. Raw: long 8.79%, short -7.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 100% | 1.16% | 1.17 | 0.31 |
| mid | -5% | -0.06% | -0.05 | 0.34 |
| high | 5% | 0.06% | 0.07 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.092% | -7.9% | 2478 |
| MED@2004-01-02 | MED | 0.068% | 5.8% | 2465 |
| TWP@2004-01-02 | TREX | 0.061% | 5.3% | 2471 |
| AMBA@2012-10-10 | AMBA | 0.054% | 4.6% | 2078 |
| DXCM@2005-04-14 | DXCM | -0.051% | -4.4% | 2479 |
| USNA@2004-01-02 | USNA | 0.050% | 4.3% | 2466 |
| MANH@2004-01-02 | MANH | 0.050% | 4.3% | 2480 |
| HEES@2006-01-31 | HEES | 0.049% | 4.2% | 2307 |
| NVDA@2004-01-02 | NVDA | 0.049% | 4.2% | 2517 |
| SWKS@2004-01-02 | SWKS | 0.046% | 4.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00084 | 281.1% | -0.2368% | -2.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00104 | 199.7% | -0.2077% | -1.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00109 | 168.1% | -0.1827% | -1.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00144 | 114.4% | -0.1644% | -1.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00092 | 171.6% | -0.1572% | -1.4% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00200 | 76.6% | 0.1530% | 1.3% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00193 | 71.9% | 0.1386% | 1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00042 | 295.4% | -0.1246% | -1.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00125 | 97.6% | -0.1221% | -1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00052 | 230.9% | -0.1198% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.81 | 0.48 | 0.55 |

## Trials

Trials in this window, every evaluation counted: **85,346**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
