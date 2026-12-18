# r2_ea19_streak_break__fade21_vs

EA19 reversed (overreaction to the break): the first miss after K >= 4 beats scores +min(K, 8)/8, the first beat after K >= 3 misses -min(K, 8)/8, from the release's known session, against 0 for the rest of the universe; held 21 sessions; inverse-volatility sizing.

Family EA, catalogue idea EA19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.75 / 0.75 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.58 / 0.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 134% / 42% / -26% |
| rank IC (1 session ahead), mean | -0.0052 |
| IC information ratio, annualised | -1.01 |
| IC t-stat (Newey-West, 10 lags) | -2.17 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0060 / 1.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.76 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.21 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | -0.04% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.44% / 0.09% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 40% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.37 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.58 | 0.37 |
| residual Sharpe after momentum and reversal | 0.75 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.38 |
| rank IC x 100 | -0.52 | -0.70 |
| IC t-stat | -2.17 | -3.41 |
| P&L t-stat, gross, unsmoothed | 1.76 | 1.24 |
| Sharpe, gross, best-net half-life | 0.39 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | -0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.58 | **0.75** | -0.04 | -0.07 | 0.03 |
| unsmoothed (h0) | 0.58 | 0.75 | -0.04 | -0.07 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.01 | -0.15 | -0.01 | 0.02 | -0.03 | -0.20 | 0.01 | 0.01 | -0.06 | 0.07 | 0.01 | 0.12 | -0.00 | -0.08 | 0.09 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.58 | -0.35% | 1.20% | 9.6% |
| 2 | -0.27 | 0.37 | -0.42% | 0.87% | 6.9% |
| 5 | -0.24 | 0.35 | -0.36% | 0.77% | 6.1% |
| 10 | -0.19 | 0.35 | -0.31% | 0.71% | 5.7% |
| 20 | -0.34 | 0.08 | -0.57% | 0.48% | 3.8% |
| 40 | -0.19 | 0.21 | -0.28% | 0.37% | 3.0% |
| 60 | -0.03 | 0.39 | -0.04% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.52 | -0.39 | -0.48 | -0.38 | -0.35 | -0.33 | -0.23 | -0.41 | -0.35 | -0.50 | -0.34 | -0.18 | -0.11 | -0.12 | -0.01 | -0.13 | -0.18 | -0.14 | -0.26 | -0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.13 | -0.79 | -1.46 | -0.79 | -1.46 | 0.95 | 0.64 |
| 2014 | -0.71 | 0.59 | -0.74 | 0.59 | -0.74 | 1.59 | 1.04 |
| 2015 | -0.06 | 0.59 | -0.51 | 0.59 | -0.51 | 2.05 | 1.61 |
| 2016 | -0.55 | -0.07 | -1.08 | -0.07 | -1.08 | -0.19 | -0.67 |
| 2017 | -1.21 | -0.17 | -1.30 | -0.17 | -1.30 | 0.31 | -0.32 |
| 2018 | -1.06 | -0.06 | -1.12 | -0.06 | -1.12 | 0.80 | 0.33 |
| 2019 | -1.43 | 1.26 | 0.08 | 1.26 | 0.08 | 0.42 | -0.12 |
| 2020 | 0.87 | 2.02 | 1.57 | 2.02 | 1.57 | -0.29 | -0.63 |
| 2021 | -0.24 | 0.25 | -0.64 | 0.25 | -0.64 | -1.28 | -1.74 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.58

- Top 1% of name-days: 134% of the gross P&L (42% of the absolute contributions); top 10 names: -26%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 0.95% against 0.95%).
- Against the market: long side 0.96% a year (Sharpe 0.58), short side 0.01% (Sharpe 0.01; positive = its names lagged the market); long share 99%. Raw: long 3.26%, short -2.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.29% | 0.24 | 0.12 |
| mid | 97% | 0.93% | 0.88 | 0.13 |
| high | -27% | -0.26% | -0.32 | 0.15 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REVG@2017-01-27 | REVG | 0.085% | 8.9% | 288 |
| PBA@2012-04-02 | PBA | -0.075% | -7.8% | 869 |
| RE@2004-01-02 | RE | -0.071% | -7.4% | 1009 |
| VRX@2004-01-02 | BHC | -0.071% | -7.4% | 1009 |
| KNL@2004-12-14 |  | -0.065% | -6.8% | 955 |
| CXO@2007-08-03 | CXO | 0.061% | 6.4% | 893 |
| BA@2004-01-02 | BA | -0.061% | -6.4% | 1009 |
| ERIE@2004-01-02 | ERIE | 0.059% | 6.2% | 1009 |
| YELP@2012-03-02 | YELP | -0.059% | -6.2% | 1009 |
| HOC@2004-01-02 | HFC | -0.057% | -5.9% | 1009 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-24 | TOL@2004-01-02 | TOL | 0.01143 | 39.1% | 0.4466% | 4.7% |  |
| 2020-03-18 | CLHB@2004-01-02 | CLH | 0.01271 | -33.5% | -0.4259% | -4.5% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.00690 | 60.8% | -0.4199% | -4.4% |  |
| 2020-03-16 | GCA@2005-09-23 | EVRI | 0.00680 | -60.5% | -0.4117% | -4.3% |  |
| 2020-03-17 | PCR@2004-01-02 | TPC | -0.00863 | -45.4% | 0.3918% | 4.1% |  |
| 2020-11-04 | LLY@2004-01-02 | LLY | 0.02849 | 13.4% | 0.3830% | 4.0% |  |
| 2020-03-24 | HIBB@2004-01-02 | HIBB | 0.01196 | 31.2% | 0.3737% | 3.9% |  |
| 2020-03-13 | OSUR@2004-01-02 | OSUR | 0.01032 | 35.4% | 0.3650% | 3.8% |  |
| 2020-03-24 | PBA@2012-04-02 | PBA | 0.01018 | 35.4% | 0.3603% | 3.8% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00546 | 65.2% | -0.3555% | -3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.38 | -0.28 | -0.90 |

## Trials

Trials in this window, every evaluation counted: **50,794**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
