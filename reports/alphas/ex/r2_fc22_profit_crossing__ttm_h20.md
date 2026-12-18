# r2_fc22_profit_crossing__ttm_h20

net_income_ttm crossing zero with the quarter's net_income_q of the new sign, dated at the 10-Q; score +-min(|net_income_ttm| / assets[1] / 0.04, 1); held 20 sessions; other universe names 0; no position on sessions with fewer than 30 live events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.54 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.54 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -3% / 45% / 33% |
| rank IC (1 session ahead), mean | -0.0026 |
| IC information ratio, annualised | -0.45 |
| IC t-stat (Newey-West, 10 lags) | -0.91 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0134 / 2.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.91 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.01 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -2.32 |
| annual return, net of 5 bps | -0.01% |
| daily turnover | 7.9% |
| cost-model cost a year | 6.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / 0.67% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.52 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.58 | 0.52 |
| residual Sharpe after momentum and reversal | 0.54 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.49 |
| rank IC x 100 | -0.26 | -0.06 |
| IC t-stat | -0.91 | -0.25 |
| P&L t-stat, gross, unsmoothed | 1.91 | 1.67 |
| Sharpe, gross, best-net half-life | 0.58 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | 0.03 |
| best-net half-life | 0 | 0 |
| style R² | 0.08 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.58 | **0.54** | 0.11 | -0.03 | 0.07 |
| unsmoothed (h0) | 0.58 | 0.54 | 0.11 | -0.03 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.09 | -0.02 | 0.03 | 0.00 | -0.05 | 0.23 | 0.04 | 0.03 | 0.09 | -0.09 | -0.09 | -0.03 | -0.02 | 0.10 | 0.08 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.01 | 0.58 | -0.01% | 1.00% | 7.9% |
| 2 | -0.17 | 0.28 | -0.34% | 0.79% | 6.3% |
| 5 | -0.30 | 0.10 | -0.65% | 0.75% | 5.9% |
| 10 | -0.29 | 0.10 | -0.69% | 0.76% | 6.0% |
| 20 | -0.35 | -0.02 | -1.00% | 0.71% | 5.6% |
| 40 | -0.50 | -0.25 | -1.35% | 0.43% | 3.4% |
| 60 | -0.47 | -0.22 | -1.25% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.26 | -0.23 | 0.05 | 0.15 | 0.06 | -0.07 | -0.10 | 0.06 | 0.17 | 0.00 | 0.05 | -0.08 | -0.23 | -0.19 | -0.21 | -0.35 | -0.34 | -0.38 | -0.38 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.31 | 0.42 | -0.15 | 0.42 | -0.15 | 0.42 | -0.15 |
| 2013 | 0.64 | 0.23 | -0.61 | 0.23 | -0.61 | 0.23 | -0.61 |
| 2014 | -0.57 | 0.56 | -0.04 | 0.56 | -0.04 | 0.56 | -0.04 |
| 2015 | -1.64 | 0.77 | 0.24 | 0.77 | 0.24 | 0.77 | 0.24 |
| 2016 | 0.42 | 0.87 | 0.29 | 0.87 | 0.29 | 0.87 | 0.29 |
| 2017 | 0.17 | 1.13 | 0.45 | 1.13 | 0.45 | 1.13 | 0.45 |
| 2018 | 0.16 | 1.42 | 0.73 | 1.42 | 0.73 | 1.42 | 0.73 |
| 2019 | -0.29 | 1.85 | 1.26 | 1.85 | 1.26 | 1.85 | 1.26 |
| 2020 | -0.47 | -0.51 | -0.97 | -0.51 | -0.97 | -0.51 | -0.97 |
| 2021 | 0.32 | 0.05 | -0.73 | 0.05 | -0.73 | 0.05 | -0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.58

- Top 1% of name-days: -3% of the gross P&L (45% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 0.99% against 1.07%).
- Against the market: long side 0.38% a year (Sharpe 0.22), short side 0.67% (Sharpe 0.30; positive = its names lagged the market); long share 36%. Raw: long 2.33%, short -1.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | -0.06% | -0.04 | 0.12 |
| mid | 83% | 0.88% | 0.64 | 0.12 |
| high | 23% | 0.25% | 0.28 | 0.11 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | 0.131% | 12.3% | 861 |
| PBF@2012-12-13 | PBF | -0.127% | -11.9% | 675 |
| CCw@2015-06-19 | CC | 0.095% | 8.9% | 495 |
| CZR@2012-02-08 |  | -0.092% | -8.6% | 609 |
| FLOWw@2015-09-14 | FLOW | 0.091% | 8.5% | 476 |
| HAL@2004-01-02 | HAL | 0.086% | 8.0% | 861 |
| FSLR@2006-11-17 | FSLR | 0.084% | 7.8% | 861 |
| X@2004-01-02 | X | 0.083% | 7.8% | 861 |
| SPWRA@2008-09-30 | SPWR | -0.083% | -7.8% | 815 |
| MBI@2004-01-02 | MBI | 0.082% | 7.7% | 861 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-08 | CODX@2017-07-12 | CODX | 0.01706 | 42.0% | 0.7162% | 6.7% |  |
| 2015-05-15 | NYLD@2013-07-17 | NYLD | -0.01308 | -48.8% | 0.6382% | 6.0% |  |
| 2012-05-31 | END@2004-06-15 | END | -0.00898 | 70.5% | -0.6327% | -5.9% |  |
| 2014-05-16 | WWE@2004-01-02 | WWE | -0.01148 | -43.5% | 0.4988% | 4.7% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | 0.00932 | 46.8% | 0.4366% | 4.1% |  |
| 2020-03-13 | PBF@2012-12-13 | PBF | 0.00866 | 48.3% | 0.4180% | 3.9% |  |
| 2020-03-24 | AMHC@2004-01-02 | TVTY | -0.01262 | 32.2% | -0.4061% | -3.8% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.00659 | -61.3% | 0.4034% | 3.8% |  |
| 2017-12-06 | TROX@2012-06-18 | TROX | -0.01462 | -27.0% | 0.3950% | 3.7% |  |
| 2020-03-24 | BHFWV@2017-07-17 | BHF | -0.01256 | 29.3% | -0.3679% | -3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | 0.01 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **69,372**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
