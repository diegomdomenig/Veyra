# r2_xs11_uncovered_filing__covered

Complement of (i): the same filings that had a non-LIST article in t0-1 .. t0+1; z0 decayed over 15 sessions from t0+2.

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.37 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.42 / 0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 23% / 14% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.16 |
| IC t-stat (Newey-West, 10 lags) | -0.50 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.49 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.04 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.49 |
| annual return, net of 5 bps | 0.08% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.10% / 1.00% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.49 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.16 | 0.09 |
| residual Sharpe after momentum and reversal | 0.37 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.49 |
| rank IC x 100 | -0.02 | -0.03 |
| IC t-stat | -0.50 | -0.64 |
| P&L t-stat, gross, unsmoothed | 0.49 | 0.27 |
| Sharpe, gross, best-net half-life | 0.43 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.43 | **0.37** | 0.10 | -0.01 | 0.05 |
| unsmoothed (h0) | 0.16 | 0.33 | 0.04 | -0.27 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.20 | -0.16 | -0.08 | 0.06 | -0.05 | -0.11 | 0.21 | 0.00 | 0.08 | 0.17 | -0.06 | -0.06 | -0.01 | -0.03 | 0.06 | 0.12 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.83 | 0.16 | -3.91% | 4.43% | 35.1% |
| 2 | -0.62 | 0.11 | -2.49% | 2.66% | 21.1% |
| 5 | -0.54 | 0.07 | -1.86% | 1.84% | 14.6% |
| 10 | -0.39 | 0.15 | -1.12% | 1.28% | 10.2% |
| 20 | -0.20 | 0.27 | -0.48% | 0.86% | 6.9% |
| 40 | -0.03 | 0.38 | -0.06% | 0.61% | 4.9% |
| 60 | 0.04 | 0.43 | 0.08% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | 0.02 | 0.02 | 0.02 | 0.03 | 0.03 | 0.04 | -0.01 | 0.02 | 0.02 | 0.03 | 0.04 | 0.03 | 0.05 | 0.09 | 0.05 | 0.08 | 0.09 | 0.06 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | 0.57 | 0.15 | -0.56 | -1.46 | 0.57 | 0.15 |
| 2013 | -0.26 | -0.68 | -1.15 | -1.16 | -2.67 | -0.68 | -1.15 |
| 2014 | 0.14 | 2.01 | 1.49 | 1.89 | 0.62 | 2.01 | 1.49 |
| 2015 | -0.03 | 1.48 | 1.04 | -1.04 | -2.31 | 1.48 | 1.04 |
| 2016 | -0.14 | 1.24 | 0.79 | -0.08 | -1.14 | 1.24 | 0.79 |
| 2017 | -0.16 | 2.73 | 2.33 | 0.87 | -0.32 | 2.73 | 2.33 |
| 2018 | 0.08 | 2.09 | 1.73 | 0.13 | -0.96 | 2.09 | 1.73 |
| 2019 | -0.02 | -1.49 | -1.88 | -0.71 | -1.63 | -1.49 | -1.88 |
| 2020 | 0.30 | -1.37 | -1.68 | 1.25 | 0.58 | -1.37 | -1.68 |
| 2021 | -0.09 | -0.62 | -0.96 | 0.45 | -0.44 | -0.62 | -0.96 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.43

