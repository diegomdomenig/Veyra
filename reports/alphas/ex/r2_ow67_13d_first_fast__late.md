# r2_ow67_13d_first_fast__late

First 13D of a stake (non-index holder, pct >= 5, no pure deal 13D), v = 1 + clip((pct - 5) / 5, 0, 2) held H sessions from the entry row; only filings accepted after 15:30 (next day, b).

Family OW, catalogue idea OW67; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.05** |
| Sharpe, gross, unsmoothed | -0.09 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.05 / -0.09 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.03 / -0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -773% / 52% / -331% |
| rank IC (1 session ahead), mean | 0.0082 |
| IC information ratio, annualised | 1.13 |
| IC t-stat (Newey-West, 10 lags) | 2.60 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.29 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -1.20 |
| annual return, net of 5 bps | -1.78% |
| daily turnover | 9.2% |
| cost-model cost a year | 7.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / -0.71% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 62% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.05 | -0.04 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.09 | -0.15 |
| residual Sharpe after momentum and reversal | -0.05 | -0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.03 | 0.03 |
| rank IC x 100 | 0.82 | 0.09 |
| IC t-stat | 2.60 | 0.47 |
| P&L t-stat, gross, unsmoothed | -0.29 | -0.48 |
| Sharpe, gross, best-net half-life | -0.06 | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 | -0.21 |
| best-net half-life | 10 | 5 |
| style R² | 0.02 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.05 | **-0.05** | -0.11 | 0.05 | 0.00 |
| unsmoothed (h0) | -0.09 | -0.09 | -0.04 | 0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.02 | -0.04 | 0.03 | 0.01 | 0.02 | -0.09 | -0.06 | -0.01 | 0.04 | 0.05 | 0.02 | 0.00 | 0.02 | -0.04 | 0.02 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | -0.09 | -4.96% | 4.02% | 31.9% |
| 2 | -0.37 | -0.07 | -3.74% | 2.81% | 22.3% |
| 5 | -0.30 | -0.05 | -2.39% | 1.71% | 13.6% |
| 10 | -0.28 | -0.06 | -1.78% | 1.15% | 9.2% |
| 20 | -0.45 | -0.25 | -2.26% | 0.76% | 6.1% |
| 40 | -0.57 | -0.39 | -2.61% | 0.59% | 4.7% |
| 60 | -0.62 | -0.44 | -2.74% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.82 | 0.82 | 0.40 | 0.20 | 0.07 | -0.13 | -0.25 | 0.11 | 0.33 | 0.52 | 0.52 | 0.57 | 0.47 | 0.82 | 0.83 | 0.50 | 0.27 | 0.55 | 0.40 | 0.44 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.89 | -0.94 | -1.26 | -1.41 | -2.04 | -0.63 | -0.95 |
| 2013 | 1.61 | 0.39 | 0.05 | 0.09 | -0.18 | 0.21 | -0.07 |
| 2014 | 1.12 | 1.24 | 0.87 | -0.12 | -0.96 | 1.32 | 1.02 |
| 2015 | 1.25 | 1.12 | 0.78 | 0.96 | 0.32 | 0.90 | 0.60 |
| 2016 | 0.49 | 1.97 | 1.70 | -0.94 | -1.54 | 2.34 | 2.10 |
| 2017 | -0.13 | -1.08 | -1.24 | 1.58 | 1.08 | -1.43 | -1.58 |
| 2018 | -0.38 | 1.41 | 1.15 | 0.52 | 0.00 | 1.22 | 1.00 |
| 2019 | 0.15 | -0.82 | -1.09 | -0.02 | -0.56 | -1.15 | -1.38 |
| 2020 | 2.01 | -1.11 | -1.27 | -1.39 | -1.66 | -0.99 | -1.14 |
| 2021 | 3.18 | -1.16 | -1.41 | 0.31 | -0.14 | -0.95 | -1.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.05

