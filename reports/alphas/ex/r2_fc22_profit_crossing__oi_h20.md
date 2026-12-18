# r2_fc22_profit_crossing__oi_h20

op_income_ttm crossing zero, dated at the 10-Q; score +-min(|op_income_ttm| / assets[1] / 0.04, 1); held 20 sessions; other universe names 0; no position on sessions with fewer than 30 live events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.58 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.57 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 85% / 46% / 22% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.09 |
| IC t-stat (Newey-West, 10 lags) | -0.15 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0194 / 2.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.40 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | 0.98% |
| daily turnover | 5.2% |
| cost-model cost a year | 3.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.58% / 1.26% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 26% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.48 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.50 | 0.28 |
| residual Sharpe after momentum and reversal | 0.58 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.47 |
| rank IC x 100 | -0.05 | -0.33 |
| IC t-stat | -0.15 | -1.04 |
| P&L t-stat, gross, unsmoothed | 1.40 | 0.81 |
| Sharpe, gross, best-net half-life | 0.57 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.26 |
| best-net half-life | 20 | 20 |
| style R² | 0.10 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.57 | **0.58** | 0.18 | -0.09 | 0.08 |
| unsmoothed (h0) | 0.50 | 0.49 | 0.10 | -0.04 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.11 | -0.01 | 0.04 | -0.02 | -0.08 | 0.23 | 0.10 | 0.02 | 0.11 | -0.06 | -0.13 | 0.00 | -0.07 | 0.10 | 0.10 | 0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.10 | 0.50 | 0.19% | 0.74% | 5.8% |
| 2 | -0.00 | 0.34 | -0.00% | 0.63% | 5.0% |
| 5 | 0.02 | 0.33 | 0.05% | 0.62% | 4.9% |
| 10 | 0.10 | 0.39 | 0.26% | 0.64% | 5.1% |
| 20 | 0.30 | 0.57 | 0.98% | 0.66% | 5.2% |
| 40 | -0.56 | -0.34 | -1.81% | 0.46% | 3.6% |
| 60 | -0.69 | -0.48 | -2.25% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.18 | -0.25 | -0.32 | -0.29 | -0.47 | -0.55 | -0.56 | -0.42 | -0.61 | -0.68 | -0.77 | -0.94 | -0.81 | -0.70 | -0.96 | -0.99 | -1.00 | -0.83 | -0.83 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.79 | 1.73 | 1.52 | -1.07 | -1.38 | 1.73 | 1.52 |
| 2013 | -0.68 | 0.63 | 0.30 | 1.99 | 1.43 | 0.63 | 0.30 |
| 2014 | -0.56 | -0.08 | -0.37 | -0.86 | -1.28 | -0.08 | -0.37 |
| 2015 | -1.94 | 1.27 | 0.96 | 1.95 | 1.44 | 1.27 | 0.96 |
| 2016 | 0.76 | 0.59 | 0.34 | 1.27 | 0.87 | 0.59 | 0.34 |
| 2017 | 0.87 | 1.19 | 0.88 | 1.62 | 1.10 | 1.19 | 0.88 |
| 2018 | 0.55 | 0.07 | -0.25 | -0.11 | -0.59 | 0.07 | -0.25 |
| 2019 | -1.37 | 0.09 | -0.15 | 1.28 | 0.88 | 0.09 | -0.15 |
| 2020 | 0.52 | -0.48 | -0.71 | -0.17 | -0.46 | -0.48 | -0.71 |
| 2021 | 1.43 | 1.17 | 0.83 | 0.45 | -0.11 | 1.17 | 0.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.57

