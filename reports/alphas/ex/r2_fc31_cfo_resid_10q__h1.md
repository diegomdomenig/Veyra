# r2_fc31_cfo_resid_10q__h1

r = SUR(cfo_q / assets[1]) minus its cross-sectional OLS fit on SUR(net_income_q / assets[1]), each session over names whose 10-Q became usable in the last 63 sessions; the 10-Q's first session only (DECAY 1); other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.16** |
| Sharpe, gross, unsmoothed | 2.16 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.21 / 2.21 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.23 / 2.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 21% / 11% / 6% |
| rank IC (1 session ahead), mean | 0.0090 |
| IC information ratio, annualised | 6.95 |
| IC t-stat (Newey-West, 10 lags) | 7.74 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0401 / 8.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.50 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.24 |
| Sharpe, net, traded one session later | -1.09 |
| Sharpe, net of the cost model ($100M) | -3.90 |
| annual return, net of 5 bps | 0.48% |
| daily turnover | 15.4% |
| cost-model cost a year | 9.43% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.25% / 1.24% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 15% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.16 | 1.99 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.16 | 1.99 |
| residual Sharpe after momentum and reversal | 2.21 | 2.01 |
| Sharpe, gross, returns clipped at ±30% | 2.23 | 2.07 |
| rank IC x 100 | 0.90 | 0.92 |
| IC t-stat | 7.74 | 8.27 |
| P&L t-stat, gross, unsmoothed | 5.50 | 5.35 |
| Sharpe, gross, best-net half-life | 1.82 | 1.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.35 |
| best-net half-life | 2 | 2 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.16 | **2.21** | 0.02 | -0.03 | 0.01 |
| unsmoothed (h0) | 2.16 | 2.21 | 0.02 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.02 | 0.01 | 0.05 | -0.02 | -0.01 | 0.06 | 0.00 | -0.01 | 0.06 | 0.01 | -0.01 | -0.01 | -0.02 | 0.04 | 0.01 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 2.16 | -0.38% | 3.85% | 30.5% |
| 2 | 0.36 | 1.82 | 0.48% | 1.93% | 15.4% |
| 5 | 0.25 | 1.51 | 0.33% | 1.61% | 12.7% |
| 10 | -0.08 | 1.09 | -0.11% | 1.53% | 12.2% |
| 20 | -0.18 | 0.79 | -0.28% | 1.31% | 10.4% |
| 40 | 0.10 | 0.52 | 0.16% | 0.45% | 3.5% |
| 60 | 0.18 | 0.56 | 0.31% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.90 | 0.40 | 0.25 | 0.22 | 0.27 | 0.25 | 0.05 | 0.15 | 0.03 | 0.12 | 0.28 | 0.05 | -0.04 | 0.01 | 0.02 | 0.03 | 0.12 | 0.06 | 0.07 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.59 | 2.11 | 0.40 | 2.11 | 0.40 | 2.53 | 1.66 |
| 2013 | 0.54 | 1.69 | -0.71 | 1.69 | -0.71 | 2.94 | 0.95 |
| 2014 | 0.68 | 2.74 | -0.10 | 2.74 | -0.10 | 1.34 | -0.18 |
| 2015 | 1.04 | 1.13 | -1.24 | 1.13 | -1.24 | 2.37 | 0.66 |
| 2016 | 1.42 | 2.35 | -0.03 | 2.35 | -0.03 | 2.67 | 1.11 |
| 2017 | 1.61 | 3.27 | 0.79 | 3.27 | 0.79 | 4.14 | 2.74 |
| 2018 | 1.24 | 3.05 | 0.49 | 3.05 | 0.49 | 0.97 | -0.69 |
| 2019 | 0.79 | 1.97 | -1.01 | 1.97 | -1.01 | 2.35 | 0.51 |
| 2020 | 0.71 | 2.06 | 0.03 | 2.06 | 0.03 | 0.80 | -0.56 |
| 2021 | 0.22 | 1.43 | -0.78 | 1.43 | -0.78 | 0.01 | -1.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.16

- Top 1% of name-days: 21% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 2.23 (return a year 3.56% against 3.51%).
- Against the market: long side 1.87% a year (Sharpe 1.52), short side 1.64% (Sharpe 1.18; positive = its names lagged the market); long share 53%. Raw: long 2.76%, short 0.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 1.43% | 1.34 | 0.05 |
| mid | 31% | 1.07% | 1.11 | 0.05 |
| high | 29% | 1.01% | 1.13 | 0.05 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VNDA@2006-04-12 | VNDA | -0.106% | -3.0% | 29 |
| ORB@2004-01-02 | ORB | 0.077% | 2.2% | 9 |
| DAN@2008-02-01 | DAN | -0.064% | -1.8% | 23 |
| GOGO@2013-06-21 | GOGO | 0.058% | 1.7% | 17 |
| EPZM@2013-05-31 | EPZM | 0.058% | 1.7% | 22 |
| CRAY@2004-01-02 | CRAY | 0.058% | 1.6% | 20 |
| ST@2010-03-11 | ST | 0.056% | 1.6% | 13 |
| ENDP@2004-01-02 | ENDP | 0.056% | 1.6% | 21 |
| VECO@2004-01-02 | VECO | 0.055% | 1.6% | 32 |
| KOS@2011-05-11 | KOS | -0.052% | -1.5% | 26 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00886 | 95.9% | -0.8495% | -2.4% |  |
| 2014-04-29 | ORB@2004-01-02 | ORB | 0.04444 | 16.5% | 0.7342% | 2.1% |  |
| 2018-05-08 | GOGO@2013-06-21 | GOGO | -0.01509 | -35.7% | 0.5383% | 1.5% |  |
| 2012-10-31 | VRSN@2004-01-02 | VRSN | -0.07294 | -5.9% | 0.4296% | 1.2% |  |
| 2015-08-12 | ENV@2010-07-29 | ENV | -0.01948 | 21.8% | -0.4249% | -1.2% |  |
| 2018-10-30 | FSLR@2006-11-17 | FSLR | -0.05388 | 7.8% | -0.4182% | -1.2% |  |
| 2020-05-06 | THC@2004-01-02 | THC | 0.04378 | -9.2% | -0.4031% | -1.2% |  |
| 2016-08-04 | RYAM@2014-06-30 | RYAM | 0.02162 | -18.4% | -0.3987% | -1.1% |  |
| 2020-05-07 | CAP@2007-05-16 | CAI | 0.01899 | 20.7% | 0.3932% | 1.1% |  |
| 2017-10-27 | QEPw@2010-06-16 | QEP | -0.05736 | 6.7% | -0.3838% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.02 | 1.00 | 0.58 |

## Trials

Trials in this window, every evaluation counted: **74,349**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
