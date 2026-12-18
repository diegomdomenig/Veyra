# r2_in2_buy_vs_pay__h20

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); x = ln(1 + r) capped at ln 6, decayed over 20 sessions (variant a).

Family IN, catalogue idea IN2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.26** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.34 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.32 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 624% / 28% / 68% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.37 |
| IC t-stat (Newey-West, 10 lags) | 1.25 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | 0.0009 / 0.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.76 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.74 |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | -0.73% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.14% / 0.00% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.38 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.26 | 0.38 |
| residual Sharpe after momentum and reversal | 0.34 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.32 | 0.41 |
| rank IC x 100 | 0.19 | 0.08 |
| IC t-stat | 1.25 | 0.67 |
| P&L t-stat, gross, unsmoothed | 0.76 | 1.17 |
| Sharpe, gross, best-net half-life | -0.06 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 | -0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.45 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.26 | **0.34** | -0.14 | 0.03 | 0.08 |
| unsmoothed (h0) | 0.26 | 0.34 | -0.14 | 0.03 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.18 | -0.21 | -0.09 | 0.05 | -0.03 | -0.50 | -0.09 | -0.31 | -0.07 | 0.35 | 0.38 | 0.31 | 0.41 | -0.23 | 0.45 | -0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.74 | 0.26 | -1.60% | 1.91% | 15.2% |
| 2 | -0.74 | 0.01 | -1.53% | 1.29% | 10.3% |
| 5 | -0.65 | -0.01 | -1.25% | 0.97% | 7.7% |
| 10 | -0.52 | 0.01 | -0.96% | 0.72% | 5.7% |
| 20 | -0.46 | -0.03 | -0.85% | 0.54% | 4.3% |
| 40 | -0.41 | -0.05 | -0.76% | 0.42% | 3.3% |
| 60 | -0.38 | -0.06 | -0.73% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.22 | 0.22 | 0.26 | 0.30 | 0.35 | 0.36 | 0.36 | 0.40 | 0.37 | 0.46 | 0.43 | 0.39 | 0.43 | 0.46 | 0.43 | 0.34 | 0.29 | 0.17 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 0.64 | -0.21 | 0.64 | -0.21 | 0.14 | -0.17 |
| 2013 | 0.34 | 2.01 | 0.80 | 2.01 | 0.80 | 1.01 | 0.53 |
| 2014 | 0.05 | -2.13 | -3.31 | -2.13 | -3.31 | -1.63 | -2.06 |
| 2015 | -0.21 | -1.44 | -2.38 | -1.44 | -2.38 | -0.84 | -1.13 |
| 2016 | -0.30 | 1.18 | 0.22 | 1.18 | 0.22 | 1.71 | 1.35 |
| 2017 | 0.03 | 1.07 | -0.14 | 1.07 | -0.14 | 0.12 | -0.31 |
| 2018 | 0.35 | 0.49 | -0.55 | 0.49 | -0.55 | -0.89 | -1.27 |
| 2019 | 0.70 | 1.03 | -0.16 | 1.03 | -0.16 | 1.49 | 1.19 |
| 2020 | 0.80 | -0.16 | -1.00 | -0.16 | -1.00 | -0.97 | -1.21 |
| 2021 | -0.26 | 0.27 | -0.65 | 0.27 | -0.65 | -0.18 | -0.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.26

- Top 1% of name-days: 624% of the gross P&L (28% of the absolute contributions); top 10 names: 68%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.65% against 0.56%).
- Against the market: long side 0.37% a year (Sharpe 0.13), short side 0.18% (Sharpe 0.11; positive = its names lagged the market); long share 67%. Raw: long 8.25%, short -7.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 173% | 0.98% | 0.71 | 0.34 |
| mid | -93% | -0.52% | -0.36 | 0.32 |
| high | 19% | 0.11% | 0.10 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.165% | 29.2% | 2314 |
| AAVL@2014-07-31 | ADVM | -0.142% | -25.2% | 649 |
| AXK@2004-01-02 | AXDX | 0.135% | 24.0% | 1296 |
| UNT@2004-01-02 | UNT | -0.135% | -23.9% | 1924 |
| CVM@2004-01-02 | CVM | 0.093% | 16.5% | 579 |
| ASPS@2009-08-10 | ASPS | 0.092% | 16.3% | 2218 |
| OFG@2004-01-02 | OFG | 0.088% | 15.6% | 2503 |
| ARVN@2018-09-27 | ARVN | 0.086% | 15.3% | 516 |
| ZONA@2004-01-02 | RPRX | -0.079% | -13.9% | 674 |
| TPL@2004-01-02 | TPL | 0.078% | 13.8% | 1286 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00885 | 199.7% | 1.7675% | 31.4% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.02139 | -62.3% | -1.3327% | -23.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00608 | 95.1% | 0.5775% | 10.2% |  |
| 2020-07-29 | LTD@2004-01-02 | LB | 0.01394 | 35.4% | 0.4928% | 8.7% |  |
| 2015-04-27 | VCG@2005-02-09 | WIN | 0.01382 | 35.5% | 0.4908% | 8.7% |  |
| 2013-10-23 | ZONA@2004-01-02 | RPRX | 0.01756 | -27.7% | -0.4869% | -8.6% |  |
| 2020-01-21 | CVM@2004-01-02 | CVM | 0.01819 | 22.9% | 0.4170% | 7.4% |  |
| 2016-08-02 | EIGI@2013-10-25 | EIGI | 0.01608 | -23.3% | -0.3753% | -6.7% |  |
| 2019-10-22 | ATNX@2017-06-14 | ATNX | 0.01811 | 19.8% | 0.3584% | 6.4% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00515 | 67.6% | 0.3483% | 6.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.26 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **21,954**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
