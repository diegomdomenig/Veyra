# r2_in10_buy_dip__ctr1_thr1_z

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); signed size ln((1 + bps of market cap at K-1) / 2) (IN1's scale) on the events with Z <= -1, L = 10, decayed over 20 sessions, z-scored.

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.08** |
| Sharpe, gross, unsmoothed | 1.08 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.19 / 1.19 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.09 / 1.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 139% / 48% / 3% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.17 |
| IC t-stat (Newey-West, 10 lags) | -0.44 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0027 / 0.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.24 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.08 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -2.38 |
| annual return, net of 5 bps | 0.93% |
| daily turnover | 12.8% |
| cost-model cost a year | 9.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.74% / 0.96% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 60% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.08 | 1.20 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.08 | 1.20 |
| residual Sharpe after momentum and reversal | 1.19 | 1.24 |
| Sharpe, gross, returns clipped at ±30% | 1.09 | 1.17 |
| rank IC x 100 | -0.11 | -0.24 |
| IC t-stat | -0.44 | -1.24 |
| P&L t-stat, gross, unsmoothed | 3.24 | 3.65 |
| Sharpe, gross, best-net half-life | 1.08 | 1.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.64 |
| best-net half-life | 0 | 0 |
| style R² | 0.04 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.08 | **1.19** | -0.01 | -0.07 | 0.01 |
| unsmoothed (h0) | 1.08 | 1.19 | -0.01 | -0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | 0.00 | 0.09 | -0.05 | -0.03 | 0.00 | -0.02 | 0.12 | 0.02 | -0.03 | -0.02 | -0.03 | -0.08 | -0.08 | 0.02 | 0.04 | 0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.37 | 1.08 | 0.93% | 1.62% | 12.8% |
| 2 | 0.23 | 0.79 | 0.57% | 1.25% | 9.9% |
| 5 | 0.05 | 0.55 | 0.12% | 1.10% | 8.8% |
| 10 | -0.06 | 0.37 | -0.15% | 0.90% | 7.1% |
| 20 | -0.19 | 0.13 | -0.48% | 0.56% | 4.4% |
| 40 | -0.03 | 0.28 | -0.06% | 0.41% | 3.3% |
| 60 | 0.01 | 0.31 | 0.01% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.13 | -0.14 | -0.12 | -0.10 | -0.03 | -0.09 | -0.01 | 0.00 | 0.08 | 0.10 | 0.16 | 0.23 | 0.17 | 0.36 | 0.42 | 0.47 | 0.49 | 0.47 | 0.60 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 0.07 | -0.73 | 0.07 | -0.73 | 0.07 | -0.73 |
| 2013 | -0.28 | 1.15 | 0.35 | 1.15 | 0.35 | 1.15 | 0.35 |
| 2014 | 0.06 | 0.01 | -0.75 | 0.01 | -0.75 | 0.01 | -0.75 |
| 2015 | 0.56 | 2.18 | 1.44 | 2.18 | 1.44 | 2.18 | 1.44 |
| 2016 | -1.64 | -0.03 | -0.77 | -0.03 | -0.77 | -0.03 | -0.77 |
| 2017 | -0.71 | 1.30 | 0.54 | 1.30 | 0.54 | 1.30 | 0.54 |
| 2018 | -0.47 | 0.21 | -0.70 | 0.21 | -0.70 | 0.21 | -0.70 |
| 2019 | 0.47 | 1.72 | 0.95 | 1.72 | 0.95 | 1.72 | 0.95 |
| 2020 | -0.17 | 2.47 | 1.99 | 2.47 | 1.99 | 2.47 | 1.99 |
| 2021 | 1.16 | 0.82 | 0.21 | 0.82 | 0.21 | 0.82 | 0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.08

- Top 1% of name-days: 139% of the gross P&L (48% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 2.68% against 2.70%).
- Against the market: long side 1.74% a year (Sharpe 0.63), short side 0.96% (Sharpe 0.39; positive = its names lagged the market); long share 64%. Raw: long 6.82%, short -4.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 1.62% | 0.86 | 0.20 |
| mid | -2% | -0.06% | -0.03 | 0.18 |
| high | 42% | 1.14% | 0.69 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | 0.179% | 6.7% | 1375 |
| VSTO@2015-02-10 | VSTO | 0.178% | 6.6% | 899 |
| AXK@2004-01-02 | AXDX | 0.164% | 6.1% | 786 |
| HLF@2004-12-16 | HLF | -0.149% | -5.5% | 1515 |
| MAXR@2017-10-10 | MAXR | -0.147% | -5.4% | 428 |
| MRC@2012-04-12 | MRC | -0.130% | -4.8% | 1144 |
| ESPR@2013-06-26 | ESPR | 0.129% | 4.8% | 1089 |
| DXPE@2004-01-02 | DXPE | -0.129% | -4.8% | 1357 |
| NVAX@2004-01-02 | NVAX | -0.126% | -4.7% | 588 |
| OAS@2010-06-17 | OAS | 0.122% | 4.5% | 1186 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-06-23 | PTLA@2013-05-22 | PTLA | 0.02402 | 46.6% | 1.1183% | 4.2% |  |
| 2015-09-29 | OVAS@2013-04-30 | OVAS | 0.01708 | -41.0% | -0.7000% | -2.6% |  |
| 2020-11-09 | CCL@2004-01-02 | CCL | -0.01587 | 39.3% | -0.6234% | -2.3% |  |
| 2021-03-25 | ICPT@2012-10-11 | ICPT | 0.02810 | 22.0% | 0.6171% | 2.3% |  |
| 2014-11-28 | EXXI@2007-08-01 | EXXI | 0.01591 | -36.7% | -0.5832% | -2.2% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00908 | -64.1% | 0.5825% | 2.2% |  |
| 2016-01-20 | ESPR@2013-06-26 | ESPR | 0.03541 | 16.1% | 0.5688% | 2.1% |  |
| 2014-10-03 | CLF@2004-01-02 | CLF | -0.03377 | -16.8% | 0.5674% | 2.1% |  |
| 2017-09-25 | PLSE@2016-05-18 | PLSE | 0.02265 | 24.4% | 0.5534% | 2.1% |  |
| 2014-11-28 | GDP@2004-01-02 | GDP | 0.01548 | -34.2% | -0.5300% | -2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | -0.28 | -0.35 |

## Trials

Trials in this window, every evaluation counted: **41,358**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