- Top 1% of name-days: 85% of the gross P&L (46% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.76% against 1.84%).
- Against the market: long side 0.58% a year (Sharpe 0.19), short side 1.26% (Sharpe 0.35; positive = its names lagged the market); long share 32%. Raw: long 5.57%, short -3.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.11% | 0.05 | 0.30 |
| mid | 38% | 0.69% | 0.32 | 0.28 |
| high | 56% | 1.03% | 0.58 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LOCK@2012-10-03 |  | 0.212% | 11.6% | 666 |
| APA@2004-01-02 | APA | 0.191% | 10.4% | 2068 |
| PDC@2004-01-05 | PES | -0.152% | -8.3% | 571 |
| VRTX@2004-01-02 | VRTX | 0.144% | 7.8% | 2089 |
| TROX@2012-06-18 | TROX | 0.142% | 7.7% | 1360 |
| RIG@2004-01-02 | RIG | 0.138% | 7.5% | 1550 |
| CLR@2007-05-15 | CLR | -0.136% | -7.4% | 2089 |
| VOG@2011-03-01 | EOX | -0.136% | -7.4% | 55 |
| CVI@2007-10-23 | CVI | -0.132% | -7.2% | 2089 |
| MNK@2013-07-01 | MNK | 0.128% | 7.0% | 1111 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.02091 | 55.4% | 1.1576% | 6.3% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.01250 | 83.0% | -1.0367% | -5.6% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.01574 | -61.3% | 0.9644% | 5.3% |  |
| 2012-05-31 | END@2004-06-15 | END | -0.01287 | 70.5% | -0.9073% | -4.9% |  |
| 2012-04-09 | AOL@2009-12-10 | AOL | 0.01947 | 43.3% | 0.8435% | 4.6% |  |
| 2016-10-27 | CYH@2004-01-02 | CYH | -0.01647 | -49.7% | 0.8178% | 4.5% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.01000 | 75.0% | -0.7493% | -4.1% |  |
| 2020-03-09 | APA@2004-01-02 | APA | -0.01313 | -53.9% | 0.7072% | 3.9% |  |
| 2020-03-12 | AMHC@2004-01-02 | TVTY | -0.01816 | -37.6% | 0.6825% | 3.7% |  |
| 2017-05-02 | ANGI@2011-11-17 | ANGI | -0.01039 | 61.5% | -0.6388% | -3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.50

- Top 1% of name-days: -17% of the gross P&L (50% of the absolute contributions); top 10 names: 73%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 1.04% against 0.99%).
- Against the market: long side 0.55% a year (Sharpe 0.30), short side 0.45% (Sharpe 0.19; positive = its names lagged the market); long share 55%. Raw: long 0.94%, short 0.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.28% | 0.20 | 0.10 |
| mid | 16% | 0.16% | 0.13 | 0.09 |
| high | 55% | 0.55% | 0.48 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APA@2004-01-02 | APA | 0.240% | 24.2% | 663 |
| AMHC@2004-01-02 | TVTY | 0.225% | 22.7% | 663 |
| XEC@2004-01-02 | XEC | 0.155% | 15.7% | 643 |
| HAL@2004-01-02 | HAL | 0.129% | 13.0% | 663 |
| PVA@2004-01-02 | PVA | -0.117% | -11.8% | 120 |
| PETD@2004-01-02 | PDCE | -0.114% | -11.5% | 663 |
| TSRA@2004-01-02 | XPER | 0.111% | 11.2% | 663 |
| X@2004-01-02 | X | 0.101% | 10.2% | 663 |
| CLR@2007-05-15 | CLR | -0.095% | -9.6% | 663 |
| LPX@2004-01-02 | LPX | 0.090% | 9.0% | 663 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-31 | END@2004-06-15 | END | -0.01843 | 70.5% | -1.2989% | -13.1% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.01510 | -61.3% | 0.9251% | 9.3% |  |
| 2020-03-09 | APA@2004-01-02 | APA | -0.01539 | -53.9% | 0.8290% | 8.4% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | 0.01713 | 46.8% | 0.8022% | 8.1% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00981 | 68.6% | -0.6731% | -6.8% |  |
| 2020-03-12 | AMHC@2004-01-02 | TVTY | -0.01715 | -37.6% | 0.6448% | 6.5% |  |
| 2020-03-09 | XEC@2004-01-02 | XEC | -0.01514 | -38.2% | 0.5787% | 5.8% |  |
| 2020-03-09 | HAL@2004-01-02 | HAL | -0.01515 | -37.6% | 0.5704% | 5.8% |  |
| 2020-03-13 | SM@2004-01-02 | SM | -0.01533 | 35.5% | -0.5438% | -5.5% |  |
| 2012-03-16 | HGO@2006-07-26 | HUSA | -0.01837 | 28.6% | -0.5252% | -5.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | -0.02 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **69,400**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
