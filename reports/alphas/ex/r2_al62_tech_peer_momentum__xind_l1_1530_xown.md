# r2_al62_tech_peer_momentum__xind_l1_1530_xown

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; the partial day only, peers outside own 2-digit SIC, residual on the company's own partial-day return.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.45 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.55 / 0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 21% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.53 |
| IC t-stat (Newey-West, 10 lags) | 1.58 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.72 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.97 |
| Sharpe, net, traded one session later | -0.67 |
| Sharpe, net of the cost model ($100M) | -2.41 |
| annual return, net of 5 bps | -1.59% |
| daily turnover | 18.3% |
| cost-model cost a year | 8.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.89% / -1.92% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 33% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.58 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.51 | 0.58 |
| residual Sharpe after momentum and reversal | 0.45 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.61 |
| rank IC x 100 | 0.19 | 0.18 |
| IC t-stat | 1.58 | 1.44 |
| P&L t-stat, gross, unsmoothed | 1.72 | 1.98 |
| Sharpe, gross, best-net half-life | 0.29 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 | -0.39 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.51 | **0.45** | 0.03 | 0.03 | 0.00 |
| unsmoothed (h0) | 0.51 | 0.45 | 0.03 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.00 | 0.00 | -0.00 | 0.01 | -0.03 | 0.11 | 0.02 | 0.07 | 0.03 | -0.06 | -0.02 | -0.02 | -0.04 | 0.03 | 0.02 | -0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.97 | 0.51 | -16.09% | 17.01% | 135.0% |
| 2 | -3.67 | 0.47 | -9.03% | 9.93% | 78.8% |
| 5 | -2.52 | 0.30 | -6.28% | 6.77% | 53.7% |
| 10 | -1.73 | 0.30 | -4.41% | 4.94% | 39.2% |
| 20 | -1.06 | 0.34 | -2.92% | 3.60% | 28.6% |
| 40 | -0.60 | 0.35 | -1.85% | 2.69% | 21.3% |
| 60 | -0.48 | 0.29 | -1.59% | 2.30% | 18.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.04 | -0.01 | -0.16 | 0.17 | 0.01 | 0.14 | -0.06 | -0.02 | 0.08 | -0.10 | 0.15 | -0.03 | -0.15 | -0.06 | 0.02 | -0.01 | 0.08 | 0.11 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.76 | 0.68 | -7.36 | 0.68 | -7.36 | -0.61 | -1.18 |
| 2013 | 0.31 | 2.52 | -7.49 | 2.52 | -7.49 | 0.15 | -0.88 |
| 2014 | 0.62 | 2.14 | -5.38 | 2.14 | -5.38 | 1.75 | 1.29 |
| 2015 | -0.64 | -1.93 | -10.43 | -1.93 | -10.43 | 0.01 | -1.10 |
| 2016 | 0.10 | 0.58 | -7.19 | 0.58 | -7.19 | -0.18 | -1.15 |
| 2017 | 0.55 | 1.31 | -6.92 | 1.31 | -6.92 | 0.43 | -0.68 |
| 2018 | 0.11 | 0.58 | -7.25 | 0.58 | -7.25 | 0.29 | -0.64 |
| 2019 | 0.31 | 0.56 | -8.33 | 0.56 | -8.33 | 1.70 | 0.62 |
| 2020 | 0.08 | 0.33 | -4.79 | 0.33 | -4.79 | -1.34 | -2.23 |
| 2021 | -0.33 | -0.97 | -7.57 | -0.97 | -7.57 | 0.06 | -0.81 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.51

- Top 1% of name-days: 21% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.23% against 1.17%).
- Against the market: long side 2.18% a year (Sharpe 0.88), short side -1.02% (Sharpe -0.40; positive = its names lagged the market); long share 187%. Raw: long 10.07%, short -8.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.05% | 0.04 | 0.25 |
| mid | 71% | 0.83% | 0.63 | 0.30 |
| high | 25% | 0.29% | 0.24 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.100% | 8.6% | 2013 |
| SSYS@2004-01-02 | SSYS | -0.090% | -7.7% | 2517 |
| OSTK@2004-01-02 | OSTK | -0.089% | -7.6% | 1803 |
| TROX@2012-06-18 | TROX | -0.076% | -6.5% | 880 |
| PBYI@2012-10-19 | PBYI | 0.070% | 6.0% | 1911 |
| DBD@2004-01-02 | DBD | 0.070% | 6.0% | 1932 |
| STMP@2004-01-02 |  | 0.066% | 5.6% | 2456 |
| WFR@2004-01-02 | SUNE | -0.061% | -5.2% | 671 |
| BA@2004-01-02 | BA | -0.060% | -5.2% | 2517 |
| CUB@2004-01-02 |  | 0.057% | 4.9% | 2364 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00275 | 281.1% | 0.7727% | 6.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00237 | 295.4% | 0.7003% | 6.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00261 | 199.7% | -0.5223% | -4.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00418 | 120.1% | -0.5023% | -4.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00230 | 168.1% | -0.3865% | -3.3% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | -0.00508 | 70.0% | -0.3559% | -3.1% |  |
| 2017-11-09 | SAGE@2014-07-18 | SAGE | 0.00636 | 54.2% | 0.3452% | 3.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00136 | 230.9% | -0.3130% | -2.7% |  |
| 2017-05-22 | PBYI@2012-10-19 | PBYI | 0.00748 | 39.2% | 0.2930% | 2.5% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00314 | 91.1% | 0.2856% | 2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.37 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **55,834**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
