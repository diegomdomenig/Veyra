# r2_nw41_rumor_unconfirmed_fade__small

As main, small half only (market-cap rank > 1,000).

Family NW, catalogue idea NW41; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.55 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.73 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -27% / 41% / -47% |
| rank IC (1 session ahead), mean | -0.0084 |
| IC information ratio, annualised | -1.09 |
| IC t-stat (Newey-West, 10 lags) | -3.29 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0108 / -1.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.30 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | -0.02 |
| annual return, net of 5 bps | 1.81% |
| daily turnover | 4.9% |
| cost-model cost a year | 2.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.54% / 3.19% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.54 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.38 | 0.35 |
| residual Sharpe after momentum and reversal | 0.55 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.74 |
| rank IC x 100 | -0.84 | 0.01 |
| IC t-stat | -3.29 | 0.04 |
| P&L t-stat, gross, unsmoothed | 1.30 | 1.24 |
| Sharpe, gross, best-net half-life | 0.56 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.42 |
| best-net half-life | 20 | 20 |
| style R² | 0.09 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.56 | **0.55** | -0.01 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.38 | 0.35 | 0.05 | 0.05 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.07 | -0.06 | 0.03 | -0.01 | -0.23 | 0.00 | -0.01 | 0.06 | -0.05 | 0.06 | 0.05 | 0.06 | -0.00 | -0.00 | 0.09 | 0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.05 | 0.38 | 0.39% | 2.46% | 19.5% |
| 2 | 0.13 | 0.37 | 1.03% | 1.54% | 12.2% |
| 5 | 0.10 | 0.29 | 0.68% | 1.14% | 9.1% |
| 10 | 0.29 | 0.50 | 1.58% | 0.84% | 6.7% |
| 20 | 0.38 | 0.56 | 1.81% | 0.61% | 4.9% |
| 40 | 0.35 | 0.52 | 1.55% | 0.50% | 4.0% |
| 60 | 0.31 | 0.48 | 1.33% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.84 | -0.80 | -0.70 | -0.69 | -0.76 | -0.85 | -0.87 | -0.73 | -0.78 | -0.85 | -0.90 | -1.03 | -1.10 | -1.12 | -1.10 | -1.09 | -1.12 | -1.15 | -1.10 | -1.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.73 | 0.78 | 0.59 | 1.41 | 1.01 | 0.78 | 0.59 |
| 2013 | -1.03 | 0.86 | 0.69 | 0.05 | -0.37 | 0.86 | 0.69 |
| 2014 | -2.05 | 1.70 | 1.53 | 2.65 | 2.33 | 1.70 | 1.53 |
| 2015 | -0.10 | 1.29 | 1.07 | 0.46 | 0.09 | 1.29 | 1.07 |
| 2016 | 0.01 | 0.15 | -0.08 | -0.62 | -0.93 | 0.15 | -0.08 |
| 2017 | -0.67 | 1.01 | 0.75 | 0.54 | 0.06 | 1.01 | 0.75 |
| 2018 | 0.29 | -0.84 | -1.06 | -1.17 | -1.61 | -0.84 | -1.06 |
| 2019 | -0.54 | 1.01 | 0.80 | 0.72 | 0.29 | 1.01 | 0.80 |
| 2020 | -0.61 | 0.13 | -0.02 | 0.87 | 0.56 | 0.13 | -0.02 |
| 2021 | -2.21 | 0.04 | -0.09 | -0.41 | -0.61 | 0.04 | -0.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.56

