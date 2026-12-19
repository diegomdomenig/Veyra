# r2_pa50_share_class_z__exdiv

PA50 with no position in the 5 sessions after an ex-dividend date on which the two classes' dividend yields differ.

Family PX-A, catalogue idea PA50; neutralisation: market; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.43 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.46 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 10% / 105% |
| rank IC (1 session ahead), mean | n/a |
| IC information ratio, annualised | n/a |
| IC t-stat (Newey-West, 10 lags) | n/a |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0148 / 1.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.44 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | -0.68 |
| Sharpe, net of the cost model ($100M) | -3.53 |
| annual return, net of 5 bps | -1.90% |
| daily turnover | 49.3% |
| cost-model cost a year | 40.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.77% / 3.82% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 0% |

## Two neutralisations

Headline: **market** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market+style. Correlation of their daily gross P&L: 0.47.

| metric | **market** (headline) | market+style |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.10 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.45 | 0.10 |
| residual Sharpe after momentum and reversal | 0.43 | -0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.10 |
| rank IC x 100 | n/a | n/a |
| IC t-stat | n/a | n/a |
| P&L t-stat, gross, unsmoothed | 1.44 | 0.31 |
| Sharpe, gross, best-net half-life | 0.45 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.15 |
| best-net half-life | 0 | 0 |
| style R² | 0.01 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.45 | **0.43** | 0.03 | 0.06 | 0.00 |
| unsmoothed (h0) | 0.45 | 0.43 | 0.03 | 0.06 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.01 | 0.02 | 0.00 | 0.00 | 0.04 | 0.03 | -0.06 | 0.02 | -0.04 | 0.02 | 0.00 | 0.01 | -0.01 | 0.01 | 0.01 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.45 | -1.90% | 6.21% | 49.3% |
| 2 | -0.24 | 0.02 | -2.47% | 2.38% | 18.9% |
| 5 | -0.35 | -0.18 | -3.55% | 1.42% | 11.3% |
| 10 | -0.33 | -0.20 | -3.34% | 1.03% | 8.2% |
| 20 | -0.32 | -0.22 | -3.34% | 0.79% | 6.2% |
| 40 | -0.19 | -0.11 | -2.05% | 0.63% | 5.0% |
| 60 | -0.20 | -0.13 | -2.20% | 0.56% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | 0.29 | -0.51 | 0.29 | -0.51 | 0.29 | -0.51 |
| 2013 | nan | -0.69 | -1.45 | -0.69 | -1.45 | -0.69 | -1.45 |
| 2014 | nan | 0.17 | -0.63 | 0.17 | -0.63 | 0.17 | -0.63 |
| 2015 | nan | 0.07 | -0.58 | 0.07 | -0.58 | 0.07 | -0.58 |
| 2016 | nan | -0.67 | -1.39 | -0.67 | -1.39 | -0.67 | -1.39 |
| 2017 | nan | 1.50 | 0.68 | 1.50 | 0.68 | 1.50 | 0.68 |
| 2018 | nan | 1.63 | 1.08 | 1.63 | 1.08 | 1.63 | 1.08 |
| 2019 | nan | 1.29 | 0.66 | 1.29 | 0.66 | 1.29 | 0.66 |
| 2020 | nan | 0.77 | 0.27 | 0.77 | 0.27 | 0.77 | 0.27 |
| 2021 | nan | -0.37 | -0.82 | -0.37 | -0.82 | -0.37 | -0.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.45

- Top 1% of name-days: 55% of the gross P&L (10% of the absolute contributions); top 10 names: 105%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 4.59% against 4.56%).
- Against the market: long side 0.77% a year (Sharpe 0.10), short side 3.82% (Sharpe 0.49; positive = its names lagged the market); long share 17%. Raw: long 8.64%, short -4.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 1.30% | 0.30 | 0.07 |
| mid | 50% | 2.28% | 0.43 | 0.23 |
| high | 22% | 0.99% | 0.11 | 0.70 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| Z@2011-07-20 | Z | 1.616% | 35.4% | 1365 |
| LILAK@2015-07-02 | LILAK | 1.259% | 27.6% | 1238 |
| NWS.A@2004-11-12 |  | 1.186% | 26.0% | 1809 |
| DISCA@2005-07-21 | DISCA | -1.055% | -23.1% | 2427 |
| LBTYK@2005-09-07 | LBTYK | -0.947% | -20.8% | 1824 |
| BRK.B@2004-01-02 | BRK.B | 0.703% | 15.4% | 2517 |
| LGF@2004-01-02 | LGF.A | 0.590% | 12.9% | 1006 |
| UAA@2016-12-07 | UAA | 0.499% | 10.9% | 1027 |
| LMC.B@2004-01-02 |  | 0.494% | 10.8% | 225 |
| LBTYA@2004-06-08 | LBTYA | 0.438% | 9.6% | 693 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-11-07 | Z@2011-07-20 | Z | 0.21827 | -26.9% | -5.8769% | -12.9% |  |
| 2013-09-09 | MOLX@2004-01-02 | MOLX | -0.15699 | 31.7% | -4.9709% | -10.9% |  |
| 2016-11-04 | LILAK@2015-07-02 | LILAK | 0.15899 | -26.9% | -4.2732% | -9.4% |  |
| 2019-02-22 | Z@2011-07-20 | Z | 0.15083 | 26.4% | 3.9772% | 8.7% |  |
| 2021-11-05 | LGF@2004-01-02 | LGF.A | -0.15727 | 22.1% | -3.4697% | -7.6% |  |
| 2020-08-06 | LILAK@2015-07-02 | LILAK | -0.20554 | -15.5% | 3.1803% | 7.0% |  |
| 2019-11-04 | UAA@2016-12-07 | UAA | -0.15866 | -18.9% | 3.0020% | 6.6% |  |
| 2014-11-04 | DISCA@2005-07-21 | DISCA | 0.45210 | -6.6% | -2.9912% | -6.6% |  |
| 2014-07-16 | NWS.A@2004-11-12 | FOXA | -0.43477 | -6.2% | 2.7057% | 5.9% |  |
| 2020-03-16 | HEI@2004-01-02 | HEI | 0.15051 | -16.4% | -2.4651% | -5.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |

## Trials

Trials in this window, every evaluation counted: **84,429**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
