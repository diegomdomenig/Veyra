# r2_in1_buy_scaled__h10

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; size LB, decayed over 10 sessions (variant a).

Family IN, catalogue idea IN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.61 / 0.61 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.65 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 520% / 34% / 45% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.01 |
| IC t-stat (Newey-West, 10 lags) | -0.03 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0011 / -0.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.57 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.84 |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -0.81 |
| annual return, net of 5 bps | -0.80% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.11% / -0.09% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 79% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.71 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.53 | 0.71 |
| residual Sharpe after momentum and reversal | 0.61 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.78 |
| rank IC x 100 | -0.00 | 0.02 |
| IC t-stat | -0.03 | 0.14 |
| P&L t-stat, gross, unsmoothed | 1.57 | 2.21 |
| Sharpe, gross, best-net half-life | -0.08 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 | -0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.47 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.53 | **0.61** | -0.11 | 0.03 | 0.06 |
| unsmoothed (h0) | 0.53 | 0.61 | -0.11 | 0.03 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.19 | -0.21 | -0.09 | 0.06 | -0.05 | -0.50 | -0.09 | -0.32 | -0.06 | 0.35 | 0.39 | 0.33 | 0.43 | -0.23 | 0.47 | -0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.84 | 0.53 | -1.76% | 2.68% | 21.2% |
| 2 | -0.72 | 0.29 | -1.46% | 1.84% | 14.6% |
| 5 | -0.70 | 0.13 | -1.36% | 1.37% | 10.9% |
| 10 | -0.58 | -0.01 | -1.12% | 0.86% | 6.8% |
| 20 | -0.48 | -0.05 | -0.92% | 0.57% | 4.5% |
| 40 | -0.42 | -0.07 | -0.83% | 0.43% | 3.4% |
| 60 | -0.41 | -0.08 | -0.80% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | -0.07 | -0.13 | -0.13 | -0.14 | -0.04 | 0.12 | 0.16 | 0.19 | 0.17 | 0.32 | 0.26 | 0.25 | 0.37 | 0.32 | 0.36 | 0.28 | 0.34 | 0.26 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | 1.21 | -0.71 | 1.21 | -0.71 | -0.32 | -0.79 |
| 2013 | -0.14 | 2.37 | 0.53 | 2.37 | 0.53 | 1.30 | 0.85 |
| 2014 | 0.05 | -0.49 | -2.05 | -0.49 | -2.05 | -1.38 | -1.79 |
| 2015 | -0.65 | -0.68 | -1.98 | -0.68 | -1.98 | -0.97 | -1.25 |
| 2016 | -0.55 | 1.48 | 0.32 | 1.48 | 0.32 | 1.73 | 1.41 |
| 2017 | 0.04 | -0.50 | -2.02 | -0.50 | -2.02 | -0.28 | -0.68 |
| 2018 | 1.05 | 1.93 | 0.56 | 1.93 | 0.56 | -0.65 | -1.00 |
| 2019 | 0.39 | 0.59 | -0.97 | 0.59 | -0.97 | 1.53 | 1.23 |
| 2020 | 0.57 | -1.32 | -2.35 | -1.32 | -2.35 | -1.19 | -1.43 |
| 2021 | -0.89 | 1.63 | 0.54 | 1.63 | 0.54 | 0.14 | -0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.53

- Top 1% of name-days: 520% of the gross P&L (34% of the absolute contributions); top 10 names: 45%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 1.34% against 1.12%).
- Against the market: long side 1.46% a year (Sharpe 0.51), short side -0.36% (Sharpe -0.21; positive = its names lagged the market); long share 132%. Raw: long 9.06%, short -7.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 106% | 1.19% | 0.85 | 0.27 |
| mid | -30% | -0.34% | -0.25 | 0.26 |
| high | 24% | 0.26% | 0.23 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXK@2004-01-02 | AXDX | 0.138% | 12.4% | 991 |
| CLR@2007-05-15 | CLR | 0.134% | 12.0% | 1988 |
| CWEI@2004-01-02 |  | 0.112% | 10.0% | 1092 |
| PLSE@2016-05-18 | PLSE | 0.098% | 8.8% | 213 |
| ASPS@2009-08-10 | ASPS | 0.079% | 7.1% | 1780 |
| HOME@2016-08-04 | HOME | 0.075% | 6.7% | 485 |
| WGO@2004-01-02 | WGO | 0.071% | 6.4% | 1559 |
| SM@2004-01-02 | SM | -0.071% | -6.3% | 1818 |
| BAS@2005-12-09 | BAS | -0.067% | -6.0% | 1113 |
| ANGI@2011-11-17 | ANGI | -0.066% | -5.9% | 1563 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-30 | CVM@2004-01-02 | CVM | 0.01944 | -32.3% | -0.6289% | -5.6% |  |
| 2020-10-01 | AEL@2004-01-02 | AEL | 0.01359 | 44.1% | 0.5986% | 5.4% |  |
| 2014-10-22 | ANGI@2011-11-17 | ANGI | 0.02165 | -19.4% | -0.4210% | -3.8% |  |
| 2018-04-05 | PLSE@2016-05-18 | PLSE | 0.01774 | 23.4% | 0.4150% | 3.7% |  |
| 2021-11-04 | RCII@2004-01-02 | RCII | 0.02107 | -18.4% | -0.3875% | -3.5% |  |
| 2016-12-27 | ELGX@2004-01-02 | ELGX | 0.01348 | -26.7% | -0.3599% | -3.2% |  |
| 2015-06-29 | MBI@2004-01-02 | MBI | 0.01498 | -23.4% | -0.3512% | -3.1% |  |
| 2021-02-05 | AXK@2004-01-02 | AXDX | 0.02445 | 13.3% | 0.3250% | 2.9% |  |
| 2013-07-02 | ACHN@2006-10-26 | ACHN | 0.01281 | -25.1% | -0.3218% | -2.9% |  |
| 2012-07-13 | LXK@2004-01-02 | LXK | 0.01968 | -16.2% | -0.3198% | -2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | -0.01 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **13,260**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
