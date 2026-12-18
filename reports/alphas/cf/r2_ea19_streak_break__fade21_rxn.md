# r2_ea19_streak_break__fade21_rxn

EA19 reversal of the reaction: on a broken streak (as the catalogue form) the score is minus EA1's 15:30 announcement reaction (close of a-1 to 15:30 of a less the industry, over the 63-session volatility); held 21 sessions, against 0 for the rest of the universe.

Family EA, catalogue idea EA19; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.53 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.40 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 230% / 39% / 98% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.01 |
| IC t-stat (Newey-West, 10 lags) | 0.02 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0117 / -1.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.75 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.16 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 0.40% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.67% / 0.32% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 50% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.64 |
| best-gross half-life | 0 | 40 |
| Sharpe, gross, unsmoothed | 0.54 | 0.48 |
| residual Sharpe after momentum and reversal | 0.53 | 0.87 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.60 |
| rank IC x 100 | 0.01 | -0.06 |
| IC t-stat | 0.02 | -0.13 |
| P&L t-stat, gross, unsmoothed | 0.75 | 0.65 |
| Sharpe, gross, best-net half-life | 0.52 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.38 |
| best-net half-life | 40 | 40 |
| style R² | 0.29 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.54 | **0.53** | -0.01 | 0.03 | 0.00 |
| unsmoothed (h0) | 0.54 | 0.53 | -0.01 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.08 | -0.31 | -0.02 | 0.01 | 0.10 | -0.34 | 0.01 | -0.05 | -0.03 | 0.14 | 0.19 | 0.26 | 0.23 | -0.11 | 0.29 | -0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.16 | 0.54 | -0.39% | 1.54% | 12.2% |
| 2 | -0.19 | 0.34 | -0.46% | 1.10% | 8.8% |
| 5 | -0.46 | 0.03 | -1.07% | 0.98% | 7.8% |
| 10 | -0.64 | -0.15 | -1.45% | 0.91% | 7.2% |
| 20 | 0.12 | 0.45 | 0.28% | 0.49% | 3.9% |
| 40 | 0.20 | 0.52 | 0.40% | 0.40% | 3.2% |
| 60 | 0.17 | 0.49 | 0.32% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.04 | -0.14 | 0.06 | 0.62 | 0.35 | 0.44 | 0.27 | 0.18 | 0.26 | 0.22 | -0.12 | -0.59 | -0.44 | -0.53 | -0.22 | -0.08 | 0.23 | 0.11 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.10 | -0.72 | -1.49 | -0.72 | -1.49 | 0.11 | -0.19 |
| 2023 | -0.08 | 1.68 | 1.05 | 1.68 | 1.05 | 1.10 | 0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.54

- Top 1% of name-days: 230% of the gross P&L (39% of the absolute contributions); top 10 names: 98%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.88% against 1.28%).
- Against the market: long side 1.89% a year (Sharpe 0.93), short side -0.59% (Sharpe -0.34; positive = its names lagged the market); long share 146%. Raw: long 6.08%, short -4.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -37% | -0.47% | -0.32 | 0.17 |
| mid | 92% | 1.18% | 0.65 | 0.17 |
| high | 45% | 0.57% | 0.42 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.473% | 36.9% | 225 |
| AFRM@2021-01-13 | AFRM | 0.345% | 26.9% | 252 |
| SSP@2004-01-02 | SSP | 0.237% | 18.5% | 252 |
| APPY@2007-08-28 | RIOT | 0.213% | 16.6% | 223 |
| X@2004-01-02 | X | -0.208% | -16.2% | 252 |
| AMC@2013-12-18 | AMC | 0.207% | 16.2% | 219 |
| MARA@2014-07-28 | MARA | -0.202% | -15.8% | 250 |
| NWL@2004-01-02 | NWL | 0.190% | 14.8% | 252 |
| SMCI@2007-03-29 | SMCI | -0.187% | -14.6% | 182 |
| ASIXw@2016-09-15 | ASIX | 0.184% | 14.4% | 252 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00567 | 198.9% | 1.1270% | 44.2% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | -0.00802 | 81.7% | -0.6555% | -25.7% |  |
| 2023-05-04 | FCBP@2004-01-02 | PACW | -0.01032 | -50.6% | 0.5226% | 20.5% |  |
| 2023-05-02 | FCBP@2004-01-02 | PACW | -0.01495 | -27.8% | 0.4155% | 16.3% |  |
| 2022-05-27 | LBIO@2015-02-26 | IOVA | -0.00614 | -53.6% | 0.3290% | 12.9% |  |
| 2023-06-08 | AFRM@2021-01-13 | AFRM | 0.01772 | 16.4% | 0.2898% | 11.4% |  |
| 2023-02-02 | ADS@2004-01-02 | BFH | 0.01585 | 15.4% | 0.2444% | 9.6% |  |
| 2022-05-02 | ARC@2004-02-12 | HTH | 0.01236 | 18.6% | 0.2293% | 9.0% |  |
| 2022-08-22 | AMC@2013-12-18 | AMC | -0.00526 | -42.0% | 0.2208% | 8.7% |  |
| 2022-01-31 | SI@2019-11-07 | SI | 0.01738 | 12.1% | 0.2105% | 8.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.44 | 0.23 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **3,774**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
