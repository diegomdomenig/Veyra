# r2_pa50_share_class_z__1530

PA50 with the current ratio at the 15:30 snapshot of t (both lines), against the 63-session mean and sd of the close ratio to t-1.

Family PX-A, catalogue idea PA50; neutralisation: market; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.72 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.77 / 0.77 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 24% / 10% / 83% |
| rank IC (1 session ahead), mean | n/a |
| IC information ratio, annualised | n/a |
| IC t-stat (Newey-West, 10 lags) | n/a |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0210 / 2.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.45 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -2.46 |
| annual return, net of 5 bps | 2.58% |
| daily turnover | 41.0% |
| cost-model cost a year | 33.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.76% / 5.28% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 0% |

## Two neutralisations

Headline: **market** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market+style. Correlation of their daily gross P&L: 0.47.

| metric | **market** (headline) | market+style |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.34 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.76 | 0.34 |
| residual Sharpe after momentum and reversal | 0.72 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.34 |
| rank IC x 100 | n/a | n/a |
| IC t-stat | n/a | n/a |
| P&L t-stat, gross, unsmoothed | 2.45 | 1.24 |
| Sharpe, gross, best-net half-life | 0.76 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.14 |
| best-net half-life | 0 | 0 |
| style R² | 0.02 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.76 | **0.72** | 0.08 | 0.09 | 0.01 |
| unsmoothed (h0) | 0.76 | 0.72 | 0.08 | 0.09 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.01 | -0.01 | 0.03 | 0.00 | 0.00 | 0.08 | -0.06 | 0.05 | -0.02 | 0.01 | 0.01 | -0.00 | 0.00 | 0.02 | 0.02 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.25 | 0.76 | 2.58% | 5.17% | 41.0% |
| 2 | -0.06 | 0.16 | -0.63% | 2.07% | 16.4% |
| 5 | -0.24 | -0.09 | -2.57% | 1.33% | 10.5% |
| 10 | -0.23 | -0.11 | -2.42% | 0.99% | 7.9% |
| 20 | -0.26 | -0.16 | -2.78% | 0.77% | 6.1% |
| 40 | -0.23 | -0.15 | -2.52% | 0.63% | 5.0% |
| 60 | -0.28 | -0.20 | -3.04% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | 0.46 | -0.21 | 0.46 | -0.21 | 0.46 | -0.21 |
| 2013 | nan | -0.51 | -1.00 | -0.51 | -1.00 | -0.51 | -1.00 |
| 2014 | nan | 0.33 | -0.26 | 0.33 | -0.26 | 0.33 | -0.26 |
| 2015 | nan | 0.22 | -0.30 | 0.22 | -0.30 | 0.22 | -0.30 |
| 2016 | nan | 0.25 | -0.36 | 0.25 | -0.36 | 0.25 | -0.36 |
| 2017 | nan | 1.38 | 0.72 | 1.38 | 0.72 | 1.38 | 0.72 |
| 2018 | nan | 2.34 | 1.81 | 2.34 | 1.81 | 2.34 | 1.81 |
| 2019 | nan | 1.45 | 0.96 | 1.45 | 0.96 | 1.45 | 0.96 |
| 2020 | nan | 1.37 | 0.96 | 1.37 | 0.96 | 1.37 | 0.96 |
| 2021 | nan | 0.01 | -0.35 | 0.01 | -0.35 | 0.01 | -0.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.76

- Top 1% of name-days: 24% of the gross P&L (10% of the absolute contributions); top 10 names: 83%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 8.04% against 8.00%).
- Against the market: long side 2.76% a year (Sharpe 0.36), short side 5.28% (Sharpe 0.63; positive = its names lagged the market); long share 34%. Raw: long 10.60%, short -2.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 1.75% | 0.40 | 0.07 |
| mid | 18% | 1.45% | 0.26 | 0.23 |
| high | 60% | 4.80% | 0.53 | 0.70 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| Z@2011-07-20 | Z | 2.583% | 32.3% | 1365 |
| BRK.B@2004-01-02 | BRK.B | 0.990% | 12.4% | 2517 |
| LGF@2004-01-02 | LGF.A | 0.865% | 10.8% | 1006 |
| UAA@2016-12-07 | UAA | 0.792% | 9.9% | 1027 |
| NWS.A@2004-11-12 |  | 0.792% | 9.9% | 1566 |
| CMCSA@2004-01-02 | CMCSA | -0.780% | -9.7% | 994 |
| LILAK@2015-07-02 | LILAK | 0.751% | 9.4% | 1221 |
| LBTYA@2004-06-08 | LBTYA | 0.697% | 8.7% | 693 |
| MOLX@2004-01-02 |  | -0.596% | -7.4% | 487 |
| HEI@2004-01-02 | HEI | 0.563% | 7.0% | 656 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-09-09 | MOLX@2004-01-02 | MOLX | -0.23846 | 31.7% | -7.5505% | -9.4% |  |
| 2016-11-04 | LILAK@2015-07-02 | LILAK | 0.14998 | -26.9% | -4.0311% | -5.0% |  |
| 2019-11-04 | UAA@2016-12-07 | UAA | -0.20890 | -18.9% | 3.9528% | 4.9% |  |
| 2020-02-20 | Z@2011-07-20 | Z | 0.20790 | 16.8% | 3.4962% | 4.4% |  |
| 2017-02-16 | LILAK@2015-07-02 | LILAK | -0.20706 | 16.8% | -3.4810% | -4.4% |  |
| 2021-11-05 | LGF@2004-01-02 | LGF.A | -0.15145 | 22.1% | -3.3412% | -4.2% |  |
| 2019-02-22 | Z@2011-07-20 | Z | 0.12425 | 26.4% | 3.2764% | 4.1% |  |
| 2014-07-16 | NWS.A@2004-11-12 | FOXA | -0.49854 | -6.2% | 3.1026% | 3.9% |  |
| 2020-08-06 | LILAK@2015-07-02 | LILAK | -0.19914 | -15.5% | 3.0812% | 3.9% |  |
| 2021-11-03 | Z@2011-07-20 | Z | -0.12259 | -24.9% | 3.0549% | 3.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |

## Trials

Trials in this window, every evaluation counted: **84,478**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