- Top 1% of name-days: -27% of the gross P&L (41% of the absolute contributions); top 10 names: -47%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 3.20% against 2.67%).
- Against the market: long side -0.54% a year (Sharpe -0.20), short side 3.19% (Sharpe 0.58; positive = its names lagged the market); long share -20%. Raw: long 7.32%, short -4.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 1.55% | 0.50 | 0.32 |
| mid | 14% | 0.38% | 0.11 | 0.41 |
| high | 28% | 0.74% | 0.22 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.296% | 11.1% | 504 |
| TWOU@2014-03-28 | TWOU | -0.253% | -9.5% | 1595 |
| CODX@2017-07-12 | CODX | -0.253% | -9.5% | 442 |
| TDSC@2004-01-02 | DDD | 0.252% | 9.4% | 2434 |
| LEAP@2005-06-29 |  | -0.249% | -9.3% | 564 |
| TLRY@2018-07-19 | TLRY | -0.246% | -9.2% | 588 |
| NVAX@2004-01-02 | NVAX | -0.222% | -8.3% | 975 |
| FOSL@2004-01-02 | FOSL | -0.195% | -7.3% | 2053 |
| GEB@2004-01-02 | INO | -0.194% | -7.3% | 1305 |
| GME@2004-01-02 | GME | -0.182% | -6.8% | 2285 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.02417 | 112.4% | -2.7169% | -10.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.01736 | 103.9% | -1.8042% | -6.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.01606 | 97.6% | -1.5681% | -5.9% |  |
| 2021-02-23 | WKHS@2016-01-07 | WKHS | -0.02859 | -47.5% | 1.3571% | 5.1% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | -0.02312 | -57.2% | 1.3217% | 5.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.01502 | 87.7% | -1.3176% | -4.9% |  |
| 2020-06-23 | GEB@2004-01-02 | INO | -0.03178 | 41.0% | -1.3025% | -4.9% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.01656 | 76.6% | -1.2681% | -4.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01311 | -92.8% | 1.2162% | 4.6% | yes |
| 2021-04-22 | OCGN@2019-09-30 | OCGN | -0.02794 | 42.9% | -1.1992% | -4.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.38

- Top 1% of name-days: 53% of the gross P&L (53% of the absolute contributions); top 10 names: 50%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 4.35% against 3.07%).
- Against the market: long side -0.80% a year (Sharpe -0.31), short side 3.84% (Sharpe 0.44; positive = its names lagged the market); long share -26%. Raw: long 5.08%, short -2.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.35% | 0.09 | 0.27 |
| mid | 14% | 0.42% | 0.08 | 0.34 |
| high | 75% | 2.29% | 0.40 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.808% | 26.3% | 436 |
| LEAP@2005-06-29 |  | -0.600% | -19.5% | 437 |
| CRSP@2016-10-19 | CRSP | -0.456% | -14.8% | 818 |
| TDSC@2004-01-02 | DDD | 0.432% | 14.1% | 2092 |
| WFR@2004-01-02 | SUNE | 0.356% | 11.6% | 528 |
| HOME@2016-08-04 |  | 0.344% | 11.2% | 561 |
| TSRA@2004-01-02 | XPER | 0.339% | 11.1% | 2143 |
| AVII@2004-01-02 | SRPT | -0.334% | -10.9% | 1965 |
| IPOA@2017-09-29 | SPCE | 0.330% | 10.8% | 439 |
| QEPw@2010-06-16 | QEP | 0.302% | 9.8% | 1640 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.04831 | 134.8% | -6.5141% | -21.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.04323 | 112.4% | -4.8593% | -15.9% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.05910 | 73.9% | -4.3646% | -14.2% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | -0.06401 | 67.6% | -4.3275% | -14.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.03691 | -92.8% | 3.4234% | 11.2% | yes |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.03780 | 76.6% | -2.8948% | -9.4% |  |
| 2021-09-09 | GEVO@2011-02-09 | GEVO | -0.07359 | 37.1% | -2.7325% | -8.9% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.03970 | 67.9% | -2.6943% | -8.8% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.05069 | -51.9% | 2.6283% | 8.6% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.04034 | -60.0% | 2.4205% | 7.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.82 | -0.70 | -0.72 |

## Trials

Trials in this window, every evaluation counted: **79,641**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
