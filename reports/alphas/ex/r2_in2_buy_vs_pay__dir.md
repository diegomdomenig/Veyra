# r2_in2_buy_vs_pay__dir

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); x = ln(1 + r) capped at ln 6, outside directors only (the mirror of variant c), decayed over 60 sessions.

Family IN, catalogue idea IN2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.19** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.31 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.34 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 526% / 19% / 95% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.45 |
| IC t-stat (Newey-West, 10 lags) | 1.51 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.59 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.38 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.31% / -0.03% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.19 | 0.42 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.19 | 0.42 |
| residual Sharpe after momentum and reversal | 0.31 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.51 |
| rank IC x 100 | 0.18 | 0.08 |
| IC t-stat | 1.51 | 0.77 |
| P&L t-stat, gross, unsmoothed | 0.59 | 1.29 |
| Sharpe, gross, best-net half-life | 0.19 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | 0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.36 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.19 | **0.31** | -0.14 | 0.03 | 0.16 |
| unsmoothed (h0) | 0.19 | 0.31 | -0.14 | 0.03 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.16 | -0.19 | -0.12 | 0.09 | -0.05 | -0.43 | -0.06 | -0.26 | -0.08 | 0.34 | 0.30 | 0.26 | 0.33 | -0.23 | 0.36 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | 0.19 | -0.61% | 0.67% | 5.3% |
| 2 | -0.36 | 0.11 | -0.59% | 0.52% | 4.1% |
| 5 | -0.35 | 0.08 | -0.58% | 0.46% | 3.7% |
| 10 | -0.33 | 0.08 | -0.54% | 0.42% | 3.4% |
| 20 | -0.28 | 0.10 | -0.46% | 0.38% | 3.0% |
| 40 | -0.19 | 0.16 | -0.31% | 0.33% | 2.6% |
| 60 | -0.15 | 0.19 | -0.25% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.18 | 0.19 | 0.20 | 0.20 | 0.22 | 0.21 | 0.21 | 0.20 | 0.20 | 0.22 | 0.19 | 0.18 | 0.18 | 0.16 | 0.13 | 0.13 | 0.13 | 0.13 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 0.02 | -0.62 | 0.02 | -0.62 | 0.42 | 0.01 |
| 2013 | 0.44 | 0.73 | 0.06 | 0.73 | 0.06 | 0.30 | -0.15 |
| 2014 | -0.07 | -0.85 | -1.51 | -0.85 | -1.51 | -0.66 | -1.11 |
| 2015 | -0.07 | 0.12 | -0.46 | 0.12 | -0.46 | 0.07 | -0.29 |
| 2016 | -0.27 | 1.90 | 1.27 | 1.90 | 1.27 | 2.43 | 2.03 |
| 2017 | 0.45 | 0.30 | -0.38 | 0.30 | -0.38 | -0.12 | -0.54 |
| 2018 | 0.33 | -0.69 | -1.26 | -0.69 | -1.26 | -0.55 | -0.93 |
| 2019 | 0.70 | 1.49 | 0.91 | 1.49 | 0.91 | 1.59 | 1.28 |
| 2020 | 0.48 | -0.78 | -1.22 | -0.78 | -1.22 | -0.97 | -1.21 |
| 2021 | -0.31 | 0.25 | -0.26 | 0.25 | -0.26 | 0.19 | -0.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.19

- Top 1% of name-days: 526% of the gross P&L (19% of the absolute contributions); top 10 names: 95%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.52% against 0.31%).
- Against the market: long side 0.32% a year (Sharpe 0.15), short side -0.02% (Sharpe -0.02; positive = its names lagged the market); long share 107%. Raw: long 8.20%, short -7.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 139% | 0.43% | 0.46 | 0.33 |
| mid | -151% | -0.47% | -0.46 | 0.32 |
| high | 112% | 0.35% | 0.41 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REXX@2007-07-25 | REXX | -0.063% | -20.2% | 839 |
| AXK@2004-01-02 | AXDX | 0.058% | 18.7% | 1302 |
| ARVN@2018-09-27 | ARVN | 0.055% | 17.7% | 525 |
| MWK@2019-06-12 | ATER | -0.055% | -17.5% | 169 |
| KOD@2018-10-04 | KOD | 0.053% | 17.1% | 504 |
| MDCO@2004-01-02 |  | 0.052% | 16.8% | 2034 |
| BLNK@2018-02-14 | BLNK | 0.051% | 16.3% | 336 |
| CLR@2007-05-15 | CLR | 0.051% | 16.3% | 2517 |
| VRX@2004-01-02 | BHC | 0.047% | 15.2% | 2517 |
| AVII@2004-01-02 | SRPT | 0.046% | 14.7% | 2328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00290 | 199.7% | 0.5787% | 18.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00367 | 95.1% | 0.3489% | 11.2% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | 0.00333 | 72.5% | 0.2419% | 7.7% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00367 | -64.0% | -0.2351% | -7.5% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00372 | -62.3% | -0.2319% | -7.4% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.00349 | 62.1% | 0.2166% | 6.9% |  |
| 2013-09-30 | ACHN@2006-10-26 | ACHN | 0.00339 | -58.3% | -0.1977% | -6.3% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00241 | -81.2% | -0.1960% | -6.3% | yes |
| 2016-11-03 | AAC@2014-10-02 | AAC | 0.00376 | -50.9% | -0.1917% | -6.1% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00230 | 81.4% | 0.1873% | 6.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.15 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **22,108**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
