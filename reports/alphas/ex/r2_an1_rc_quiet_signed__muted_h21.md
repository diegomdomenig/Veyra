# r2_an1_rc_quiet_signed__muted_h21

As muted, DECAY 21.

Family AN, catalogue idea AN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.41 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.68 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 39% / 30% / -20% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.54 |
| IC t-stat (Newey-West, 10 lags) | 1.79 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0043 / 2.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.13 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.16 |
| annual return, net of 5 bps | 0.38% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.36% / 0.80% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.64 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.37 | 0.48 |
| residual Sharpe after momentum and reversal | 0.41 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.83 |
| rank IC x 100 | 0.07 | 0.07 |
| IC t-stat | 1.79 | 1.51 |
| P&L t-stat, gross, unsmoothed | 1.13 | 1.47 |
| Sharpe, gross, best-net half-life | 0.53 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.32 |
| best-net half-life | 40 | 20 |
| style R² | 0.06 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.54 | **0.41** | 0.01 | 0.12 | 0.03 |
| unsmoothed (h0) | 0.37 | 0.26 | 0.02 | 0.17 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.14 | 0.04 | -0.02 | 0.01 | 0.02 | 0.03 | -0.17 | -0.01 | -0.10 | -0.06 | 0.02 | 0.03 | 0.05 | 0.02 | 0.06 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.48 | 0.37 | -2.19% | 3.65% | 29.0% |
| 2 | -0.22 | 0.37 | -0.91% | 2.22% | 17.6% |
| 5 | -0.05 | 0.46 | -0.18% | 1.59% | 12.6% |
| 10 | 0.02 | 0.47 | 0.07% | 1.15% | 9.1% |
| 20 | 0.13 | 0.54 | 0.35% | 0.80% | 6.3% |
| 40 | 0.17 | 0.53 | 0.38% | 0.57% | 4.5% |
| 60 | 0.14 | 0.48 | 0.31% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.06 | 0.07 | 0.07 | 0.07 | 0.07 | 0.09 | 0.05 | 0.07 | 0.04 | 0.05 | 0.06 | 0.06 | 0.04 | 0.02 | 0.06 | 0.01 | -0.00 | 0.00 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | 0.36 | 0.04 | -0.18 | -1.14 | 0.06 | -0.18 |
| 2013 | 0.10 | 1.71 | 1.09 | 1.16 | 0.00 | 1.42 | 0.88 |
| 2014 | 0.15 | 0.38 | -0.03 | 0.18 | -0.70 | 0.78 | 0.40 |
| 2015 | 0.12 | 0.53 | 0.15 | 0.57 | -0.35 | 0.53 | 0.16 |
| 2016 | -0.13 | -0.87 | -1.29 | 0.35 | -0.50 | -1.03 | -1.42 |
| 2017 | 0.14 | 1.33 | 0.90 | 1.46 | 0.51 | 1.57 | 1.14 |
| 2018 | 0.26 | 1.00 | 0.58 | 1.23 | 0.31 | 0.87 | 0.48 |
| 2019 | 0.09 | 1.41 | 0.97 | 0.33 | -0.60 | 1.45 | 1.04 |
| 2020 | -0.12 | -0.63 | -0.98 | -1.12 | -1.72 | -0.57 | -0.90 |
| 2021 | 0.20 | 1.12 | 0.71 | 0.66 | -0.07 | 1.54 | 1.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.54

