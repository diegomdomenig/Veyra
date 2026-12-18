# r2_in2_buy_vs_pay__own

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); x = ln(1 + r) capped at ln 6, only buyers with a grant of their own in the 400 days (no roster fallback), decayed over 60 sessions.

Family IN, catalogue idea IN2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.19** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.33 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.35 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 449% / 18% / 33% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.69 |
| IC t-stat (Newey-West, 10 lags) | 2.40 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 89% |
| event IC (scored names only), mean / t-stat | 0.0037 / 1.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.57 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.37 |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | -0.50% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.03% / 0.02% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.19 | 0.40 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.19 | 0.40 |
| residual Sharpe after momentum and reversal | 0.33 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.49 |
| rank IC x 100 | 0.29 | 0.11 |
| IC t-stat | 2.40 | 1.10 |
| P&L t-stat, gross, unsmoothed | 0.57 | 1.23 |
| Sharpe, gross, best-net half-life | 0.05 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | 0.01 |
| best-net half-life | 40 | 0 |
| style R² | 0.42 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.19 | **0.33** | -0.17 | 0.04 | 0.22 |
| unsmoothed (h0) | 0.19 | 0.33 | -0.17 | 0.04 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.18 | -0.19 | -0.10 | 0.05 | -0.02 | -0.50 | -0.07 | -0.30 | -0.10 | 0.33 | 0.35 | 0.29 | 0.37 | -0.23 | 0.42 | -0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.37 | 0.19 | -0.61% | 0.67% | 5.3% |
| 2 | -0.37 | 0.09 | -0.62% | 0.52% | 4.2% |
| 5 | -0.36 | 0.06 | -0.62% | 0.47% | 3.7% |
| 10 | -0.34 | 0.06 | -0.58% | 0.43% | 3.4% |
| 20 | -0.32 | 0.05 | -0.54% | 0.38% | 3.0% |
| 40 | -0.30 | 0.05 | -0.50% | 0.33% | 2.6% |
| 60 | -0.30 | 0.03 | -0.51% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.28 | 0.29 | 0.28 | 0.30 | 0.31 | 0.30 | 0.32 | 0.33 | 0.33 | 0.35 | 0.36 | 0.37 | 0.36 | 0.36 | 0.33 | 0.32 | 0.32 | 0.34 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 0.73 | 0.09 | 0.73 | 0.09 | 0.88 | 0.44 |
| 2013 | 0.48 | 1.43 | 0.71 | 1.43 | 0.71 | 1.72 | 1.24 |
| 2014 | 0.23 | -0.72 | -1.34 | -0.72 | -1.34 | -1.36 | -1.80 |
| 2015 | 0.29 | -0.31 | -0.84 | -0.31 | -0.84 | -0.34 | -0.65 |
| 2016 | -0.21 | 1.75 | 1.15 | 1.75 | 1.15 | 1.94 | 1.56 |
| 2017 | 0.42 | 0.57 | -0.09 | 0.57 | -0.09 | 1.10 | 0.69 |
| 2018 | 0.15 | -0.59 | -1.18 | -0.59 | -1.18 | -0.70 | -1.07 |
| 2019 | 0.90 | 1.17 | 0.65 | 1.17 | 0.65 | 1.32 | 1.02 |
| 2020 | 0.51 | -0.99 | -1.42 | -0.99 | -1.42 | -1.55 | -1.82 |
| 2021 | -0.13 | -0.16 | -0.64 | -0.16 | -0.64 | -0.87 | -1.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.19

- Top 1% of name-days: 449% of the gross P&L (18% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.56% against 0.31%).
- Against the market: long side 0.39% a year (Sharpe 0.18), short side -0.09% (Sharpe -0.08; positive = its names lagged the market); long share 130%. Raw: long 8.26%, short -7.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 94% | 0.29% | 0.31 | 0.34 |
| mid | -23% | -0.07% | -0.07 | 0.33 |
| high | 29% | 0.09% | 0.11 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | 0.064% | 20.5% | 2517 |
| REXX@2007-07-25 | REXX | -0.054% | -17.4% | 839 |
| MWK@2019-06-12 | ATER | -0.054% | -17.3% | 169 |
| CONN@2004-01-02 | CONN | 0.050% | 16.0% | 1970 |
| ARVN@2018-09-27 | ARVN | 0.049% | 15.9% | 525 |
| AVII@2004-01-02 | SRPT | 0.049% | 15.7% | 2328 |
| VVUS@2004-01-02 | VVUS | -0.049% | -15.7% | 628 |
| CVM@2004-01-02 | CVM | 0.048% | 15.6% | 588 |
| SM@2004-01-02 | SM | -0.047% | -15.1% | 2307 |
| MDCO@2004-01-02 |  | 0.044% | 14.3% | 2034 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00265 | 199.7% | 0.5283% | 17.1% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00332 | 95.1% | 0.3155% | 10.2% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | 0.00288 | 72.5% | 0.2089% | 6.8% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00333 | -62.3% | -0.2074% | -6.7% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.00334 | 62.1% | 0.2072% | 6.7% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00314 | -64.0% | -0.2008% | -6.5% |  |
| 2021-03-01 | ATNX@2017-06-14 | ATNX | 0.00359 | -54.9% | -0.1971% | -6.4% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00257 | 76.3% | 0.1965% | 6.4% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00221 | -81.2% | -0.1797% | -5.8% | yes |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.00301 | -59.5% | -0.1790% | -5.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.23 | 0.46 |

## Trials

Trials in this window, every evaluation counted: **22,290**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
