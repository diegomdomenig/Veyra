# r2_in1_buy_scaled__ctr1_z_h20

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; signed size ln((1 + bps) / (1 + centre)), centre 1 bp, decayed over 20 sessions, z-scored.

Family IN, catalogue idea IN1; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.22** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.25 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.32 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -239% / 38% / -35% |
| rank IC (1 session ahead), mean | 0.0096 |
| IC information ratio, annualised | 1.19 |
| IC t-stat (Newey-West, 10 lags) | 1.85 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | -0.0009 / -0.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.30 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.70 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.70 |
| Sharpe, net, traded one session later | -0.92 |
| Sharpe, net of the cost model ($100M) | -3.37 |
| annual return, net of 5 bps | -1.85% |
| daily turnover | 17.3% |
| cost-model cost a year | 9.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.46% / -0.85% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | -0.03 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.22 | -0.03 |
| residual Sharpe after momentum and reversal | 0.25 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.32 | 0.01 |
| rank IC x 100 | 0.96 | -0.06 |
| IC t-stat | 1.85 | -0.18 |
| P&L t-stat, gross, unsmoothed | 0.30 | -0.05 |
| Sharpe, gross, best-net half-life | 0.22 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.70 | -0.66 |
| best-net half-life | 0 | 0 |
| style R² | 0.10 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.22 | **0.25** | -0.06 | -0.00 | 0.01 |
| unsmoothed (h0) | 0.22 | 0.25 | -0.06 | -0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.13 | 0.14 | 0.07 | 0.01 | 0.13 | -0.12 | 0.02 | 0.13 | -0.10 | -0.08 | -0.15 | -0.25 | -0.15 | 0.04 | 0.10 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.70 | 0.22 | -1.85% | 2.18% | 17.3% |
| 2 | -0.86 | -0.18 | -2.24% | 1.52% | 12.1% |
| 5 | -0.92 | -0.36 | -2.33% | 1.16% | 9.2% |
| 10 | -0.90 | -0.43 | -2.13% | 0.86% | 6.8% |
| 20 | -1.06 | -0.66 | -2.32% | 0.63% | 5.0% |
| 40 | -1.27 | -0.91 | -2.63% | 0.48% | 3.8% |
| 60 | -1.32 | -0.98 | -2.69% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.96 | 0.98 | 0.99 | 0.89 | 0.82 | 0.79 | 0.83 | 0.69 | 0.71 | 0.65 | 0.54 | 0.60 | 0.62 | 0.59 | 0.66 | 0.67 | 0.62 | 0.70 | 0.71 | 0.82 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 1.07 | -0.91 | -1.79 | -0.91 | -1.79 | -0.91 | -1.79 |
| 2023 | 0.85 | 1.53 | 0.55 | 1.53 | 0.55 | 1.53 | 0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.22

- Top 1% of name-days: -239% of the gross P&L (38% of the absolute contributions); top 10 names: -35%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.83% against 0.58%).
- Against the market: long side 1.46% a year (Sharpe 0.48), short side -0.85% (Sharpe -0.31; positive = its names lagged the market); long share 242%. Raw: long 2.36%, short -1.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 81% | 0.47% | 0.23 | 0.33 |
| mid | 97% | 0.57% | 0.29 | 0.30 |
| high | -78% | -0.46% | -0.28 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RCII@2004-01-02 | UPBD | -0.692% | -118.3% | 501 |
| GMHI@2019-03-25 | LAZR | 0.462% | 79.0% | 400 |
| AEHR@2004-01-02 | AEHR | 0.371% | 63.4% | 501 |
| CTRN@2005-05-18 | CTRN | -0.355% | -60.7% | 501 |
| EVA@2015-04-29 | EVA | 0.340% | 58.1% | 378 |
| SIX@2010-06-21 | SIX | -0.335% | -57.3% | 501 |
| NGM@2019-04-04 | NGM | 0.307% | 52.5% | 291 |
| PLAY@2014-10-10 | PLAY | 0.305% | 52.2% | 501 |
| AAOI@2013-09-26 | AAOI | -0.305% | -52.1% | 82 |
| CVNA@2017-04-28 | CVNA | -0.302% | -51.6% | 481 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-01-09 | NSTG@2013-06-26 | NSTG | 0.01931 | 25.9% | 0.5009% | 43.1% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00594 | -80.4% | -0.4774% | -41.1% | yes |
| 2022-10-28 | NGM@2019-04-04 | NGM | 0.02667 | 17.4% | 0.4630% | 39.8% |  |
| 2022-12-07 | CVNA@2017-04-28 | CVNA | 0.00976 | -42.9% | -0.4187% | -36.0% |  |
| 2022-11-10 | CVNA@2017-04-28 | CVNA | 0.01047 | 31.6% | 0.3312% | 28.5% |  |
| 2023-10-16 | OSTK@2004-01-02 | OSTK | 0.02174 | 14.8% | 0.3228% | 27.8% |  |
| 2022-12-08 | CVNA@2017-04-28 | CVNA | 0.00972 | 29.5% | 0.2869% | 24.7% |  |
| 2022-10-21 | BANF@2004-01-05 | BANF | -0.02696 | 10.4% | -0.2805% | -24.1% |  |
| 2023-09-12 | VSPR@2020-11-24 | SKIN | 0.01091 | 23.6% | 0.2573% | 22.1% |  |
| 2023-10-18 | AEHR@2004-01-02 | AEHR | -0.02473 | -10.0% | 0.2462% | 21.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.11 | 0.57 | 0.72 |

## Trials

Trials in this window, every evaluation counted: **3,018**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
