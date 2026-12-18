# r2_in2_buy_vs_pay__ge1

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); 1 per purchase of at least a year of equity pay (r >= 1), decayed over 60 sessions (variant b).

Family IN, catalogue idea IN2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.18** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.21 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.27 / 0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 801% / 25% / 128% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.97 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | 0.0015 / 0.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.53 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | -0.28% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.25% / 0.00% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.18 | 0.33 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.18 | 0.32 |
| residual Sharpe after momentum and reversal | 0.21 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.32 |
| rank IC x 100 | 0.25 | 0.10 |
| IC t-stat | 1.97 | 0.88 |
| P&L t-stat, gross, unsmoothed | 0.53 | 0.94 |
| Sharpe, gross, best-net half-life | 0.17 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | 0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.18 | **0.21** | -0.12 | 0.05 | 0.09 |
| unsmoothed (h0) | 0.18 | 0.21 | -0.12 | 0.05 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.16 | -0.12 | -0.13 | 0.07 | -0.00 | -0.35 | -0.09 | -0.21 | -0.05 | 0.27 | 0.25 | 0.18 | 0.29 | -0.16 | 0.24 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | 0.18 | -0.66% | 0.75% | 6.0% |
| 2 | -0.33 | 0.09 | -0.64% | 0.56% | 4.5% |
| 5 | -0.33 | 0.05 | -0.65% | 0.49% | 3.9% |
| 10 | -0.33 | 0.03 | -0.63% | 0.45% | 3.5% |
| 20 | -0.32 | 0.03 | -0.59% | 0.39% | 3.1% |
| 40 | -0.23 | 0.10 | -0.41% | 0.34% | 2.7% |
| 60 | -0.16 | 0.17 | -0.28% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.23 | 0.23 | 0.22 | 0.22 | 0.22 | 0.22 | 0.22 | 0.20 | 0.21 | 0.23 | 0.22 | 0.23 | 0.22 | 0.22 | 0.18 | 0.17 | 0.19 | 0.18 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.45 | 0.11 | -0.43 | 0.11 | -0.43 | 0.48 | 0.17 |
| 2013 | 0.39 | 0.47 | -0.16 | 0.47 | -0.16 | -0.29 | -0.68 |
| 2014 | 0.20 | -0.43 | -1.03 | -0.43 | -1.03 | -0.40 | -0.82 |
| 2015 | 0.15 | -0.82 | -1.30 | -0.82 | -1.30 | -0.28 | -0.59 |
| 2016 | -0.32 | 1.68 | 1.14 | 1.68 | 1.14 | 2.36 | 2.01 |
| 2017 | 0.51 | -0.02 | -0.61 | -0.02 | -0.61 | -0.66 | -1.04 |
| 2018 | 0.21 | -0.60 | -1.17 | -0.60 | -1.17 | -1.45 | -1.83 |
| 2019 | 0.64 | 1.87 | 1.28 | 1.87 | 1.28 | 2.36 | 2.03 |
| 2020 | 0.53 | 0.19 | -0.21 | 0.19 | -0.21 | -0.25 | -0.51 |
| 2021 | -0.24 | -0.37 | -0.86 | -0.37 | -0.86 | -0.34 | -0.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.18

- Top 1% of name-days: 801% of the gross P&L (25% of the absolute contributions); top 10 names: 128%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.50% against 0.34%).
- Against the market: long side 0.23% a year (Sharpe 0.09), short side 0.10% (Sharpe 0.07; positive = its names lagged the market); long share 71%. Raw: long 8.11%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 192% | 0.66% | 0.57 | 0.33 |
| mid | -60% | -0.21% | -0.16 | 0.32 |
| high | -32% | -0.11% | -0.11 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARVN@2018-09-27 | ARVN | 0.105% | 30.4% | 525 |
| REXX@2007-07-25 | REXX | -0.100% | -29.1% | 839 |
| BLNK@2018-02-14 | BLNK | 0.089% | 25.8% | 336 |
| KOD@2018-10-04 | KOD | 0.079% | 23.1% | 504 |
| MDCO@2004-01-02 |  | 0.079% | 22.9% | 2034 |
| AXK@2004-01-02 | AXDX | 0.074% | 21.7% | 1302 |
| RRC@2004-01-02 | RRC | -0.067% | -19.6% | 2330 |
| UPWK@2018-10-03 | UPWK | 0.061% | 17.7% | 568 |
| GTHX@2017-05-17 | GTHX | 0.060% | 17.3% | 861 |
| FFIN@2004-01-02 | FFIN | 0.060% | 17.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00412 | 199.7% | 0.8224% | 24.0% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00659 | 95.1% | 0.6263% | 18.2% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.00537 | 62.1% | 0.3334% | 9.7% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.00560 | 51.3% | 0.2874% | 8.4% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00342 | -81.2% | -0.2773% | -8.1% | yes |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.00563 | 48.3% | 0.2720% | 7.9% |  |
| 2019-07-31 | TWOU@2014-03-28 | TWOU | 0.00414 | -64.9% | -0.2687% | -7.8% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | 0.00596 | 43.4% | 0.2591% | 7.6% |  |
| 2020-09-24 | OMI@2004-01-02 | OMI | 0.00505 | 47.3% | 0.2386% | 7.0% |  |
| 2013-05-02 | AVEO@2010-03-12 | AVEO | 0.00481 | -49.6% | -0.2385% | -6.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.37 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **22,010**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
