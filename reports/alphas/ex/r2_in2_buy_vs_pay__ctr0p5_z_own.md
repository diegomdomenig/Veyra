# r2_in2_buy_vs_pay__ctr0p5_z_own

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); signed x = ln((1 + r) / (1 + centre)) (ln(1 + r) capped at ln 6), centre 0.5, only buyers with a grant of their own (no roster fallback), decayed over 60 sessions, z-scored.

Family IN, catalogue idea IN2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.55 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.56 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 168% / 33% / 42% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.14 |
| IC t-stat (Newey-West, 10 lags) | -0.44 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 89% |
| event IC (scored names only), mean / t-stat | 0.0016 / 1.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.95 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.01 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.44% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / 0.31% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.47 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.58 | 0.46 |
| residual Sharpe after momentum and reversal | 0.55 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.41 |
| rank IC x 100 | -0.05 | 0.04 |
| IC t-stat | -0.44 | 0.42 |
| P&L t-stat, gross, unsmoothed | 1.95 | 1.58 |
| Sharpe, gross, best-net half-life | 0.53 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.58 | **0.55** | 0.03 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.58 | 0.55 | 0.03 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.02 | -0.01 | -0.01 | 0.01 | 0.00 | 0.08 | -0.03 | 0.10 | 0.02 | -0.03 | -0.10 | -0.09 | -0.08 | 0.04 | 0.03 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.01 | 0.58 | -0.02% | 1.04% | 8.3% |
| 2 | 0.08 | 0.56 | 0.18% | 0.78% | 6.2% |
| 5 | 0.12 | 0.54 | 0.26% | 0.66% | 5.3% |
| 10 | 0.16 | 0.54 | 0.34% | 0.57% | 4.5% |
| 20 | 0.18 | 0.53 | 0.38% | 0.48% | 3.8% |
| 40 | 0.19 | 0.51 | 0.39% | 0.40% | 3.2% |
| 60 | 0.22 | 0.53 | 0.44% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.10 | -0.07 | -0.09 | -0.05 | -0.04 | -0.07 | -0.08 | -0.07 | -0.08 | -0.10 | -0.11 | -0.09 | -0.16 | -0.14 | -0.16 | -0.16 | -0.18 | -0.19 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 0.78 | 0.29 | 0.78 | 0.29 | 0.68 | 0.45 |
| 2013 | -0.15 | -0.78 | -1.38 | -0.78 | -1.38 | -1.05 | -1.38 |
| 2014 | -0.11 | 0.29 | -0.37 | 0.29 | -0.37 | 0.44 | 0.10 |
| 2015 | 0.34 | 0.11 | -0.50 | 0.11 | -0.50 | 1.55 | 1.22 |
| 2016 | -0.17 | 1.49 | 0.94 | 1.49 | 0.94 | 1.56 | 1.23 |
| 2017 | 0.00 | 1.58 | 1.00 | 1.58 | 1.00 | 1.01 | 0.70 |
| 2018 | -0.30 | -0.16 | -0.84 | -0.16 | -0.84 | -0.61 | -0.93 |
| 2019 | -0.67 | 0.91 | 0.34 | 0.91 | 0.34 | 1.00 | 0.74 |
| 2020 | 0.23 | 1.08 | 0.50 | 1.08 | 0.50 | 1.35 | 0.99 |
| 2021 | 0.12 | 0.11 | -0.51 | 0.11 | -0.51 | -0.95 | -1.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.58

- Top 1% of name-days: 168% of the gross P&L (33% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.18% against 1.27%).
- Against the market: long side 1.00% a year (Sharpe 0.40), short side 0.26% (Sharpe 0.11; positive = its names lagged the market); long share 79%. Raw: long 8.88%, short -7.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.55% | 0.38 | 0.32 |
| mid | 36% | 0.46% | 0.28 | 0.32 |
| high | 21% | 0.26% | 0.21 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARVN@2018-09-27 | ARVN | 0.134% | 10.5% | 525 |
| MDCA@2004-01-02 | MDCA | 0.131% | 10.3% | 692 |
| MDCO@2004-01-02 |  | 0.120% | 9.4% | 2034 |
| GTHX@2017-05-17 | GTHX | 0.120% | 9.4% | 861 |
| AVII@2004-01-02 | SRPT | 0.110% | 8.7% | 2328 |
| REXX@2007-07-25 | REXX | -0.104% | -8.2% | 839 |
| MNK@2013-07-01 | MNK | 0.104% | 8.2% | 1302 |
| AXK@2004-01-02 | AXDX | 0.099% | 7.8% | 1302 |
| LC@2014-12-11 | LC | -0.089% | -7.0% | 819 |
| ENPH@2012-03-30 | ENPH | -0.085% | -6.7% | 989 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00730 | 199.7% | 1.4583% | 11.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00722 | 95.1% | 0.6865% | 5.4% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00677 | -81.2% | -0.5495% | -4.3% | yes |
| 2013-05-02 | AVEO@2010-03-12 | AVEO | 0.00883 | -49.6% | -0.4380% | -3.4% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.00859 | 47.8% | -0.4107% | -3.2% |  |
| 2017-04-20 | ASPS@2009-08-10 | ASPS | 0.00851 | -42.0% | -0.3574% | -2.8% |  |
| 2020-09-24 | OMI@2004-01-02 | OMI | 0.00742 | 47.3% | 0.3510% | 2.8% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00545 | -64.1% | 0.3498% | 2.8% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.00661 | -51.4% | -0.3396% | -2.7% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00664 | -49.8% | -0.3307% | -2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.20 | -0.16 |

## Trials

Trials in this window, every evaluation counted: **23,340**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
