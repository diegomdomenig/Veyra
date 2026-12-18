# r2_sh14_rally_shorted_divergence__large

SH14: a month-long rise with shorting rising into it reverses, one with shorting falling stands; raw = -up * T, up = max(RR_s / (sigma_63 sqrt s), 0) with RR_s the industry-relative (leave-one-out SIC2) log return over s sessions, T = SH4's trend of the daily FINRA logit short ratio q* (mean over the s sessions against the mean of the l sessions before, in units of their sd / sqrt s, clipped to +-5); 0 where RR_s <= 0; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (21, 126), traded in the more liquid half only (mirror).

Family SH, catalogue idea SH14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.54 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.67 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 40% / 15% / -25% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.55 |
| IC t-stat (Newey-West, 10 lags) | 1.77 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 48% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.34 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.08 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 0.11% |
| daily turnover | 4.2% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.27% / 0.65% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.54 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.44 | 0.39 |
| residual Sharpe after momentum and reversal | 0.54 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.53 |
| rank IC x 100 | 0.11 | 0.09 |
| IC t-stat | 1.77 | 1.33 |
| P&L t-stat, gross, unsmoothed | 1.34 | 1.19 |
| Sharpe, gross, best-net half-life | 0.64 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.64 | **0.54** | 0.05 | 0.03 | 0.03 |
| unsmoothed (h0) | 0.44 | 0.29 | 0.04 | 0.05 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.11 | 0.04 | -0.06 | 0.01 | 0.04 | 0.13 | -0.10 | -0.07 | 0.11 | -0.03 | 0.02 | -0.01 | 0.02 | 0.06 | 0.09 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.63 | 0.44 | -3.63% | 3.99% | 31.7% |
| 2 | -1.23 | 0.41 | -1.71% | 2.02% | 16.1% |
| 5 | -0.83 | 0.38 | -1.14% | 1.41% | 11.2% |
| 10 | -0.58 | 0.39 | -0.78% | 1.06% | 8.4% |
| 20 | -0.33 | 0.46 | -0.43% | 0.78% | 6.2% |
| 40 | -0.05 | 0.59 | -0.06% | 0.60% | 4.8% |
| 60 | 0.08 | 0.64 | 0.11% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.11 | 0.07 | 0.10 | 0.11 | 0.12 | 0.07 | 0.08 | 0.06 | 0.09 | 0.11 | 0.10 | 0.15 | 0.14 | 0.16 | 0.10 | 0.13 | 0.15 | 0.16 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 1.42 | 0.68 | 1.54 | -2.09 | 1.42 | 0.68 |
| 2013 | 0.35 | 0.78 | 0.09 | 2.63 | -1.65 | 0.78 | 0.09 |
| 2014 | 0.26 | -0.07 | -0.71 | -0.02 | -3.97 | -0.07 | -0.71 |
| 2015 | -0.20 | -0.45 | -1.09 | 0.21 | -3.48 | -0.45 | -1.09 |
| 2016 | 0.04 | 0.87 | 0.26 | -1.30 | -4.51 | 0.87 | 0.26 |
| 2017 | -0.10 | 3.13 | 2.51 | 1.47 | -2.42 | 3.13 | 2.51 |
| 2018 | 0.04 | 0.83 | 0.15 | 1.13 | -2.26 | 0.83 | 0.15 |
| 2019 | 0.16 | 0.25 | -0.34 | -1.72 | -4.84 | 0.25 | -0.34 |
| 2020 | 0.17 | -1.16 | -1.56 | 0.73 | -1.30 | -1.16 | -1.56 |
| 2021 | 0.07 | 2.03 | 1.57 | 0.44 | -1.84 | 2.03 | 1.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.64

- Top 1% of name-days: 40% of the gross P&L (15% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 0.90% against 0.88%).
- Against the market: long side 0.27% a year (Sharpe 0.14), short side 0.65% (Sharpe 0.34; positive = its names lagged the market); long share 29%. Raw: long 8.10%, short -7.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | 0.04 | 0.01 |
| mid | 23% | 0.20% | 0.21 | 0.35 |
| high | 77% | 0.68% | 0.60 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.069% | 7.8% | 894 |
| CLR@2007-05-15 | CLR | -0.068% | -7.6% | 2517 |
| PINS@2019-04-18 | PINS | -0.057% | -6.5% | 428 |
| APA@2004-01-02 | APA | -0.055% | -6.2% | 2496 |
| CLVS@2011-11-16 | CLVS | -0.054% | -6.1% | 1899 |
| APPY@2007-08-28 | RIOT | -0.050% | -5.7% | 411 |
| SQ@2015-11-19 | SQ | -0.044% | -4.9% | 1265 |
| CSIQ@2006-11-09 | CSIQ | -0.043% | -4.8% | 2128 |
| FVRR@2019-06-13 | FVRR | 0.042% | 4.8% | 365 |
| CCw@2015-06-19 | CC | 0.042% | 4.8% | 1371 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00235 | 98.0% | 0.2298% | 2.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00205 | -92.8% | -0.1899% | -2.2% | yes |
| 2020-03-09 | APA@2004-01-02 | APA | 0.00342 | -53.9% | -0.1844% | -2.1% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | -0.00289 | 61.9% | -0.1791% | -2.0% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | -0.00303 | -54.2% | 0.1644% | 1.9% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.00278 | 56.9% | 0.1583% | 1.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00053 | 295.4% | -0.1571% | -1.8% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | 0.00223 | -69.6% | -0.1549% | -1.8% |  |
| 2021-02-11 | APHA@2018-11-02 | APHA | -0.00420 | -35.8% | 0.1504% | 1.7% |  |
| 2016-01-21 | ALKS@2004-01-02 | ALKS | 0.00339 | -44.2% | -0.1499% | -1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.44

- Top 1% of name-days: 78% of the gross P&L (13% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 0.72% against 0.61%).
- Against the market: long side -0.36% a year (Sharpe -0.15), short side 0.99% (Sharpe 0.41; positive = its names lagged the market); long share -58%. Raw: long 7.49%, short -6.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | -0.00% | -0.22 | 0.00 |
| mid | 14% | 0.08% | 0.09 | 0.34 |
| high | 87% | 0.53% | 0.47 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | -0.062% | -10.3% | 322 |
| NVAX@2004-01-02 | NVAX | 0.053% | 8.7% | 880 |
| APPY@2007-08-28 | RIOT | -0.052% | -8.6% | 291 |
| CLR@2007-05-15 | CLR | -0.048% | -7.8% | 2517 |
| THC@2004-01-02 | THC | 0.048% | 7.8% | 2424 |
| URBN@2004-01-02 | URBN | -0.045% | -7.4% | 2517 |
| PBYI@2012-10-19 | PBYI | -0.043% | -7.0% | 1297 |
| CVNA@2017-04-28 | CVNA | 0.041% | 6.8% | 889 |
| AMC@2013-12-18 | AMC | -0.040% | -6.6% | 566 |
| NLSN@2011-01-26 | NLSN | 0.040% | 6.5% | 2482 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00120 | 295.4% | -0.3532% | -5.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00236 | 134.8% | 0.3176% | 5.2% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00225 | -86.4% | -0.1939% | -3.2% | yes |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.00258 | 73.9% | -0.1902% | -3.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00176 | 98.0% | -0.1727% | -2.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00181 | 95.2% | -0.1723% | -2.8% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00253 | 67.9% | 0.1715% | 2.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00181 | 92.7% | 0.1678% | 2.8% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | -0.00327 | -49.7% | 0.1624% | 2.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00190 | -84.5% | -0.1609% | -2.7% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -1.07 | -0.04 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **52,852**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
