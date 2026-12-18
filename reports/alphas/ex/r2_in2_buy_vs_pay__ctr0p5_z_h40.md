# r2_in2_buy_vs_pay__ctr0p5_z_h40

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); signed x = ln((1 + r) / (1 + centre)) (ln(1 + r) capped at ln 6), centre 0.5, decayed over 40 sessions, z-scored.

Family IN, catalogue idea IN2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.62 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.62 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 166% / 24% / 73% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.30 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.39 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.31 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.56% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / 0.45% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.66 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.44 | 0.33 |
| residual Sharpe after momentum and reversal | 0.62 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.65 |
| rank IC x 100 | 0.04 | -0.04 |
| IC t-stat | 0.30 | -0.31 |
| P&L t-stat, gross, unsmoothed | 1.39 | 1.03 |
| Sharpe, gross, best-net half-life | 0.65 | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.65 | **0.62** | -0.01 | 0.03 | 0.00 |
| unsmoothed (h0) | 0.44 | 0.44 | -0.03 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.01 | -0.04 | -0.06 | 0.03 | -0.00 | -0.04 | -0.07 | 0.02 | 0.03 | 0.06 | -0.02 | -0.01 | 0.01 | -0.01 | 0.02 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | 0.44 | -0.71% | 1.42% | 11.3% |
| 2 | -0.25 | 0.34 | -0.54% | 1.03% | 8.2% |
| 5 | -0.16 | 0.36 | -0.34% | 0.84% | 6.7% |
| 10 | -0.01 | 0.45 | -0.03% | 0.68% | 5.4% |
| 20 | 0.13 | 0.54 | 0.25% | 0.53% | 4.2% |
| 40 | 0.24 | 0.60 | 0.44% | 0.42% | 3.3% |
| 60 | 0.31 | 0.65 | 0.56% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | -0.01 | -0.00 | -0.02 | -0.02 | -0.03 | -0.05 | -0.08 | -0.07 | -0.07 | -0.09 | -0.10 | -0.08 | -0.13 | -0.14 | -0.21 | -0.19 | -0.19 | -0.22 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.53 | 0.22 | -0.02 | 0.26 | -0.42 | 0.22 | -0.02 |
| 2013 | -0.07 | -0.85 | -1.22 | -0.07 | -0.90 | -0.85 | -1.22 |
| 2014 | 0.18 | 0.97 | 0.58 | -0.08 | -0.92 | 0.97 | 0.58 |
| 2015 | -0.13 | 0.60 | 0.25 | -1.22 | -2.00 | 0.60 | 0.25 |
| 2016 | -0.10 | 2.01 | 1.65 | 0.40 | -0.30 | 2.01 | 1.65 |
| 2017 | 0.07 | 0.67 | 0.30 | 1.68 | 0.86 | 0.67 | 0.30 |
| 2018 | -0.02 | -0.79 | -1.16 | 0.92 | 0.03 | -0.79 | -1.16 |
| 2019 | -0.25 | 1.65 | 1.34 | 1.27 | 0.55 | 1.65 | 1.34 |
| 2020 | 0.15 | 1.99 | 1.63 | 0.50 | -0.18 | 1.99 | 1.63 |
| 2021 | 0.04 | -0.30 | -0.67 | 0.72 | -0.04 | -0.30 | -0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.65

- Top 1% of name-days: 166% of the gross P&L (24% of the absolute contributions); top 10 names: 73%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.03% against 1.19%).
- Against the market: long side 0.71% a year (Sharpe 0.33), short side 0.45% (Sharpe 0.26; positive = its names lagged the market); long share 61%. Raw: long 8.60%, short -7.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.48% | 0.38 | 0.33 |
| mid | 25% | 0.29% | 0.21 | 0.32 |
| high | 35% | 0.41% | 0.44 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.155% | 13.0% | 2328 |
| BLNK@2018-02-14 | BLNK | 0.145% | 12.3% | 336 |
| LC@2014-12-11 | LC | -0.115% | -9.7% | 819 |
| MNK@2013-07-01 | MNK | 0.112% | 9.5% | 1302 |
| TDG@2006-03-15 | TDG | 0.104% | 8.8% | 2517 |
| ITCI@2014-01-31 | ITCI | 0.103% | 8.7% | 1595 |
| MDCO@2004-01-02 |  | 0.100% | 8.4% | 2034 |
| UPWK@2018-10-03 | UPWK | 0.096% | 8.1% | 568 |
| FFIN@2004-01-02 | FFIN | 0.091% | 7.6% | 2517 |
| NGM@2019-04-04 | NGM | 0.076% | 6.4% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00910 | 199.7% | 1.8180% | 15.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00453 | 193.5% | 0.8771% | 7.4% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00734 | -81.2% | -0.5961% | -5.0% | yes |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00590 | -64.1% | 0.3781% | 3.2% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.00759 | 47.8% | -0.3627% | -3.1% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00665 | -49.8% | -0.3311% | -2.8% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.00638 | 48.3% | 0.3080% | 2.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00339 | 87.7% | -0.2973% | -2.5% |  |
| 2018-03-28 | SRNE@2013-10-25 | SRNE | 0.01099 | -27.0% | -0.2965% | -2.5% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00441 | 66.2% | -0.2918% | -2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.44

- Top 1% of name-days: 238% of the gross P&L (34% of the absolute contributions); top 10 names: 84%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 0.86% against 0.96%).
- Against the market: long side 0.23% a year (Sharpe 0.09), short side 0.72% (Sharpe 0.33; positive = its names lagged the market); long share 24%. Raw: long 8.11%, short -7.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 93% | 0.89% | 0.62 | 0.32 |
| mid | 17% | 0.17% | 0.10 | 0.32 |
| high | -10% | -0.10% | -0.08 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXK@2004-01-02 | AXDX | 0.151% | 15.7% | 1302 |
| ASPS@2009-08-10 | ASPS | 0.111% | 11.5% | 2223 |
| ARVN@2018-09-27 | ARVN | 0.108% | 11.2% | 525 |
| REXX@2007-07-25 | REXX | -0.107% | -11.1% | 839 |
| KOD@2018-10-04 | KOD | 0.102% | 10.6% | 504 |
| FFIN@2004-01-02 | FFIN | 0.095% | 9.9% | 2517 |
| MDCA@2004-01-02 | MDCA | 0.095% | 9.9% | 692 |
| MDCO@2004-01-02 |  | 0.089% | 9.3% | 2034 |
| AVII@2004-01-02 | SRPT | 0.081% | 8.4% | 2328 |
| GTHX@2017-05-17 | GTHX | 0.081% | 8.4% | 861 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00783 | 199.7% | 1.5636% | 16.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00580 | 95.1% | 0.5517% | 5.7% |  |
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.00880 | -44.1% | -0.3880% | -4.0% |  |
| 2019-08-07 | ETM@2004-01-02 | ETM | 0.01058 | -36.0% | -0.3807% | -4.0% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00549 | 67.6% | 0.3712% | 3.9% |  |
| 2015-04-27 | VCG@2005-02-09 | WIN | 0.01009 | 35.5% | 0.3582% | 3.7% |  |
| 2019-11-19 | ATNX@2017-06-14 | ATNX | 0.00991 | 35.7% | 0.3535% | 3.7% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00432 | -81.2% | -0.3506% | -3.7% | yes |
| 2017-06-23 | PTLA@2013-05-22 | PTLA | 0.00727 | 46.6% | 0.3386% | 3.5% |  |
| 2020-10-01 | AEL@2004-01-02 | AEL | 0.00746 | 44.1% | 0.3287% | 3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.27 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **23,872**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
