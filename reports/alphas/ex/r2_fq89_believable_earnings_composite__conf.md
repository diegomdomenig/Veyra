# r2_fq89_believable_earnings_composite__conf

Confirmation only (variant c): mean within-industry rank of cash backing, tax-backed earnings and -stock-pay burden, at least 2 present (no profitability level).

Family FU-Q, catalogue idea FQ89; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.22** |
| Sharpe, gross, unsmoothed | -0.22 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.01 / -0.01 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.25 / -0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -72% / 12% / 13% |
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.65 |
| IC t-stat (Newey-West, 10 lags) | -2.00 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0019 / -1.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.68 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.53 |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | -1.05% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.02% / -0.49% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.22 | -0.10 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.22 | -0.10 |
| residual Sharpe after momentum and reversal | -0.01 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | -0.25 | -0.09 |
| rank IC x 100 | -0.19 | -0.08 |
| IC t-stat | -2.00 | -0.75 |
| P&L t-stat, gross, unsmoothed | -0.68 | -0.31 |
| Sharpe, gross, best-net half-life | -0.25 | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.52 | -0.34 |
| best-net half-life | 5 | 5 |
| style R² | 0.58 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.22 | **-0.01** | -0.20 | -0.03 | 0.20 |
| unsmoothed (h0) | -0.22 | -0.01 | -0.20 | -0.03 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.05 | -0.37 | -0.07 | 0.05 | -0.16 | -0.43 | 0.06 | -0.52 | 0.07 | 0.38 | 0.36 | 0.40 | 0.49 | -0.38 | 0.58 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.53 | -0.22 | -1.07% | 0.37% | 2.9% |
| 2 | -0.53 | -0.26 | -1.07% | 0.31% | 2.4% |
| 5 | -0.52 | -0.25 | -1.05% | 0.29% | 2.3% |
| 10 | -0.53 | -0.27 | -1.06% | 0.28% | 2.2% |
| 20 | -0.55 | -0.30 | -1.11% | 0.27% | 2.1% |
| 40 | -0.57 | -0.32 | -1.14% | 0.26% | 2.1% |
| 60 | -0.59 | -0.34 | -1.17% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | -0.20 | -0.21 | -0.21 | -0.21 | -0.21 | -0.20 | -0.20 | -0.20 | -0.20 | -0.20 | -0.19 | -0.19 | -0.19 | -0.19 | -0.18 | -0.19 | -0.19 | -0.19 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 0.57 | 0.05 | 0.57 | 0.05 | 0.48 | 0.03 |
| 2013 | 0.25 | 0.97 | 0.48 | 0.97 | 0.48 | 0.80 | 0.38 |
| 2014 | 0.21 | 0.48 | 0.02 | 0.48 | 0.02 | 0.48 | 0.08 |
| 2015 | -0.35 | -1.63 | -2.04 | -1.63 | -2.04 | -1.69 | -2.06 |
| 2016 | 0.07 | 1.14 | 0.79 | 1.14 | 0.79 | 1.02 | 0.71 |
| 2017 | -0.40 | -1.15 | -1.47 | -1.15 | -1.47 | -1.21 | -1.50 |
| 2018 | -0.21 | -0.37 | -0.74 | -0.37 | -0.74 | -0.34 | -0.67 |
| 2019 | -0.56 | -1.22 | -1.57 | -1.22 | -1.57 | -1.25 | -1.55 |
| 2020 | -1.27 | -2.26 | -2.48 | -2.26 | -2.48 | -2.21 | -2.41 |
| 2021 | 0.37 | 1.67 | 1.47 | 1.67 | 1.47 | 1.68 | 1.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.22

- Top 1% of name-days: -72% of the gross P&L (12% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe -0.25 (return a year -0.50% against -0.45%).
- Against the market: long side 0.01% a year (Sharpe 0.00), short side -0.46% (Sharpe -0.34; positive = its names lagged the market); long share -1%. Raw: long 7.87%, short -8.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -76% | 0.34% | 0.39 | 0.31 |
| mid | 53% | -0.24% | -0.25 | 0.33 |
| high | 122% | -0.55% | -0.54 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.078% | -17.2% | 2285 |
| TSLA@2010-06-29 | TSLA | -0.063% | 13.9% | 2426 |
| STRP@2013-08-01 |  | 0.055% | -12.2% | 565 |
| CD@2004-01-02 | CAR | 0.055% | -12.1% | 2505 |
| EXAS@2004-01-02 | EXAS | -0.052% | 11.5% | 2428 |
| SGMS@2004-01-02 | SGMS | 0.049% | -10.8% | 2358 |
| NVDA@2004-01-02 | NVDA | -0.047% | 10.3% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.046% | 10.3% | 1471 |
| MPWR@2004-11-19 | MPWR | -0.045% | 9.9% | 2468 |
| CVNA@2017-04-28 | CVNA | -0.041% | 9.1% | 903 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00123 | 172.2% | -0.2119% | 4.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00136 | 151.2% | 0.2055% | -4.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00086 | 230.9% | -0.1995% | 4.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00141 | 134.8% | 0.1898% | -4.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00107 | 170.8% | -0.1830% | 4.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00159 | 103.9% | 0.1657% | -3.7% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00146 | 108.3% | 0.1577% | -3.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00140 | 112.4% | 0.1573% | -3.5% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00154 | 97.6% | -0.1508% | 3.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00103 | 130.4% | -0.1349% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | -0.09 | -0.44 |

## Trials

Trials in this window, every evaluation counted: **88,685**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
