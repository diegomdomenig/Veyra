# r2_pa50_share_class_z

Share-class pairs (same cik, both members, 126-session return correlation >= 0.90): minus the 63-session z of the log price ratio of the two lines on the more liquid line A, plus it on B; bars to t-1.

Family PX-A, catalogue idea PA50; neutralisation: market; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.38 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.41 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 10% / 93% |
| rank IC (1 session ahead), mean | n/a |
| IC information ratio, annualised | n/a |
| IC t-stat (Newey-West, 10 lags) | n/a |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0140 / 1.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.29 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | -2.20% |
| daily turnover | 5.0% |
| cost-model cost a year | 2.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.62% / -0.70% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 0% |

## Two neutralisations

Headline: **market** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market+style. Correlation of their daily gross P&L: 0.27.

| metric | **market** (headline) | market+style |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.13 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.41 | 0.13 |
| residual Sharpe after momentum and reversal | 0.38 | 0.00 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.13 |
| rank IC x 100 | n/a | n/a |
| IC t-stat | n/a | n/a |
| P&L t-stat, gross, unsmoothed | 1.29 | 0.42 |
| Sharpe, gross, best-net half-life | -0.12 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.11 |
| best-net half-life | 40 | 0 |
| style R² | 0.02 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.41 | **0.38** | 0.03 | 0.06 | 0.00 |
| unsmoothed (h0) | 0.41 | 0.38 | 0.03 | 0.06 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.04 | 0.00 | 0.02 | -0.00 | 0.04 | 0.06 | -0.07 | 0.04 | -0.00 | 0.03 | 0.03 | 0.02 | 0.01 | 0.04 | 0.02 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.23 | 0.41 | -2.29% | 6.13% | 48.6% |
| 2 | -0.27 | -0.02 | -2.75% | 2.30% | 18.3% |
| 5 | -0.36 | -0.20 | -3.71% | 1.42% | 11.3% |
| 10 | -0.34 | -0.21 | -3.47% | 1.03% | 8.2% |
| 20 | -0.33 | -0.23 | -3.50% | 0.79% | 6.2% |
| 40 | -0.20 | -0.12 | -2.20% | 0.63% | 5.0% |
| 60 | -0.22 | -0.15 | -2.39% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | 0.20 | -0.57 | 0.20 | -0.57 | -0.96 | -1.04 |
| 2013 | nan | -0.41 | -1.15 | -0.41 | -1.15 | -0.34 | -0.44 |
| 2014 | nan | 0.01 | -0.76 | 0.01 | -0.76 | -0.61 | -0.72 |
| 2015 | nan | -0.23 | -0.86 | -0.23 | -0.86 | -1.53 | -1.62 |
| 2016 | nan | -0.67 | -1.39 | -0.67 | -1.39 | -0.42 | -0.51 |
| 2017 | nan | 1.50 | 0.68 | 1.50 | 0.68 | 1.01 | 0.92 |
| 2018 | nan | 1.60 | 1.05 | 1.60 | 1.05 | 0.60 | 0.51 |
| 2019 | nan | 1.28 | 0.66 | 1.28 | 0.66 | 0.44 | 0.36 |
| 2020 | nan | 0.67 | 0.17 | 0.67 | 0.17 | 0.14 | 0.07 |
| 2021 | nan | -0.42 | -0.87 | -0.42 | -0.87 | -0.16 | -0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.41

- Top 1% of name-days: 50% of the gross P&L (10% of the absolute contributions); top 10 names: 93%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 4.11% against 4.09%).
- Against the market: long side 0.64% a year (Sharpe 0.08), short side 3.47% (Sharpe 0.45; positive = its names lagged the market); long share 16%. Raw: long 8.51%, short -4.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 1.31% | 0.31 | 0.07 |
| mid | 55% | 2.24% | 0.42 | 0.23 |
| high | 13% | 0.53% | 0.06 | 0.70 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| Z@2011-07-20 | Z | 1.608% | 39.3% | 1365 |
| LILAK@2015-07-02 | LILAK | 1.259% | 30.8% | 1238 |
| NWS.A@2004-11-12 |  | 1.021% | 25.0% | 1809 |
| LBTYK@2005-09-07 | LBTYK | -0.916% | -22.4% | 1824 |
| DISCA@2005-07-21 | DISCA | -0.789% | -19.3% | 2427 |
| CMCSA@2004-01-02 | CMCSA | -0.732% | -17.9% | 995 |
| BRK.B@2004-01-02 | BRK.B | 0.730% | 17.9% | 2517 |
| LGF@2004-01-02 | LGF.A | 0.599% | 14.7% | 1006 |
| UAA@2016-12-07 | UAA | 0.509% | 12.5% | 1027 |
| LMC.B@2004-01-02 |  | 0.492% | 12.0% | 225 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-11-07 | Z@2011-07-20 | Z | 0.21827 | -26.9% | -5.8769% | -14.4% |  |
| 2013-09-09 | MOLX@2004-01-02 | MOLX | -0.15699 | 31.7% | -4.9709% | -12.2% |  |
| 2016-11-04 | LILAK@2015-07-02 | LILAK | 0.15899 | -26.9% | -4.2732% | -10.5% |  |
| 2019-02-22 | Z@2011-07-20 | Z | 0.15083 | 26.4% | 3.9772% | 9.7% |  |
| 2021-11-05 | LGF@2004-01-02 | LGF.A | -0.15727 | 22.1% | -3.4697% | -8.5% |  |
| 2020-08-06 | LILAK@2015-07-02 | LILAK | -0.20554 | -15.5% | 3.1803% | 7.8% |  |
| 2019-11-04 | UAA@2016-12-07 | UAA | -0.15866 | -18.9% | 3.0020% | 7.4% |  |
| 2014-11-04 | DISCA@2005-07-21 | DISCA | 0.45210 | -6.6% | -2.9912% | -7.3% |  |
| 2014-07-16 | NWS.A@2004-11-12 | FOXA | -0.43477 | -6.2% | 2.7057% | 6.6% |  |
| 2020-03-16 | HEI@2004-01-02 | HEI | 0.15051 | -16.4% | -2.4651% | -6.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |

## Trials

Trials in this window, every evaluation counted: **84,233**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
