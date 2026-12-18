# r2_in10_buy_dip__ctr1_thr1

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); signed size ln((1 + bps) / 2) on the events with Z <= -1 (a looser fall), L = 10, decayed over 20 sessions.

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.02** |
| Sharpe, gross, unsmoothed | 1.02 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.20 / 1.20 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.02 / 1.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 132% / 47% / 1% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.24 |
| IC t-stat (Newey-West, 10 lags) | -0.61 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0013 / 0.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.12 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.02 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -2.83 |
| annual return, net of 5 bps | 0.61% |
| daily turnover | 13.1% |
| cost-model cost a year | 9.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.39% / 1.05% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 60% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.02 | 1.13 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.02 | 1.13 |
| residual Sharpe after momentum and reversal | 1.20 | 1.27 |
| Sharpe, gross, returns clipped at ±30% | 1.02 | 1.10 |
| rank IC x 100 | -0.14 | -0.13 |
| IC t-stat | -0.61 | -0.72 |
| P&L t-stat, gross, unsmoothed | 3.12 | 3.49 |
| Sharpe, gross, best-net half-life | 1.02 | 1.13 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.52 |
| best-net half-life | 0 | 0 |
| style R² | 0.06 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.02 | **1.20** | -0.01 | -0.12 | 0.04 |
| unsmoothed (h0) | 1.02 | 1.20 | -0.01 | -0.12 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.02 | 0.08 | -0.03 | -0.04 | -0.00 | -0.01 | 0.19 | 0.01 | 0.00 | -0.02 | -0.04 | -0.09 | -0.07 | 0.01 | 0.06 | 0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.26 | 1.02 | 0.61% | 1.66% | 13.1% |
| 2 | 0.04 | 0.62 | 0.09% | 1.23% | 9.8% |
| 5 | -0.09 | 0.43 | -0.22% | 1.08% | 8.5% |
| 10 | -0.11 | 0.32 | -0.29% | 0.88% | 7.0% |
| 20 | -0.20 | 0.13 | -0.48% | 0.56% | 4.4% |
| 40 | -0.04 | 0.28 | -0.09% | 0.41% | 3.2% |
| 60 | -0.01 | 0.30 | -0.03% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.15 | -0.06 | -0.13 | -0.12 | -0.03 | -0.05 | -0.02 | 0.04 | 0.11 | 0.16 | 0.23 | 0.36 | 0.23 | 0.35 | 0.41 | 0.40 | 0.49 | 0.52 | 0.58 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 0.69 | -0.19 | 0.69 | -0.19 | 0.69 | -0.19 |
| 2013 | -0.24 | 0.87 | -0.01 | 0.87 | -0.01 | 0.87 | -0.01 |
| 2014 | 0.03 | 0.31 | -0.57 | 0.31 | -0.57 | 0.31 | -0.57 |
| 2015 | 0.40 | 2.35 | 1.61 | 2.35 | 1.61 | 2.35 | 1.61 |
| 2016 | -1.47 | 0.27 | -0.53 | 0.27 | -0.53 | 0.27 | -0.53 |
| 2017 | -0.47 | 1.07 | 0.17 | 1.07 | 0.17 | 1.07 | 0.17 |
| 2018 | -0.68 | -0.02 | -1.08 | -0.02 | -1.08 | -0.02 | -1.08 |
| 2019 | 0.36 | 1.21 | 0.32 | 1.21 | 0.32 | 1.21 | 0.32 |
| 2020 | -0.42 | 1.71 | 1.24 | 1.71 | 1.24 | 1.71 | 1.24 |
| 2021 | 1.00 | 1.00 | 0.36 | 1.00 | 0.36 | 1.00 | 0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.02

- Top 1% of name-days: 132% of the gross P&L (47% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 2.37% against 2.42%).
- Against the market: long side 1.39% a year (Sharpe 0.53), short side 1.05% (Sharpe 0.40; positive = its names lagged the market); long share 57%. Raw: long 6.47%, short -4.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 1.32% | 0.76 | 0.20 |
| mid | 12% | 0.28% | 0.14 | 0.19 |
| high | 34% | 0.82% | 0.56 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | 0.160% | 6.6% | 1375 |
| HEES@2006-01-31 | HEES | -0.134% | -5.5% | 1474 |
| OAS@2010-06-17 | OAS | 0.133% | 5.5% | 1186 |
| DXPE@2004-01-02 | DXPE | -0.130% | -5.4% | 1357 |
| NVAX@2004-01-02 | NVAX | -0.125% | -5.2% | 588 |
| VSTO@2015-02-10 | VSTO | 0.119% | 4.9% | 899 |
| MTDR@2012-02-02 | MTDR | 0.115% | 4.7% | 1239 |
| HLF@2004-12-16 | HLF | -0.113% | -4.7% | 1515 |
| MINI@2004-01-02 | MINI | -0.111% | -4.6% | 1344 |
| CRR@2004-01-02 | CRR | 0.111% | 4.6% | 1048 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-10-01 | AEL@2004-01-02 | AEL | 0.02633 | 44.1% | 1.1603% | 4.8% |  |
| 2017-06-23 | PTLA@2013-05-22 | PTLA | 0.01827 | 46.6% | 0.8506% | 3.5% |  |
| 2020-11-09 | CCL@2004-01-02 | CCL | -0.02078 | 39.3% | -0.8163% | -3.4% |  |
| 2016-12-27 | ELGX@2004-01-02 | ELGX | 0.02376 | -26.7% | -0.6344% | -2.6% |  |
| 2015-10-06 | UNT@2004-01-02 | UNT | 0.01653 | 31.4% | 0.5187% | 2.1% |  |
| 2015-09-29 | OVAS@2013-04-30 | OVAS | 0.01228 | -41.0% | -0.5034% | -2.1% |  |
| 2020-04-27 | CMN@2004-01-02 | CMD | -0.02193 | 21.2% | -0.4650% | -1.9% |  |
| 2021-03-25 | ICPT@2012-10-11 | ICPT | 0.02095 | 22.0% | 0.4600% | 1.9% |  |
| 2020-12-07 | CVM@2004-01-02 | CVM | -0.02417 | 18.5% | -0.4464% | -1.8% |  |
| 2021-06-02 | NVAX@2004-01-02 | NVAX | -0.02424 | 17.8% | -0.4318% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | -0.25 | -0.40 |

## Trials

Trials in this window, every evaluation counted: **40,994**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
