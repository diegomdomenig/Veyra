# r2_in2_buy_vs_pay__off

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); x = ln(1 + r) capped at ln 6, officers only, decayed over 60 sessions (variant c).

Family IN, catalogue idea IN2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.23** |
| Sharpe, gross, unsmoothed | -0.23 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.14 / -0.14 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.10 / -0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -531% / 25% / -47% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 0.66 |
| IC t-stat (Newey-West, 10 lags) | 2.26 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | 0.0066 / 2.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.67 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.69 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.69 |
| Sharpe, net, traded one session later | -0.80 |
| Sharpe, net of the cost model ($100M) | -1.69 |
| annual return, net of 5 bps | -1.49% |
| daily turnover | 6.0% |
| cost-model cost a year | 2.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.34% / -0.16% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.23 | 0.03 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.23 | 0.03 |
| residual Sharpe after momentum and reversal | -0.14 | -0.07 |
| Sharpe, gross, returns clipped at ±30% | -0.10 | 0.09 |
| rank IC x 100 | 0.36 | -0.00 |
| IC t-stat | 2.26 | -0.01 |
| P&L t-stat, gross, unsmoothed | -0.67 | 0.09 |
| Sharpe, gross, best-net half-life | -0.23 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.69 | -0.28 |
| best-net half-life | 0 | 0 |
| style R² | 0.28 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.23 | **-0.14** | -0.22 | 0.05 | 0.21 |
| unsmoothed (h0) | -0.23 | -0.14 | -0.22 | 0.05 | 0.21 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.15 | -0.10 | -0.05 | -0.00 | 0.03 | -0.42 | -0.10 | -0.27 | -0.07 | 0.23 | 0.30 | 0.24 | 0.30 | -0.15 | 0.28 | -0.94 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.69 | -0.23 | -1.49% | 0.75% | 6.0% |
| 2 | -0.72 | -0.35 | -1.58% | 0.57% | 4.5% |
| 5 | -0.73 | -0.39 | -1.60% | 0.50% | 4.0% |
| 10 | -0.72 | -0.40 | -1.57% | 0.45% | 3.6% |
| 20 | -0.72 | -0.42 | -1.55% | 0.40% | 3.2% |
| 40 | -0.74 | -0.45 | -1.54% | 0.35% | 2.7% |
| 60 | -0.76 | -0.49 | -1.57% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.34 | 0.31 | 0.30 | 0.31 | 0.34 | 0.34 | 0.36 | 0.40 | 0.38 | 0.41 | 0.43 | 0.46 | 0.47 | 0.47 | 0.46 | 0.45 | 0.46 | 0.47 | 0.47 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.48 | -0.37 | -0.99 | -0.37 | -0.99 | -0.37 | -0.99 |
| 2013 | 0.38 | 0.83 | 0.29 | 0.83 | 0.29 | 0.83 | 0.29 |
| 2014 | 0.55 | -0.72 | -1.22 | -0.72 | -1.22 | -0.72 | -1.22 |
| 2015 | 0.29 | -1.44 | -1.84 | -1.44 | -1.84 | -1.44 | -1.84 |
| 2016 | -0.57 | 0.66 | 0.20 | 0.66 | 0.20 | 0.66 | 0.20 |
| 2017 | 0.48 | 0.21 | -0.29 | 0.21 | -0.29 | 0.21 | -0.29 |
| 2018 | 0.33 | 0.06 | -0.43 | 0.06 | -0.43 | 0.06 | -0.43 |
| 2019 | 0.89 | 1.04 | 0.59 | 1.04 | 0.59 | 1.04 | 0.59 |
| 2020 | 0.60 | -1.06 | -1.46 | -1.06 | -1.46 | -1.06 | -1.46 |
| 2021 | 0.15 | -0.77 | -1.17 | -0.77 | -1.17 | -0.77 | -1.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.23

- Top 1% of name-days: -531% of the gross P&L (25% of the absolute contributions); top 10 names: -47%.
- Returns clipped at ±30%: gross Sharpe -0.10 (return a year -0.21% against -0.49%).
- Against the market: long side -0.34% a year (Sharpe -0.12), short side -0.16% (Sharpe -0.10; positive = its names lagged the market); long share 68%. Raw: long 7.54%, short -8.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -67% | 0.33% | 0.24 | 0.38 |
| mid | -30% | 0.15% | 0.11 | 0.34 |
| high | 197% | -0.97% | -0.94 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | 0.113% | -23.1% | 2517 |
| AXSM@2015-11-19 | AXSM | 0.108% | -22.1% | 695 |
| ENPH@2012-03-30 | ENPH | 0.089% | -18.1% | 989 |
| MNK@2013-07-01 | MNK | -0.085% | 17.3% | 1302 |
| REXX@2007-07-25 | REXX | -0.081% | 16.5% | 839 |
| CTRN@2005-05-18 | CTRN | 0.079% | -16.0% | 2517 |
| VSTO@2015-02-10 | VSTO | 0.077% | -15.7% | 1491 |
| MAXR@2017-10-10 | MAXR | 0.075% | -15.2% | 756 |
| SM@2004-01-02 | SM | -0.073% | 15.0% | 2307 |
| AAVL@2014-07-31 | ADVM | -0.069% | 14.1% | 650 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-03-01 | ATNX@2017-06-14 | ATNX | 0.00894 | -54.9% | -0.4906% | 10.0% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.00772 | 62.1% | 0.4797% | -9.8% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00546 | 87.7% | 0.4791% | -9.8% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00729 | -62.3% | -0.4542% | 9.3% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00534 | 76.3% | 0.4080% | -8.3% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00549 | -64.0% | -0.3514% | 7.2% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00489 | 70.5% | 0.3448% | -7.0% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.00548 | -59.5% | -0.3261% | 6.7% |  |
| 2014-11-07 | ZONA@2004-01-02 | RPRX | 0.00515 | 56.9% | 0.2933% | -6.0% |  |
| 2021-02-26 | TCDA@2018-06-28 | TCDA | 0.00908 | -30.6% | -0.2776% | 5.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.30 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **22,052**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
