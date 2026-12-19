# r2_pa50_share_class_z__vw1530

PA50 on VWAP: the ratio of the two lines' 09:30-15:30 VWAPs of t against the 63-session mean and sd of the session-VWAP ratio.

Family PX-A, catalogue idea PA50; neutralisation: market; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.57 / 0.57 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.61 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 26% / 10% / 83% |
| rank IC (1 session ahead), mean | n/a |
| IC information ratio, annualised | n/a |
| IC t-stat (Newey-West, 10 lags) | n/a |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0173 / 2.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.97 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.08 |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -2.66 |
| annual return, net of 5 bps | 0.78% |
| daily turnover | 41.1% |
| cost-model cost a year | 33.57% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.07% / 4.16% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 0% |

## Two neutralisations

Headline: **market** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market+style. Correlation of their daily gross P&L: 0.44.

| metric | **market** (headline) | market+style |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.41 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.61 | 0.41 |
| residual Sharpe after momentum and reversal | 0.57 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.41 |
| rank IC x 100 | n/a | n/a |
| IC t-stat | n/a | n/a |
| P&L t-stat, gross, unsmoothed | 1.97 | 1.43 |
| Sharpe, gross, best-net half-life | 0.61 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.20 |
| best-net half-life | 0 | 0 |
| style R² | 0.01 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.61 | **0.57** | 0.07 | 0.07 | 0.00 |
| unsmoothed (h0) | 0.61 | 0.57 | 0.07 | 0.07 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.00 | -0.00 | 0.03 | 0.01 | 0.01 | 0.06 | -0.05 | 0.05 | -0.02 | 0.01 | 0.01 | -0.01 | -0.01 | 0.02 | 0.01 | -0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.08 | 0.61 | 0.78% | 5.18% | 41.1% |
| 2 | -0.14 | 0.09 | -1.46% | 2.10% | 16.7% |
| 5 | -0.27 | -0.12 | -2.90% | 1.34% | 10.7% |
| 10 | -0.25 | -0.13 | -2.64% | 1.00% | 8.0% |
| 20 | -0.29 | -0.19 | -3.07% | 0.78% | 6.2% |
| 40 | -0.25 | -0.16 | -2.62% | 0.64% | 5.1% |
| 60 | -0.29 | -0.21 | -3.09% | 0.57% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | 0.66 | -0.03 | 0.66 | -0.03 | 0.66 | -0.03 |
| 2013 | nan | -0.58 | -1.06 | -0.58 | -1.06 | -0.58 | -1.06 |
| 2014 | nan | 0.10 | -0.50 | 0.10 | -0.50 | 0.10 | -0.50 |
| 2015 | nan | -0.09 | -0.60 | -0.09 | -0.60 | -0.09 | -0.60 |
| 2016 | nan | -0.17 | -0.77 | -0.17 | -0.77 | -0.17 | -0.77 |
| 2017 | nan | 1.12 | 0.45 | 1.12 | 0.45 | 1.12 | 0.45 |
| 2018 | nan | 1.87 | 1.35 | 1.87 | 1.35 | 1.87 | 1.35 |
| 2019 | nan | 1.08 | 0.56 | 1.08 | 0.56 | 1.08 | 0.56 |
| 2020 | nan | 1.65 | 1.20 | 1.65 | 1.20 | 1.65 | 1.20 |
| 2021 | nan | 0.06 | -0.34 | 0.06 | -0.34 | 0.06 | -0.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.61

- Top 1% of name-days: 26% of the gross P&L (10% of the absolute contributions); top 10 names: 83%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 6.25% against 6.21%).
- Against the market: long side 2.07% a year (Sharpe 0.27), short side 4.16% (Sharpe 0.51; positive = its names lagged the market); long share 33%. Raw: long 9.93%, short -3.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 1.98% | 0.44 | 0.07 |
| mid | 24% | 1.50% | 0.26 | 0.23 |
| high | 44% | 2.73% | 0.31 | 0.70 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| Z@2011-07-20 | Z | 1.607% | 25.9% | 1365 |
| LILAK@2015-07-02 | LILAK | 1.098% | 17.7% | 1221 |
| BRK.B@2004-01-02 | BRK.B | 0.948% | 15.3% | 2517 |
| CMCSA@2004-01-02 | CMCSA | -0.901% | -14.5% | 994 |
| LGF@2004-01-02 | LGF.A | 0.798% | 12.9% | 1006 |
| NWS.A@2004-11-12 |  | 0.613% | 9.9% | 1566 |
| MOLX@2004-01-02 |  | -0.601% | -9.7% | 487 |
| HEI@2004-01-02 | HEI | 0.547% | 8.8% | 656 |
| LBTYA@2004-06-08 | LBTYA | 0.530% | 8.5% | 693 |
| LMC.B@2004-01-02 |  | 0.487% | 7.8% | 224 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-09-09 | MOLX@2004-01-02 | MOLX | -0.25662 | 31.7% | -8.1256% | -13.1% |  |
| 2016-11-04 | LILAK@2015-07-02 | LILAK | 0.16056 | -26.9% | -4.3156% | -7.0% |  |
| 2019-02-22 | Z@2011-07-20 | Z | 0.15359 | 26.4% | 4.0502% | 6.5% |  |
| 2020-08-06 | LILAK@2015-07-02 | LILAK | -0.21186 | -15.5% | 3.2780% | 5.3% |  |
| 2014-07-16 | NWS.A@2004-11-12 | FOXA | -0.50000 | -6.2% | 3.1117% | 5.0% |  |
| 2019-11-04 | UAA@2016-12-07 | UAA | -0.16342 | -18.9% | 3.0922% | 5.0% |  |
| 2017-02-16 | LILAK@2015-07-02 | LILAK | -0.17991 | 16.8% | -3.0246% | -4.9% |  |
| 2021-11-05 | LGF@2004-01-02 | LGF.A | -0.13380 | 22.1% | -2.9519% | -4.8% |  |
| 2020-03-16 | HEI@2004-01-02 | HEI | 0.17438 | -16.4% | -2.8559% | -4.6% |  |
| 2012-06-26 | NWS.A@2004-11-12 | NWSA | -0.32886 | 8.3% | -2.7425% | -4.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |

## Trials

Trials in this window, every evaluation counted: **84,506**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
