# r2_fq89_believable_earnings_composite__drop_sbc_vs

__drop_sbc sized by inverse volatility.

Family FU-Q, catalogue idea FQ89; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.99 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.01 / 1.01 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.10 / 1.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -24% / 10% / 24% |
| rank IC (1 session ahead), mean | 0.0057 |
| IC information ratio, annualised | 2.44 |
| IC t-stat (Newey-West, 10 lags) | 6.93 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0057 / 6.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.73 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.99 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.48 |
| Sharpe, net, traded one session later | 0.44 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 0.64% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.91% / 0.37% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.65.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.27 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.99 | 0.27 |
| residual Sharpe after momentum and reversal | 1.01 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 1.10 | 0.37 |
| rank IC x 100 | 0.57 | 0.82 |
| IC t-stat | 6.93 | 5.45 |
| P&L t-stat, gross, unsmoothed | 2.73 | 0.77 |
| Sharpe, gross, best-net half-life | 0.99 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 | 0.04 |
| best-net half-life | 0 | 0 |
| style R² | 0.31 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.99 | **1.01** | 0.08 | -0.04 | 0.09 |
| unsmoothed (h0) | 0.99 | 1.01 | 0.08 | -0.04 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.16 | -0.22 | 0.05 | 0.05 | -0.26 | 0.22 | 0.12 | 0.19 | 0.15 | -0.10 | -0.29 | 0.13 | -0.24 | 0.05 | 0.31 | 0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.48 | 0.99 | 0.64% | 0.42% | 3.3% |
| 2 | 0.46 | 0.92 | 0.60% | 0.36% | 2.8% |
| 5 | 0.43 | 0.88 | 0.57% | 0.34% | 2.7% |
| 10 | 0.41 | 0.85 | 0.54% | 0.33% | 2.6% |
| 20 | 0.41 | 0.84 | 0.53% | 0.32% | 2.5% |
| 40 | 0.44 | 0.87 | 0.57% | 0.31% | 2.4% |
| 60 | 0.47 | 0.90 | 0.60% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.57 | 0.55 | 0.55 | 0.54 | 0.53 | 0.53 | 0.53 | 0.53 | 0.52 | 0.51 | 0.51 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.51 | 0.50 | 0.50 | 0.49 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | -0.82 | -1.42 | -0.82 | -1.42 | -0.82 | -1.42 |
| 2013 | 0.13 | -0.83 | -1.52 | -0.83 | -1.52 | -0.83 | -1.52 |
| 2014 | 0.81 | 0.94 | 0.31 | 0.94 | 0.31 | 0.94 | 0.31 |
| 2015 | 0.81 | 2.03 | 1.48 | 2.03 | 1.48 | 2.03 | 1.48 |
| 2016 | 0.25 | 0.89 | 0.34 | 0.89 | 0.34 | 0.89 | 0.34 |
| 2017 | 0.65 | 1.21 | 0.56 | 1.21 | 0.56 | 1.21 | 0.56 |
| 2018 | 1.07 | 3.37 | 2.88 | 3.37 | 2.88 | 3.37 | 2.88 |
| 2019 | 0.30 | 0.10 | -0.44 | 0.10 | -0.44 | 0.10 | -0.44 |
| 2020 | 0.11 | -0.16 | -0.56 | -0.16 | -0.56 | -0.16 | -0.56 |
| 2021 | 1.24 | 2.79 | 2.40 | 2.79 | 2.40 | 2.79 | 2.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.99

- Top 1% of name-days: -24% of the gross P&L (10% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 1.10 (return a year 1.44% against 1.30%).
- Against the market: long side 0.91% a year (Sharpe 0.56), short side 0.37% (Sharpe 0.29; positive = its names lagged the market); long share 71%. Raw: long 8.78%, short -7.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 0.74% | 1.09 | 0.29 |
| mid | 29% | 0.38% | 0.58 | 0.33 |
| high | 15% | 0.19% | 0.26 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FTNT@2009-11-18 | FTNT | 0.043% | 3.3% | 2456 |
| MED@2004-01-02 | MED | 0.042% | 3.2% | 2465 |
| AWR@2004-01-02 | AWR | 0.040% | 3.0% | 2468 |
| MANH@2004-01-02 | MANH | 0.039% | 3.0% | 2480 |
| RSG@2004-01-02 | RSG | 0.038% | 2.9% | 2517 |
| HEI@2004-01-02 | HEI | 0.038% | 2.9% | 2517 |
| CODI@2006-05-11 | CODI | -0.036% | -2.8% | 2365 |
| DPZ@2004-07-13 | DPZ | 0.035% | 2.7% | 2517 |
| RRR@2004-01-02 | CHE | 0.035% | 2.7% | 2517 |
| WMI@2004-01-02 | WM | 0.034% | 2.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00112 | 171.6% | -0.1919% | -1.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00108 | 99.8% | 0.1075% | 0.8% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | -0.00135 | 71.5% | -0.0966% | -0.7% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00107 | -89.9% | 0.0958% | 0.7% | yes |
| 2015-10-26 | PNY@2004-01-02 | PNY | -0.00236 | 36.9% | -0.0871% | -0.7% |  |
| 2015-11-20 | MENT@2004-01-02 | MENT | -0.00240 | -35.7% | 0.0857% | 0.7% |  |
| 2016-02-23 | NEWP@2004-01-02 | NEWP | 0.00166 | 51.3% | 0.0853% | 0.7% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00077 | 110.5% | -0.0846% | -0.6% |  |
| 2015-07-01 | WPO@2004-01-02 | GHC | -0.00238 | -35.5% | 0.0844% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00042 | 193.5% | -0.0821% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.65 | 0.54 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **89,665**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
