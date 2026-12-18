# r2_ps45_rule201_trigger_daily__1530_exp_f5

__1530_exp with a floor of 5 event names a session.

Family PS, catalogue idea PS45; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.18** |
| Sharpe, gross, unsmoothed | 2.18 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.29 / 2.29 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.19 / 2.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 81% / 52% / 3% |
| rank IC (1 session ahead), mean | -0.0057 |
| IC information ratio, annualised | -0.67 |
| IC t-stat (Newey-West, 10 lags) | -1.74 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0045 / 0.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 6.95 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 2.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.21 |
| Sharpe, net, traded one session later | -1.85 |
| Sharpe, net of the cost model ($100M) | -15.19 |
| annual return, net of 5 bps | 1.32% |
| daily turnover | 97.3% |
| cost-model cost a year | 142.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.13% / 13.86% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 60% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.18 | 1.95 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.18 | 1.95 |
| residual Sharpe after momentum and reversal | 2.29 | 2.13 |
| Sharpe, gross, returns clipped at ±30% | 2.19 | 1.97 |
| rank IC x 100 | -0.57 | -0.08 |
| IC t-stat | -1.74 | -0.33 |
| P&L t-stat, gross, unsmoothed | 6.95 | 6.32 |
| Sharpe, gross, best-net half-life | 2.18 | 1.95 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.57 |
| best-net half-life | 0 | 0 |
| style R² | 0.04 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.18 | **2.29** | -0.01 | -0.20 | 0.01 |
| unsmoothed (h0) | 2.18 | 2.29 | -0.01 | -0.20 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.06 | -0.08 | -0.02 | 0.07 | -0.08 | -0.00 | 0.12 | -0.00 | -0.02 | -0.02 | -0.02 | 0.03 | -0.03 | -0.01 | 0.04 | 0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.21 | 2.18 | 1.32% | 12.26% | 97.3% |
| 2 | -0.07 | 0.82 | -0.32% | 4.10% | 32.5% |
| 5 | -0.10 | 0.45 | -0.44% | 2.07% | 16.4% |
| 10 | -0.28 | 0.12 | -1.12% | 1.35% | 10.7% |
| 20 | -0.29 | 0.03 | -1.16% | 1.02% | 8.1% |
| 40 | -0.23 | 0.04 | -0.96% | 0.86% | 6.8% |
| 60 | -0.20 | 0.05 | -0.84% | 0.82% | 6.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.57 | -0.46 | -0.50 | -0.69 | -0.56 | -0.70 | -0.50 | -0.57 | -0.56 | -0.38 | -0.81 | -0.31 | -0.47 | -0.95 | -0.89 | -0.45 | -0.60 | -0.18 | -0.61 | -0.52 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.58 | 2.52 | 0.27 | 2.52 | 0.27 | 2.52 | 0.27 |
| 2013 | 0.08 | 2.19 | 0.47 | 2.19 | 0.47 | 2.19 | 0.47 |
| 2014 | -0.04 | 3.25 | 1.53 | 3.25 | 1.53 | 3.25 | 1.53 |
| 2015 | -1.73 | 3.47 | 1.68 | 3.47 | 1.68 | 3.47 | 1.68 |
| 2016 | 0.85 | 0.93 | -1.53 | 0.93 | -1.53 | 0.93 | -1.53 |
| 2017 | -0.70 | 1.88 | -0.12 | 1.88 | -0.12 | 1.88 | -0.12 |
| 2018 | 0.33 | 3.36 | 0.95 | 3.36 | 0.95 | 3.36 | 0.95 |
| 2019 | 0.49 | 2.87 | 0.87 | 2.87 | 0.87 | 2.87 | 0.87 |
| 2020 | -0.64 | 0.85 | -1.10 | 0.85 | -1.10 | 0.85 | -1.10 |
| 2021 | -2.70 | 1.01 | -0.72 | 1.01 | -0.72 | 1.01 | -0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.18

- Top 1% of name-days: 81% of the gross P&L (52% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 2.19 (return a year 13.25% against 13.73%).
- Against the market: long side -0.13% a year (Sharpe -0.05), short side 13.86% (Sharpe 1.89; positive = its names lagged the market); long share -1%. Raw: long 3.72%, short 10.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 6.68% | 1.65 | 0.22 |
| mid | 36% | 5.00% | 1.32 | 0.22 |
| high | 15% | 2.05% | 0.60 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZFGN@2014-06-19 | ZFGN | 0.524% | 3.8% | 191 |
| OSTK@2004-01-02 | OSTK | 0.352% | 2.6% | 1358 |
| TGI@2004-01-02 | TGI | -0.298% | -2.2% | 1541 |
| AVEO@2010-03-12 | AVEO | 0.289% | 2.1% | 186 |
| VHC@2007-12-26 | VHC | 0.276% | 2.0% | 435 |
| VRX@2004-01-02 | BHC | -0.271% | -2.0% | 1578 |
| CY@2004-01-02 |  | -0.254% | -1.9% | 1247 |
| CLVS@2011-11-16 | CLVS | 0.250% | 1.8% | 1223 |
| NLNK@2011-11-11 | NLNK | -0.250% | -1.8% | 638 |
| ANV@2007-05-10 | ANV | -0.231% | -1.7% | 220 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | -0.05721 | -60.6% | 3.4655% | 2.5% |  |
| 2020-03-10 | CY@2004-01-02 | CY | -0.05331 | 48.9% | -2.6061% | -1.9% |  |
| 2019-06-11 | CBAY@2014-06-20 | CBAY | -0.05729 | -45.4% | 2.6035% | 1.9% |  |
| 2020-03-17 | XNCR@2013-12-03 | XNCR | -0.06206 | 37.7% | -2.3427% | -1.7% |  |
| 2021-06-30 | CVM@2004-01-02 | CVM | -0.06668 | -32.3% | 2.1568% | 1.6% |  |
| 2014-10-16 | NLNK@2011-11-11 | NLNK | -0.08071 | 25.3% | -2.0399% | -1.5% |  |
| 2020-05-27 | TGI@2004-01-02 | TGI | -0.06576 | 30.7% | -2.0171% | -1.5% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | -0.03641 | -50.7% | 1.8462% | 1.3% |  |
| 2014-09-18 | VHC@2007-12-26 | VHC | -0.05653 | -29.5% | 1.6691% | 1.2% |  |
| 2013-05-02 | AVEO@2010-03-12 | AVEO | -0.03350 | -49.6% | 1.6625% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.54 | -0.45 | -0.46 |

## Trials

Trials in this window, every evaluation counted: **47,616**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