- Top 1% of name-days: 48% of the gross P&L (23% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.80% against 0.85%).
- Against the market: long side -0.10% a year (Sharpe -0.06), short side 1.00% (Sharpe 0.55; positive = its names lagged the market); long share -11%. Raw: long 7.70%, short -6.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 80% | 0.69% | 0.57 | 0.25 |
| mid | 15% | 0.13% | 0.11 | 0.32 |
| high | 5% | 0.04% | 0.03 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 |  | 0.157% | 18.4% | 926 |
| BLCM@2014-12-18 | BLCM | 0.112% | 13.2% | 714 |
| KEYW@2010-10-01 | KEYW | 0.112% | 13.1% | 462 |
| TERP@2014-07-18 |  | -0.089% | -10.4% | 1276 |
| PBYI@2012-10-19 | PBYI | -0.089% | -10.4% | 1810 |
| MARA@2014-07-28 | MARA | -0.087% | -10.2% | 251 |
| ONNN@2004-01-02 | ON | 0.086% | 10.1% | 2517 |
| TRWH@2019-03-29 | BALY | -0.084% | -9.8% | 442 |
| PLUG@2004-01-02 | PLUG | 0.084% | 9.8% | 438 |
| WLL@2004-01-02 | WLL | -0.084% | -9.8% | 1971 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00699 | 74.6% | -0.5212% | -6.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00413 | 120.1% | -0.4960% | -5.8% |  |
| 2012-05-15 | CSOD@2011-03-17 | CSOD | -0.03216 | 14.7% | -0.4725% | -5.5% |  |
| 2020-05-06 | BYND@2019-05-02 | BYND | 0.01735 | 26.0% | 0.4513% | 5.3% |  |
| 2020-02-04 | NVTL@2004-01-02 | INSG | -0.05736 | 7.8% | -0.4487% | -5.3% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | 0.00617 | -68.8% | -0.4246% | -5.0% |  |
| 2020-02-10 | NVTL@2004-01-02 | INSG | -0.04665 | 8.7% | -0.4062% | -4.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00224 | 172.2% | 0.3855% | 4.5% |  |
| 2016-11-03 | GBT@2015-08-12 | GBT | 0.02716 | -14.2% | -0.3847% | -4.5% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.00780 | -48.4% | 0.3781% | 4.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.16

- Top 1% of name-days: 160% of the gross P&L (15% of the absolute contributions); top 10 names: 73%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.20% against 0.76%).
- Against the market: long side 0.13% a year (Sharpe 0.04), short side 0.67% (Sharpe 0.18; positive = its names lagged the market); long share 17%. Raw: long 7.93%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.11% | 0.05 | 0.23 |
| mid | 115% | 0.88% | 0.28 | 0.31 |
| high | -29% | -0.23% | -0.07 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VVUS@2004-01-02 | VVUS | 0.444% | 58.2% | 230 |
| SRNE@2013-10-25 | SRNE | 0.290% | 37.9% | 334 |
| PBYI@2012-10-19 | PBYI | -0.268% | -35.1% | 210 |
| SAVE@2011-05-26 | SAVE | -0.264% | -34.6% | 237 |
| PUMP@2017-03-17 | PUMP | -0.251% | -32.8% | 60 |
| RETA@2016-05-26 | RETA | 0.245% | 32.1% | 50 |
| MRTX@2013-07-15 | MRTX | 0.183% | 24.0% | 135 |
| MNK@2013-07-01 | MNK | 0.180% | 23.6% | 263 |
| OAS@2010-06-17 | OAS | -0.168% | -22.0% | 255 |
| IMMU@2004-01-02 | IMMU | 0.166% | 21.7% | 242 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.04183 | 77.5% | 3.2432% | 42.5% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.03371 | 57.0% | 1.9215% | 25.2% |  |
| 2020-08-26 | CYRX@2015-07-24 | CYRX | 0.04926 | 27.9% | 1.3766% | 18.0% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | 0.02592 | -44.4% | -1.1516% | -15.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.01477 | 74.6% | -1.1017% | -14.4% |  |
| 2020-03-24 | CHEF@2011-07-28 | CHEF | 0.01947 | 55.2% | 1.0747% | 14.1% |  |
| 2020-03-19 | PUMP@2017-03-17 | PUMP | -0.02429 | 39.7% | -0.9653% | -12.7% |  |
| 2012-04-09 | AOL@2009-12-10 | AOL | -0.02174 | 43.3% | -0.9420% | -12.3% |  |
| 2020-10-29 | PINS@2019-04-18 | PINS | 0.03428 | 26.9% | 0.9229% | 12.1% |  |
| 2017-05-22 | PBYI@2012-10-19 | PBYI | -0.02310 | 39.2% | -0.9044% | -11.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | -0.00 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **15,640**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