- Top 1% of name-days: 39% of the gross P&L (30% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.68% against 1.40%).
- Against the market: long side 0.43% a year (Sharpe 0.16), short side 0.94% (Sharpe 0.34; positive = its names lagged the market); long share 31%. Raw: long 8.30%, short -6.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -16% | -0.23% | -0.20 | 0.10 |
| mid | 83% | 1.15% | 0.66 | 0.29 |
| high | 34% | 0.47% | 0.24 | 0.60 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.170% | -12.2% | 2328 |
| APA@2004-01-02 | APA | -0.164% | -11.7% | 2496 |
| ESPR@2013-06-26 | ESPR | 0.155% | 11.1% | 1750 |
| WLL@2004-01-02 | WLL | 0.138% | 9.9% | 1971 |
| ALB@2004-01-02 | ALB | -0.117% | -8.4% | 2009 |
| FET@2012-04-12 | FET | -0.115% | -8.2% | 1427 |
| HAL@2004-01-02 | HAL | -0.112% | -8.0% | 2297 |
| VRX@2004-01-02 | BHC | 0.111% | 8.0% | 1059 |
| HP@2004-01-02 | HP | -0.105% | -7.5% | 2517 |
| TNDM@2013-11-14 | TNDM | 0.104% | 7.4% | 903 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.01158 | 199.7% | -2.3137% | -16.6% |  |
| 2018-11-14 | SWCH@2017-10-06 | SWCH | 0.03008 | -23.7% | -0.7113% | -5.1% |  |
| 2019-09-16 | WLL@2004-01-02 | WLL | -0.01352 | 48.9% | -0.6616% | -4.7% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00806 | 74.1% | 0.5973% | 4.3% |  |
| 2020-11-09 | PKw@2016-12-13 | PK | 0.01264 | 40.3% | 0.5094% | 3.6% |  |
| 2014-12-17 | DRIV@2004-01-02 | DRIV | 0.01148 | 42.8% | 0.4912% | 3.5% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00478 | 97.6% | -0.4666% | -3.3% |  |
| 2017-11-07 | TRUE@2014-05-16 | TRUE | 0.01254 | -35.3% | -0.4420% | -3.2% |  |
| 2012-08-07 | FOSL@2004-01-02 | FOSL | -0.01339 | 31.5% | -0.4217% | -3.0% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.00774 | -53.9% | -0.4168% | -3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.37

- Top 1% of name-days: -87% of the gross P&L (13% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 2.14% against 1.71%).
- Against the market: long side 0.67% a year (Sharpe 0.17), short side 1.03% (Sharpe 0.25; positive = its names lagged the market); long share 39%. Raw: long 8.55%, short -6.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3% | -0.05% | -0.03 | 0.09 |
| mid | 78% | 1.34% | 0.44 | 0.28 |
| high | 24% | 0.42% | 0.11 | 0.62 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APA@2004-01-02 | APA | -0.384% | -22.4% | 461 |
| HP@2004-01-02 | HP | -0.257% | -15.0% | 620 |
| ITMN@2004-01-02 | ITMN | -0.253% | -14.8% | 42 |
| GG@2004-01-02 | GG | -0.194% | -11.3% | 415 |
| NOI@2004-01-02 | NOV | 0.193% | 11.3% | 401 |
| FSLR@2006-11-17 | FSLR | 0.187% | 10.9% | 286 |
| EOG@2004-01-02 | EOG | 0.186% | 10.8% | 640 |
| CPA@2005-12-15 | CPA | 0.185% | 10.8% | 373 |
| DO@2004-01-02 | DO | 0.175% | 10.2% | 554 |
| EXXI@2007-08-01 | EXXI | 0.172% | 10.1% | 42 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-08-25 | ITMN@2004-01-02 | ITMN | -0.06330 | 35.4% | -2.2414% | -13.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.01101 | 130.4% | -1.4365% | -8.4% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.02527 | -53.9% | -1.3612% | -8.0% |  |
| 2020-11-09 | FANG@2012-10-12 | FANG | -0.03740 | 31.0% | -1.1580% | -6.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00576 | 199.7% | -1.1509% | -6.7% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.02345 | 48.1% | 1.1292% | 6.6% |  |
| 2020-11-09 | XHR@2015-02-04 | XHR | 0.03052 | 35.2% | 1.0729% | 6.3% |  |
| 2020-03-10 | TNK@2007-12-13 | TNK | -0.02930 | 35.6% | -1.0443% | -6.1% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.01781 | 54.5% | -0.9698% | -5.7% |  |
| 2021-11-24 | JWN@2004-01-02 | JWN | -0.03244 | -29.0% | 0.9418% | 5.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.14 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **87,229**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
