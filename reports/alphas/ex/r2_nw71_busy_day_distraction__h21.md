# r2_nw71_busy_day_distraction__h21

As main, decayed over 21 sessions.

Family NW, catalogue idea NW71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.22** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.50 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.20 / 0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 28% / 16% / 25% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.83 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 1.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.69 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.83 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.72 |
| annual return, net of 5 bps | -0.41% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.02% / 0.36% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.24 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.22 | 0.24 |
| residual Sharpe after momentum and reversal | 0.50 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.20 | 0.22 |
| rank IC x 100 | 0.04 | 0.06 |
| IC t-stat | 0.83 | 1.23 |
| P&L t-stat, gross, unsmoothed | 0.69 | 0.76 |
| Sharpe, gross, best-net half-life | 0.19 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.22 | **0.50** | 0.05 | -0.31 | 0.12 |
| unsmoothed (h0) | 0.22 | 0.50 | 0.05 | -0.31 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.15 | -0.04 | 0.09 | -0.03 | -0.04 | 0.35 | 0.04 | 0.13 | 0.14 | -0.14 | -0.13 | -0.07 | -0.07 | 0.09 | 0.16 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.83 | 0.22 | -2.76% | 3.25% | 25.8% |
| 2 | -0.62 | 0.17 | -1.83% | 2.07% | 16.4% |
| 5 | -0.69 | -0.01 | -1.81% | 1.52% | 12.1% |
| 10 | -0.68 | -0.09 | -1.58% | 1.12% | 8.9% |
| 20 | -0.52 | -0.01 | -1.06% | 0.79% | 6.3% |
| 40 | -0.30 | 0.14 | -0.57% | 0.58% | 4.6% |
| 60 | -0.22 | 0.19 | -0.41% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.07 | 0.05 | 0.05 | 0.03 | 0.02 | 0.06 | 0.04 | 0.04 | 0.01 | 0.03 | 0.04 | 0.05 | 0.03 | 0.05 | 0.03 | 0.04 | 0.01 | 0.03 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | -0.39 | -1.76 | -0.39 | -1.76 | 0.26 | -0.23 |
| 2013 | 0.20 | 0.98 | -0.35 | 0.98 | -0.35 | 0.38 | -0.06 |
| 2014 | -0.28 | -1.04 | -2.44 | -1.04 | -2.44 | -0.80 | -1.28 |
| 2015 | 0.10 | -0.55 | -1.74 | -0.55 | -1.74 | 0.04 | -0.40 |
| 2016 | -0.16 | 0.15 | -0.89 | 0.15 | -0.89 | -0.37 | -0.82 |
| 2017 | 0.13 | 0.57 | -0.55 | 0.57 | -0.55 | 1.12 | 0.67 |
| 2018 | 0.13 | -0.28 | -1.37 | -0.28 | -1.37 | 1.22 | 0.81 |
| 2019 | -0.07 | -0.10 | -1.09 | -0.10 | -1.09 | 0.91 | 0.47 |
| 2020 | 0.25 | 1.25 | 0.57 | 1.25 | 0.57 | -0.95 | -1.26 |
| 2021 | 0.14 | 0.67 | -0.31 | 0.67 | -0.31 | 0.61 | 0.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.22

- Top 1% of name-days: 28% of the gross P&L (16% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.64% against 0.74%).
- Against the market: long side -0.61% a year (Sharpe -0.22), short side 1.35% (Sharpe 0.47; positive = its names lagged the market); long share -83%. Raw: long 7.26%, short -6.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 91% | 0.67% | 0.36 | 0.24 |
| mid | 79% | 0.58% | 0.26 | 0.31 |
| high | -70% | -0.52% | -0.28 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.286% | 38.8% | 204 |
| SSYS@2004-01-02 | SSYS | 0.149% | 20.2% | 441 |
| PTIE@2004-01-02 | SAVA | -0.131% | -17.7% | 112 |
| TLRY@2018-07-19 | TLRY | -0.127% | -17.3% | 105 |
| MNK@2013-07-01 | MNK | 0.126% | 17.0% | 748 |
| ALDR@2014-05-08 | ALDR | -0.125% | -16.9% | 288 |
| CLVS@2011-11-16 | CLVS | 0.109% | 14.8% | 730 |
| QEPw@2010-06-16 | QEP | -0.104% | -14.1% | 202 |
| NKTR@2004-01-02 | NKTR | 0.101% | 13.6% | 777 |
| LBIO@2015-02-26 | IOVA | -0.096% | -13.1% | 263 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.02132 | 57.0% | 1.2151% | 16.5% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.01367 | -61.9% | 0.8467% | 11.5% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.01635 | 51.7% | -0.8453% | -11.5% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.01036 | 77.5% | -0.8030% | -10.9% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.01208 | 64.4% | 0.7774% | 10.6% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.01297 | 57.0% | -0.7392% | -10.0% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.01680 | -40.7% | 0.6832% | 9.3% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00797 | 83.9% | -0.6685% | -9.1% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.01259 | -50.7% | -0.6386% | -8.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00521 | 121.7% | 0.6334% | 8.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.05 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **81,377**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
