# r2_in10_buy_dip__ctr1_depth

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); signed size ln((1 + bps of market cap at K-1) / 2) (IN1's scale: purchases above 1 bp count for, smaller ones against) on the events with Z <= -2, times min(-Z, 4) / 2 (the depth of the fall as a weight), L = 10, decayed over 20 sessions.

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.55 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.43 / 0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 174% / 51% / 41% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.30 |
| IC t-stat (Newey-West, 10 lags) | 0.49 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0078 / -1.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.37 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -1.14 |
| annual return, net of 5 bps | 0.23% |
| daily turnover | 4.9% |
| cost-model cost a year | 3.54% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.04% / 1.01% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 29% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.52 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.45 | 0.51 |
| residual Sharpe after momentum and reversal | 0.55 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.51 |
| rank IC x 100 | 0.18 | 0.13 |
| IC t-stat | 0.49 | 0.46 |
| P&L t-stat, gross, unsmoothed | 1.37 | 1.66 |
| Sharpe, gross, best-net half-life | 0.45 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | 0.21 |
| best-net half-life | 10 | 10 |
| style R² | 0.03 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.45 | **0.55** | 0.01 | -0.06 | 0.02 |
| unsmoothed (h0) | 0.45 | 0.55 | 0.01 | -0.06 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.04 | 0.02 | -0.01 | -0.02 | -0.07 | -0.00 | 0.10 | 0.02 | -0.02 | -0.04 | -0.04 | -0.12 | -0.04 | 0.01 | 0.03 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.08 | 0.45 | -0.14% | 0.89% | 7.1% |
| 2 | -0.04 | 0.37 | -0.07% | 0.68% | 5.4% |
| 5 | -0.01 | 0.35 | -0.03% | 0.62% | 4.9% |
| 10 | 0.10 | 0.45 | 0.23% | 0.61% | 4.9% |
| 20 | -0.09 | 0.19 | -0.22% | 0.52% | 4.1% |
| 40 | -0.24 | 0.01 | -0.59% | 0.39% | 3.1% |
| 60 | -0.23 | 0.01 | -0.55% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.07 | -0.15 | -0.29 | -0.30 | -0.44 | -0.48 | -0.63 | -0.56 | -0.53 | -0.22 | -0.08 | -0.07 | 0.25 | 0.37 | 0.42 | 0.51 | 0.64 | 0.53 | 0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.40 | -1.30 | -1.85 | -1.30 | -1.85 | -0.20 | -0.57 |
| 2013 | 0.49 | 0.44 | 0.02 | 0.44 | 0.02 | 0.68 | 0.41 |
| 2014 | -0.24 | 0.21 | -0.45 | 0.21 | -0.45 | 0.91 | 0.52 |
| 2015 | 1.69 | 2.02 | 1.50 | 2.02 | 1.50 | 1.89 | 1.54 |
| 2016 | -2.18 | 0.52 | -0.12 | 0.52 | -0.12 | -0.69 | -1.09 |
| 2017 | -0.55 | -0.84 | -1.39 | -0.84 | -1.39 | -0.39 | -0.74 |
| 2018 | -0.43 | -0.66 | -1.43 | -0.66 | -1.43 | -0.27 | -0.72 |
| 2019 | 0.60 | 1.41 | 0.66 | 1.41 | 0.66 | 1.55 | 1.10 |
| 2020 | 2.78 | 1.42 | 1.16 | 1.42 | 1.16 | 0.62 | 0.42 |
| 2021 | 1.45 | -0.31 | -0.60 | -0.31 | -0.60 | -0.15 | -0.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.45

- Top 1% of name-days: 174% of the gross P&L (51% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.78% against 0.82%).
- Against the market: long side -0.03% a year (Sharpe -0.02), short side 0.85% (Sharpe 0.38; positive = its names lagged the market); long share -4%. Raw: long 1.33%, short -0.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.17% | 0.12 | 0.10 |
| mid | 47% | 0.39% | 0.25 | 0.09 |
| high | 32% | 0.26% | 0.22 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MTDR@2012-02-02 | MTDR | 0.173% | 21.0% | 631 |
| OAS@2010-06-17 | OAS | 0.164% | 20.0% | 598 |
| CRC@2014-12-01 | CRC | 0.132% | 16.1% | 361 |
| HEES@2006-01-31 | HEES | -0.118% | -14.4% | 717 |
| MINI@2004-01-02 | MINI | -0.098% | -12.0% | 693 |
| IVC@2004-01-02 | IVC | -0.093% | -11.4% | 549 |
| SCTY@2012-12-13 |  | 0.090% | 11.0% | 247 |
| APC@2004-01-02 |  | 0.089% | 10.8% | 616 |
| AXL@2004-01-02 | AXL | 0.087% | 10.6% | 678 |
| MRC@2012-04-12 | MRC | -0.087% | -10.6% | 594 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.01079 | -64.1% | 0.6920% | 8.4% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.01074 | -61.3% | 0.6578% | 8.0% |  |
| 2014-12-17 | CRK@2004-01-02 | CRK | 0.02391 | 23.6% | 0.5653% | 6.9% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | 0.01071 | -52.5% | -0.5625% | -6.9% |  |
| 2019-09-16 | CRC@2014-12-01 | CRC | 0.01458 | 38.0% | 0.5539% | 6.8% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.00999 | -51.4% | -0.5131% | -6.3% |  |
| 2014-12-19 | CRK@2004-01-02 | CRK | 0.02246 | 22.5% | 0.5063% | 6.2% |  |
| 2019-11-13 | PRTY@2015-04-16 | PRTY | 0.02226 | -22.2% | -0.4948% | -6.0% |  |
| 2014-11-28 | OAS@2010-06-17 | OAS | -0.01787 | -27.2% | 0.4856% | 5.9% |  |
| 2021-12-13 | TRHC@2016-09-29 | TRHC | 0.02706 | 17.5% | 0.4748% | 5.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | -0.05 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **41,022**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
