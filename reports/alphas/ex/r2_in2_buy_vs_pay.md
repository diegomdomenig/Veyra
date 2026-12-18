# r2_in2_buy_vs_pay

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); x = ln(1 + r) capped at ln 6, linearly decayed over 60 sessions, summed over owners.

Family IN, catalogue idea IN2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.13** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.27 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.28 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 659% / 16% / 51% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.55 |
| IC t-stat (Newey-West, 10 lags) | 1.90 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | 0.0012 / 0.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.39 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.45 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | -0.54% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.01% / 0.00% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | 0.37 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.13 | 0.37 |
| residual Sharpe after momentum and reversal | 0.27 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.45 |
| rank IC x 100 | 0.21 | 0.01 |
| IC t-stat | 1.90 | 0.12 |
| P&L t-stat, gross, unsmoothed | 0.39 | 1.13 |
| Sharpe, gross, best-net half-life | 0.01 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | -0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.46 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.13 | **0.27** | -0.16 | 0.04 | 0.24 |
| unsmoothed (h0) | 0.13 | 0.27 | -0.16 | 0.04 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.18 | -0.19 | -0.13 | 0.08 | -0.05 | -0.51 | -0.08 | -0.32 | -0.09 | 0.36 | 0.38 | 0.31 | 0.39 | -0.25 | 0.46 | -0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.45 | 0.13 | -0.69% | 0.65% | 5.1% |
| 2 | -0.46 | 0.02 | -0.72% | 0.51% | 4.1% |
| 5 | -0.44 | 0.00 | -0.71% | 0.46% | 3.6% |
| 10 | -0.40 | 0.01 | -0.65% | 0.42% | 3.3% |
| 20 | -0.36 | 0.02 | -0.59% | 0.38% | 3.0% |
| 40 | -0.32 | 0.03 | -0.53% | 0.33% | 2.6% |
| 60 | -0.32 | 0.01 | -0.54% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.19 | 0.19 | 0.19 | 0.20 | 0.21 | 0.22 | 0.23 | 0.23 | 0.22 | 0.24 | 0.24 | 0.24 | 0.22 | 0.22 | 0.21 | 0.20 | 0.21 | 0.21 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 0.18 | -0.52 | 0.18 | -0.52 | 0.21 | -0.23 |
| 2013 | 0.55 | 1.12 | 0.34 | 1.12 | 0.34 | 1.51 | 1.03 |
| 2014 | -0.00 | -1.15 | -1.85 | -1.15 | -1.85 | -1.16 | -1.62 |
| 2015 | 0.01 | -0.34 | -0.89 | -0.34 | -0.89 | -0.46 | -0.77 |
| 2016 | -0.28 | 1.57 | 0.94 | 1.57 | 0.94 | 1.85 | 1.48 |
| 2017 | 0.41 | 0.21 | -0.49 | 0.21 | -0.49 | 0.32 | -0.10 |
| 2018 | 0.23 | -0.10 | -0.73 | -0.10 | -0.73 | -0.83 | -1.20 |
| 2019 | 0.86 | 1.38 | 0.85 | 1.38 | 0.85 | 1.37 | 1.09 |
| 2020 | 0.40 | -0.92 | -1.37 | -0.92 | -1.37 | -1.24 | -1.48 |
| 2021 | -0.27 | 0.00 | -0.52 | 0.00 | -0.52 | -0.42 | -0.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.13

- Top 1% of name-days: 659% of the gross P&L (16% of the absolute contributions); top 10 names: 51%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.42% against 0.20%).
- Against the market: long side 0.25% a year (Sharpe 0.13), short side -0.06% (Sharpe -0.06; positive = its names lagged the market); long share 134%. Raw: long 8.13%, short -7.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 176% | 0.36% | 0.41 | 0.34 |
| mid | -50% | -0.10% | -0.11 | 0.33 |
| high | -26% | -0.05% | -0.07 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | 0.052% | 25.6% | 2517 |
| CONN@2004-01-02 | CONN | 0.047% | 23.0% | 1970 |
| MWK@2019-06-12 | ATER | -0.045% | -22.0% | 169 |
| AXK@2004-01-02 | AXDX | 0.044% | 21.6% | 1302 |
| ARVN@2018-09-27 | ARVN | 0.043% | 21.2% | 525 |
| CVM@2004-01-02 | CVM | 0.043% | 21.1% | 588 |
| REXX@2007-07-25 | REXX | -0.041% | -20.1% | 839 |
| SM@2004-01-02 | SM | -0.041% | -19.8% | 2307 |
| KOD@2018-10-04 | KOD | 0.040% | 19.7% | 504 |
| VVUS@2004-01-02 | VVUS | -0.039% | -18.9% | 628 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00218 | 199.7% | 0.4354% | 21.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00291 | 95.1% | 0.2769% | 13.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00212 | 87.7% | 0.1864% | 9.1% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | 0.00254 | 72.5% | 0.1842% | 9.0% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00287 | -62.3% | -0.1786% | -8.7% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.00280 | 62.1% | 0.1739% | 8.5% |  |
| 2021-03-01 | ATNX@2017-06-14 | ATNX | 0.00292 | -54.9% | -0.1605% | -7.9% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00244 | -64.0% | -0.1561% | -7.6% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00218 | 70.5% | 0.1535% | 7.5% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.00240 | -59.5% | -0.1429% | -7.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.17 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **21,926**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
