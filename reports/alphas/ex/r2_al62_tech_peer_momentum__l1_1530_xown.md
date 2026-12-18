# r2_al62_tech_peer_momentum__l1_1530_xown

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; the partial day only (close of t-1 to 15:30 of t), all peers, residual on the company's own partial-day return.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.90** |
| Sharpe, gross, unsmoothed | 0.90 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.86 / 0.86 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.92 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 24% / 12% / 15% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.77 |
| IC t-stat (Newey-West, 10 lags) | 2.31 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 2.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.85 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.22 |
| Sharpe, net, traded one session later | -0.67 |
| Sharpe, net of the cost model ($100M) | -2.68 |
| annual return, net of 5 bps | -1.28% |
| daily turnover | 18.4% |
| cost-model cost a year | 9.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.37% / -1.09% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.90 | 0.96 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.90 | 0.96 |
| residual Sharpe after momentum and reversal | 0.86 | 1.06 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.90 |
| rank IC x 100 | 0.29 | 0.30 |
| IC t-stat | 2.31 | 2.26 |
| P&L t-stat, gross, unsmoothed | 2.85 | 3.02 |
| Sharpe, gross, best-net half-life | 0.43 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 | -0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.90 | **0.86** | 0.01 | 0.03 | 0.00 |
| unsmoothed (h0) | 0.90 | 0.86 | 0.01 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.03 | 0.03 | -0.00 | 0.04 | -0.02 | 0.13 | 0.02 | 0.07 | 0.02 | -0.09 | -0.08 | -0.09 | -0.10 | 0.09 | 0.03 | -0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.22 | 0.90 | -14.99% | 16.92% | 134.3% |
| 2 | -3.18 | 0.87 | -8.04% | 9.98% | 79.2% |
| 5 | -2.16 | 0.63 | -5.44% | 6.79% | 53.9% |
| 10 | -1.52 | 0.53 | -3.86% | 4.96% | 39.3% |
| 20 | -0.97 | 0.48 | -2.59% | 3.62% | 28.8% |
| 40 | -0.55 | 0.49 | -1.56% | 2.71% | 21.5% |
| 60 | -0.43 | 0.43 | -1.28% | 2.32% | 18.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.03 | -0.05 | -0.05 | 0.22 | -0.14 | 0.02 | 0.00 | -0.11 | 0.11 | -0.12 | 0.02 | -0.12 | -0.14 | -0.03 | -0.08 | 0.11 | 0.09 | 0.06 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.94 | 1.57 | -6.35 | 1.57 | -6.35 | -0.42 | -1.15 |
| 2013 | 0.79 | 3.01 | -6.16 | 3.01 | -6.16 | 1.65 | 0.66 |
| 2014 | 0.65 | 2.03 | -5.96 | 2.03 | -5.96 | 1.30 | 0.57 |
| 2015 | -0.44 | -0.90 | -8.30 | -0.90 | -8.30 | -0.12 | -1.00 |
| 2016 | -0.02 | 0.76 | -6.77 | 0.76 | -6.77 | -1.20 | -2.25 |
| 2017 | 0.33 | 1.62 | -6.40 | 1.62 | -6.40 | 0.10 | -0.91 |
| 2018 | 0.29 | 0.29 | -7.38 | 0.29 | -7.38 | -0.06 | -1.00 |
| 2019 | 0.40 | 1.63 | -5.86 | 1.63 | -5.86 | 1.90 | 0.95 |
| 2020 | 0.04 | 1.02 | -3.83 | 1.02 | -3.83 | 0.08 | -0.68 |
| 2021 | -0.13 | -0.98 | -7.31 | -0.98 | -7.31 | 1.13 | 0.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.90

- Top 1% of name-days: 24% of the gross P&L (12% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 2.14% against 2.18%).
- Against the market: long side 2.32% a year (Sharpe 0.86), short side -0.14% (Sharpe -0.05; positive = its names lagged the market); long share 106%. Raw: long 10.20%, short -8.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.78% | 0.64 | 0.25 |
| mid | 41% | 0.90% | 0.68 | 0.31 |
| high | 23% | 0.50% | 0.41 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FARO@2004-01-02 | FARO | 0.084% | 3.9% | 2517 |
| ALGN@2004-01-02 | ALGN | 0.083% | 3.8% | 2266 |
| AERI@2013-10-25 | AERI | 0.080% | 3.7% | 1706 |
| SSYS@2004-01-02 | SSYS | -0.075% | -3.4% | 2517 |
| IPGP@2006-12-13 | IPGP | 0.074% | 3.4% | 2517 |
| MLNX@2007-02-08 |  | 0.067% | 3.1% | 2092 |
| IRWD@2010-02-03 | IRWD | 0.067% | 3.1% | 2459 |
| OSTK@2004-01-02 | OSTK | -0.066% | -3.0% | 1803 |
| PTCT@2013-06-20 | PTCT | 0.065% | 3.0% | 1825 |
| BC@2004-01-02 | BC | -0.064% | -2.9% | 1593 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00211 | 295.4% | 0.6225% | 2.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00260 | 170.8% | 0.4445% | 2.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00301 | 121.7% | 0.3666% | 1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00168 | 193.5% | 0.3248% | 1.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00330 | -84.5% | 0.2786% | 1.3% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00118 | 230.9% | -0.2714% | -1.2% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00246 | 103.9% | 0.2556% | 1.2% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.00304 | -81.4% | 0.2478% | 1.1% | yes |
| 2015-09-17 | AERI@2013-10-25 | AERI | 0.00369 | 67.1% | 0.2477% | 1.1% |  |
| 2015-10-15 | FPRX@2013-09-18 | FPRX | -0.00378 | 65.2% | -0.2463% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.46 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **55,792**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
