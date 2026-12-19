# r2_an14_rc_valuation_vs_fundamental__muted_vrev_h10

As muted_vrev, DECAY 10.

Family AN, catalogue idea AN14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.05** |
| Sharpe, gross, unsmoothed | 1.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.96 / 0.96 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.15 / 1.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 18% / 13% / -11% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.77 |
| IC t-stat (Newey-West, 10 lags) | 2.57 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0082 / 4.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.71 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | 0.47 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 0.97% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.25% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / 1.00% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.05 | 1.03 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.05 | 1.03 |
| residual Sharpe after momentum and reversal | 0.96 | 0.96 |
| Sharpe, gross, returns clipped at ±30% | 1.15 | 1.13 |
| rank IC x 100 | 0.11 | 0.17 |
| IC t-stat | 2.57 | 3.87 |
| P&L t-stat, gross, unsmoothed | 3.71 | 3.75 |
| Sharpe, gross, best-net half-life | 0.91 | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 | 0.44 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.05 | **0.96** | 0.09 | 0.14 | 0.01 |
| unsmoothed (h0) | 1.05 | 0.96 | 0.09 | 0.14 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.11 | 0.13 | 0.01 | 0.02 | 0.04 | 0.29 | -0.21 | 0.10 | -0.05 | -0.19 | -0.07 | -0.11 | -0.05 | 0.10 | 0.16 | 0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 1.05 | -1.04% | 6.46% | 51.2% |
| 2 | -0.16 | 0.70 | -0.69% | 3.41% | 27.0% |
| 5 | -0.03 | 0.68 | -0.11% | 2.16% | 17.1% |
| 10 | 0.18 | 0.77 | 0.49% | 1.41% | 11.2% |
| 20 | 0.40 | 0.90 | 0.91% | 0.91% | 7.2% |
| 40 | 0.47 | 0.91 | 0.95% | 0.63% | 5.0% |
| 60 | 0.50 | 0.91 | 0.97% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.08 | 0.03 | 0.04 | 0.07 | 0.08 | 0.07 | 0.10 | 0.06 | 0.06 | 0.08 | 0.07 | 0.04 | 0.09 | 0.06 | 0.02 | 0.07 | 0.09 | 0.05 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 0.76 | -0.74 | 0.76 | -0.74 | 0.87 | 0.48 |
| 2013 | 0.11 | 2.06 | 0.47 | 2.06 | 0.47 | 1.77 | 1.19 |
| 2014 | 0.18 | 0.72 | -0.49 | 0.72 | -0.49 | 2.24 | 1.82 |
| 2015 | 0.14 | 2.70 | 1.44 | 2.70 | 1.44 | 0.79 | 0.32 |
| 2016 | 0.07 | 0.74 | -0.65 | 0.74 | -0.65 | -1.12 | -1.59 |
| 2017 | 0.07 | 1.26 | 0.06 | 1.26 | 0.06 | 1.33 | 0.90 |
| 2018 | 0.17 | 0.19 | -1.11 | 0.19 | -1.11 | 0.18 | -0.32 |
| 2019 | -0.03 | 0.04 | -1.22 | 0.04 | -1.22 | 0.71 | 0.28 |
| 2020 | 0.25 | 1.82 | 0.79 | 1.82 | 0.79 | 0.36 | 0.07 |
| 2021 | -0.08 | 0.39 | -0.64 | 0.39 | -0.64 | 2.34 | 2.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.05

- Top 1% of name-days: 18% of the gross P&L (13% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 1.15 (return a year 6.06% against 5.67%).
- Against the market: long side 4.29% a year (Sharpe 0.96), short side 1.41% (Sharpe 0.31; positive = its names lagged the market); long share 75%. Raw: long 12.16%, short -6.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 1.62% | 0.65 | 0.10 |
| mid | 21% | 1.21% | 0.37 | 0.27 |
| high | 50% | 2.84% | 0.67 | 0.63 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RIMM@2004-01-02 | BB | 0.420% | 7.4% | 296 |
| ITMN@2004-01-02 | ITMN | -0.365% | -6.4% | 49 |
| MGNX@2013-10-10 | MGNX | -0.332% | -5.9% | 63 |
| HP@2004-01-02 | HP | -0.297% | -5.2% | 478 |
| SM@2004-01-02 | SM | -0.277% | -4.9% | 281 |
| TSLA@2010-06-29 | TSLA | -0.256% | -4.5% | 354 |
| EOG@2004-01-02 | EOG | 0.256% | 4.5% | 462 |
| PTEN@2004-01-02 | PTEN | 0.254% | 4.5% | 341 |
| APA@2004-01-02 | APA | -0.254% | -4.5% | 351 |
| VRX@2004-01-02 | BHC | 0.247% | 4.4% | 186 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-08-25 | ITMN@2004-01-02 | ITMN | -0.09337 | 35.4% | -3.3061% | -5.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.02371 | 130.4% | -3.0923% | -5.5% |  |
| 2017-09-07 | BCRX@2004-01-02 | BCRX | 0.10192 | 20.4% | 2.0754% | 3.7% |  |
| 2015-10-06 | PMCS@2004-01-02 | PMCS | 0.05963 | 33.2% | 1.9774% | 3.5% |  |
| 2020-02-19 | ENPH@2012-03-30 | ENPH | 0.03643 | 42.4% | 1.5461% | 2.7% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.01683 | -87.3% | 1.4701% | 2.6% | yes |
| 2018-09-05 | DLTH@2015-11-20 | DLTH | -0.09316 | 13.3% | -1.2405% | -2.2% |  |
| 2014-06-11 | SYNA@2004-01-02 | SYNA | 0.03987 | 29.0% | 1.1544% | 2.0% |  |
| 2015-12-30 | WTW@2004-01-02 | WTW | 0.06038 | 19.0% | 1.1472% | 2.0% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.01357 | 76.6% | -1.0394% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.25 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **90,225**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
