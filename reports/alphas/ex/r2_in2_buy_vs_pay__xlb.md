# r2_in2_buy_vs_pay__xlb

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); x = min(r, 5) x ln(1 + bps of market cap) (capped at ln 51), decayed over 60 sessions (variant d).

Family IN, catalogue idea IN2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.17** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.32 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.32 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 565% / 16% / 42% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.59 |
| IC t-stat (Newey-West, 10 lags) | 2.02 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.51 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.41 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | -0.48% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.09% / -0.01% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.17 | 0.40 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.17 | 0.40 |
| residual Sharpe after momentum and reversal | 0.32 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.32 | 0.48 |
| rank IC x 100 | 0.23 | 0.00 |
| IC t-stat | 2.02 | 0.05 |
| P&L t-stat, gross, unsmoothed | 0.51 | 1.21 |
| Sharpe, gross, best-net half-life | 0.07 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | 0.02 |
| best-net half-life | 40 | 40 |
| style R² | 0.44 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.17 | **0.32** | -0.16 | 0.04 | 0.23 |
| unsmoothed (h0) | 0.17 | 0.32 | -0.16 | 0.04 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.18 | -0.18 | -0.12 | 0.07 | -0.04 | -0.51 | -0.09 | -0.30 | -0.10 | 0.35 | 0.36 | 0.30 | 0.37 | -0.23 | 0.44 | -0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.41 | 0.17 | -0.64% | 0.65% | 5.2% |
| 2 | -0.42 | 0.06 | -0.66% | 0.51% | 4.1% |
| 5 | -0.40 | 0.04 | -0.65% | 0.46% | 3.7% |
| 10 | -0.36 | 0.05 | -0.60% | 0.42% | 3.3% |
| 20 | -0.32 | 0.06 | -0.53% | 0.38% | 3.0% |
| 40 | -0.29 | 0.07 | -0.48% | 0.33% | 2.6% |
| 60 | -0.29 | 0.04 | -0.49% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.21 | 0.21 | 0.21 | 0.22 | 0.23 | 0.24 | 0.24 | 0.24 | 0.23 | 0.26 | 0.25 | 0.25 | 0.24 | 0.24 | 0.23 | 0.22 | 0.23 | 0.24 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 0.21 | -0.48 | 0.21 | -0.48 | 0.32 | -0.14 |
| 2013 | 0.56 | 1.14 | 0.38 | 1.14 | 0.38 | 1.44 | 0.95 |
| 2014 | 0.03 | -1.12 | -1.82 | -1.12 | -1.82 | -1.15 | -1.63 |
| 2015 | 0.06 | -0.28 | -0.82 | -0.28 | -0.82 | -0.35 | -0.67 |
| 2016 | -0.29 | 1.64 | 1.01 | 1.64 | 1.01 | 2.07 | 1.68 |
| 2017 | 0.43 | 0.28 | -0.41 | 0.28 | -0.41 | 0.50 | 0.07 |
| 2018 | 0.24 | -0.15 | -0.77 | -0.15 | -0.77 | -0.69 | -1.08 |
| 2019 | 0.90 | 1.40 | 0.87 | 1.40 | 0.87 | 1.36 | 1.07 |
| 2020 | 0.43 | -0.85 | -1.30 | -0.85 | -1.30 | -1.21 | -1.47 |
| 2021 | -0.24 | -0.01 | -0.52 | -0.01 | -0.52 | -0.59 | -0.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.17

- Top 1% of name-days: 565% of the gross P&L (16% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.48% against 0.26%).
- Against the market: long side 0.34% a year (Sharpe 0.17), short side -0.09% (Sharpe -0.08; positive = its names lagged the market); long share 136%. Raw: long 8.22%, short -7.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 143% | 0.38% | 0.42 | 0.35 |
| mid | -25% | -0.07% | -0.07 | 0.33 |
| high | -19% | -0.05% | -0.07 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | 0.053% | 20.2% | 2517 |
| CONN@2004-01-02 | CONN | 0.049% | 18.4% | 1970 |
| MWK@2019-06-12 | ATER | -0.046% | -17.2% | 169 |
| AXK@2004-01-02 | AXDX | 0.045% | 17.1% | 1302 |
| ARVN@2018-09-27 | ARVN | 0.045% | 16.9% | 525 |
| CVM@2004-01-02 | CVM | 0.045% | 16.8% | 588 |
| REXX@2007-07-25 | REXX | -0.042% | -16.0% | 839 |
| KOD@2018-10-04 | KOD | 0.041% | 15.5% | 504 |
| VVUS@2004-01-02 | VVUS | -0.040% | -15.2% | 628 |
| SM@2004-01-02 | SM | -0.040% | -15.0% | 2307 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00222 | 199.7% | 0.4424% | 16.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00299 | 95.1% | 0.2841% | 10.8% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00219 | 87.7% | 0.1925% | 7.3% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | 0.00261 | 72.5% | 0.1893% | 7.2% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00287 | -62.3% | -0.1785% | -6.8% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.00274 | 62.1% | 0.1705% | 6.5% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00256 | -64.0% | -0.1636% | -6.2% |  |
| 2021-03-01 | ATNX@2017-06-14 | ATNX | 0.00296 | -54.9% | -0.1623% | -6.1% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00223 | 70.5% | 0.1577% | 6.0% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.00243 | -59.5% | -0.1447% | -5.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.18 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **22,164**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