- Top 1% of name-days: -773% of the gross P&L (52% of the absolute contributions); top 10 names: -331%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.22% against -0.44%).
- Against the market: long side -0.25% a year (Sharpe -0.03), short side -0.20% (Sharpe -0.06; positive = its names lagged the market); long share 55%. Raw: long 8.00%, short -8.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -248% | 1.09% | 0.23 | 0.32 |
| mid | 316% | -1.39% | -0.22 | 0.33 |
| high | 32% | -0.14% | -0.03 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXON@2015-06-11 | AXON | -0.932% | 212.6% | 181 |
| CWEI@2004-01-02 |  | 0.832% | -189.7% | 1260 |
| PDX@2004-01-02 | MD | -0.748% | 170.5% | 2386 |
| FLGT@2016-09-29 | FLGT | 0.654% | -149.2% | 432 |
| DESP@2017-09-20 | DESP | 0.550% | -125.5% | 432 |
| TRNE@2019-05-03 | DM | -0.457% | 104.1% | 224 |
| SWIR@2004-01-02 | SWIR | 0.451% | -102.9% | 1823 |
| CRSP@2016-10-19 | CRSP | 0.373% | -85.0% | 919 |
| SEND@2017-11-15 |  | 0.365% | -83.2% | 80 |
| FMI@2013-09-25 |  | 0.364% | -83.1% | 839 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | WPXw@2011-12-12 | WPX | 0.30416 | 37.4% | 11.3882% | -260.0% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | 0.14244 | -73.9% | -10.5256% | 240.4% |  |
| 2020-03-18 | WPXw@2011-12-12 | WPX | 0.30646 | -27.5% | -8.4250% | 192.4% |  |
| 2018-11-07 | SEND@2017-11-15 | SEND | 0.18732 | 35.5% | 6.6575% | -152.0% |  |
| 2020-03-17 | WPXw@2011-12-12 | WPX | 0.32131 | -14.7% | -4.7113% | 107.6% |  |
| 2019-09-12 | MW@2004-01-02 | TLRD | 0.13367 | -29.8% | -3.9896% | 91.1% |  |
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.14590 | 24.4% | 3.5546% | -81.2% |  |
| 2012-07-16 | GDI@2004-01-02 | GDI | 0.36880 | -8.6% | -3.1863% | 72.8% |  |
| 2020-04-17 | SWIR@2004-01-02 | SWIR | 0.13669 | 22.6% | 3.0938% | -70.6% |  |
| 2020-03-24 | WPXw@2011-12-12 | WPX | 0.22009 | 12.9% | 2.8350% | -64.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.09

- Top 1% of name-days: -57% of the gross P&L (55% of the absolute contributions); top 10 names: -257%.
- Returns clipped at ±30%: gross Sharpe -0.07 (return a year -0.61% against -0.78%).
- Against the market: long side -1.31% a year (Sharpe -0.13), short side 0.55% (Sharpe 0.16; positive = its names lagged the market); long share 172%. Raw: long 5.08%, short -5.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -113% | 0.89% | 0.16 | 0.21 |
| mid | 234% | -1.83% | -0.30 | 0.21 |
| high | -21% | 0.16% | 0.02 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PDX@2004-01-02 | MD | -1.117% | 142.4% | 1571 |
| NCLH@2013-01-18 | NCLH | 0.806% | -102.7% | 1291 |
| ARIA@2004-01-02 |  | -0.802% | 102.3% | 806 |
| CUTR@2004-03-31 | CUTR | 0.593% | -75.7% | 625 |
| CRSP@2016-10-19 | CRSP | 0.499% | -63.6% | 594 |
| MW@2004-01-02 | TLRD | 0.446% | -56.8% | 1228 |
| OCN@2004-01-02 | OCN | 0.427% | -54.4% | 707 |
| EGRX@2014-02-12 | EGRX | 0.395% | -50.4% | 1060 |
| AXON@2015-06-11 | AXON | 0.389% | -49.6% | 117 |
| FMI@2013-09-25 |  | 0.383% | -48.9% | 561 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | WPXw@2011-12-12 | WPX | 0.30442 | 37.4% | 11.3975% | -145.5% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | 0.23966 | -44.4% | -10.6515% | 136.0% |  |
| 2020-03-18 | WPXw@2011-12-12 | WPX | 0.30725 | -27.5% | -8.4468% | 107.8% |  |
| 2020-02-20 | PDX@2004-01-02 | MD | 0.35214 | -21.2% | -7.4561% | 95.2% |  |
| 2020-11-16 | GMS@2016-05-26 | GMS | 0.32374 | 17.3% | 5.5942% | -71.4% |  |
| 2018-11-07 | SEND@2017-11-15 | SEND | 0.15665 | 35.5% | 5.5677% | -71.1% |  |
| 2020-04-29 | CAKE@2004-01-02 | CAKE | 0.36671 | 14.2% | 5.2093% | -66.5% |  |
| 2020-03-17 | WPXw@2011-12-12 | WPX | 0.32131 | -14.7% | -4.7113% | 60.1% |  |
| 2021-02-23 | CDXS@2010-04-22 | CDXS | 0.36702 | -11.6% | -4.2585% | 54.4% |  |
| 2017-02-07 | FMI@2013-09-25 | FMI | 0.30903 | 12.3% | 3.8035% | -48.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.45 | 0.49 | 0.97 |

## Trials

Trials in this window, every evaluation counted: **53,034**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
