# r2_fq16_loss_firm_rd_driven__in28

Main score among loss firms in SIC 28 (chemicals and drugs) only (names outside at 0).

Family FU-Q, catalogue idea FQ16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.62 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.89 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 15% / 14% / 50% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 1.08 |
| IC t-stat (Newey-West, 10 lags) | 3.37 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0084 / 3.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.96 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.55 |
| Sharpe, net, traded one session later | 0.51 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 5.53% |
| daily turnover | 4.1% |
| cost-model cost a year | 4.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 4.56% / 1.62% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.78 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.60 | 0.72 |
| residual Sharpe after momentum and reversal | 0.62 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 1.07 |
| rank IC x 100 | 0.18 | 0.23 |
| IC t-stat | 3.37 | 4.12 |
| P&L t-stat, gross, unsmoothed | 1.96 | 2.29 |
| Sharpe, gross, best-net half-life | 0.63 | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 | 0.72 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.63 | **0.62** | 0.19 | -0.08 | 0.01 |
| unsmoothed (h0) | 0.60 | 0.59 | 0.13 | -0.06 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.00 | -0.02 | -0.01 | 0.01 | -0.06 | 0.07 | 0.00 | 0.03 | 0.04 | -0.05 | -0.02 | 0.03 | -0.00 | 0.04 | 0.02 | 0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.51 | 0.60 | 5.17% | 0.66% | 5.3% |
| 2 | 0.52 | 0.60 | 5.19% | 0.58% | 4.6% |
| 5 | 0.49 | 0.57 | 4.88% | 0.55% | 4.4% |
| 10 | 0.48 | 0.56 | 4.74% | 0.54% | 4.3% |
| 20 | 0.49 | 0.57 | 4.88% | 0.53% | 4.2% |
| 40 | 0.53 | 0.61 | 5.29% | 0.52% | 4.1% |
| 60 | 0.55 | 0.63 | 5.53% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.17 | 0.16 | 0.15 | 0.16 | 0.17 | 0.18 | 0.19 | 0.19 | 0.18 | 0.20 | 0.21 | 0.20 | 0.18 | 0.18 | 0.17 | 0.17 | 0.18 | 0.18 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | 1.25 | 1.21 | 1.01 | 0.96 | 1.25 | 1.21 |
| 2013 | -0.01 | 1.59 | 1.52 | 1.79 | 1.70 | 1.59 | 1.52 |
| 2014 | 0.16 | 0.16 | 0.09 | 0.66 | 0.58 | 0.16 | 0.09 |
| 2015 | 0.04 | 0.02 | -0.07 | -0.11 | -0.22 | 0.02 | -0.07 |
| 2016 | 0.01 | -1.93 | -2.02 | -1.46 | -1.57 | -1.93 | -2.02 |
| 2017 | -0.09 | -0.86 | -0.95 | -0.99 | -1.10 | -0.86 | -0.95 |
| 2018 | 0.68 | 1.58 | 1.48 | 1.44 | 1.32 | 1.58 | 1.48 |
| 2019 | 0.21 | 0.27 | 0.17 | 0.53 | 0.43 | 0.27 | 0.17 |
| 2020 | 0.34 | 1.72 | 1.63 | 1.30 | 1.19 | 1.72 | 1.63 |
| 2021 | 0.40 | 1.76 | 1.67 | 1.25 | 1.16 | 1.76 | 1.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.63

- Top 1% of name-days: 15% of the gross P&L (14% of the absolute contributions); top 10 names: 50%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 6.95% against 6.30%).
- Against the market: long side 4.56% a year (Sharpe 0.32), short side 1.62% (Sharpe 0.12; positive = its names lagged the market); long share 74%. Raw: long 11.92%, short -5.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 2.62% | 0.38 | 0.40 |
| mid | 13% | 0.80% | 0.11 | 0.41 |
| high | 46% | 2.88% | 0.63 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ISIS@2004-01-02 | IONS | 1.073% | 17.0% | 2476 |
| HTI@2004-11-01 | HALO | 0.920% | 14.6% | 2429 |
| AVII@2004-01-02 | SRPT | 0.911% | 14.5% | 2328 |
| ITMN@2004-01-02 |  | -0.785% | -12.5% | 630 |
| TSRO@2012-06-28 |  | -0.725% | -11.5% | 1407 |
| MDV@2006-03-15 |  | 0.674% | 10.7% | 1155 |
| PCRX@2011-02-03 | PCRX | -0.613% | -9.7% | 2347 |
| VVUS@2004-01-02 | VVUS | 0.571% | 9.1% | 588 |
| AXSM@2015-11-19 | AXSM | 0.549% | 8.7% | 695 |
| SGEN@2004-01-02 | SGEN | 0.543% | 8.6% | 2476 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.06367 | 199.7% | 12.7169% | 20.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.04700 | 97.6% | -4.5886% | -7.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.02616 | 170.8% | -4.4680% | -7.1% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.08126 | 54.5% | -4.4247% | -7.0% |  |
| 2012-07-16 | ALNY@2004-05-28 | ALNY | 0.07589 | 53.0% | 4.0247% | 6.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.03951 | 95.9% | 3.7902% | 6.0% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.07615 | -49.8% | -3.7896% | -6.0% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.03534 | 92.4% | 3.2658% | 5.2% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.03766 | -85.4% | -3.2143% | -5.1% | yes |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.02957 | 108.0% | -3.1943% | -5.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.60

- Top 1% of name-days: 24% of the gross P&L (13% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 6.23% against 6.08%).
- Against the market: long side 5.08% a year (Sharpe 0.36), short side 0.87% (Sharpe 0.07; positive = its names lagged the market); long share 85%. Raw: long 12.43%, short -6.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 1.71% | 0.25 | 0.41 |
| mid | 37% | 2.22% | 0.30 | 0.41 |
| high | 35% | 2.15% | 0.49 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HTI@2004-11-01 | HALO | 0.891% | 14.7% | 1748 |
| AVII@2004-01-02 | SRPT | 0.813% | 13.4% | 2305 |
| ISIS@2004-01-02 | IONS | 0.719% | 11.8% | 1769 |
| TSRO@2012-06-28 |  | -0.688% | -11.3% | 1407 |
| ITMN@2004-01-02 |  | -0.668% | -11.0% | 630 |
| SGEN@2004-01-02 | SGEN | 0.549% | 9.0% | 2412 |
| PCRX@2011-02-03 | PCRX | -0.542% | -8.9% | 1152 |
| AMLN@2004-01-02 |  | -0.532% | -8.7% | 130 |
| VVUS@2004-01-02 | VVUS | 0.531% | 8.7% | 588 |
| MDV@2006-03-15 |  | 0.512% | 8.4% | 650 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.06690 | 199.7% | 13.3612% | 22.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.04362 | 97.6% | -4.2585% | -7.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.02396 | 170.8% | -4.0922% | -6.7% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.07361 | 54.5% | -4.0081% | -6.6% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.04039 | 95.9% | 3.8749% | 6.4% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.07554 | -49.8% | -3.7593% | -6.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.02678 | 130.4% | 3.4927% | 5.8% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.03753 | 92.4% | 3.4686% | 5.7% |  |
| 2012-07-16 | ALNY@2004-05-28 | ALNY | 0.06499 | 53.0% | 3.4470% | 5.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.01338 | 230.9% | 3.0894% | 5.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.20 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **30,144**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
