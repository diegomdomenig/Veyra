# r2_xs11_uncovered_filing__small

As main, small half only (market-cap rank > 1,000 at the start row).

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.30** |
| Sharpe, gross, unsmoothed | -0.10 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.27 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.21 / 0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 58% / 21% / 99% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.08 |
| IC t-stat (Newey-West, 10 lags) | 0.23 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0000 / 0.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.29 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | -0.06% |
| daily turnover | 4.3% |
| cost-model cost a year | 2.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.12% / 0.90% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.41 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.10 | -0.09 |
| residual Sharpe after momentum and reversal | 0.27 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.21 | 0.34 |
| rank IC x 100 | 0.01 | 0.01 |
| IC t-stat | 0.23 | 0.27 |
| P&L t-stat, gross, unsmoothed | -0.29 | -0.28 |
| Sharpe, gross, best-net half-life | 0.30 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | 0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.30 | **0.27** | 0.10 | -0.03 | 0.04 |
| unsmoothed (h0) | -0.10 | 0.05 | -0.04 | -0.28 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.11 | 0.02 | -0.02 | 0.03 | -0.12 | 0.16 | -0.01 | -0.01 | 0.12 | -0.04 | -0.02 | -0.02 | -0.04 | 0.05 | 0.06 | -0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.89 | -0.10 | -5.29% | 4.46% | 35.4% |
| 2 | -0.66 | -0.07 | -3.28% | 2.67% | 21.2% |
| 5 | -0.58 | -0.07 | -2.38% | 1.85% | 14.7% |
| 10 | -0.44 | 0.01 | -1.50% | 1.30% | 10.3% |
| 20 | -0.23 | 0.16 | -0.67% | 0.88% | 7.0% |
| 40 | -0.07 | 0.27 | -0.19% | 0.63% | 5.0% |
| 60 | -0.02 | 0.30 | -0.06% | 0.55% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.01 | 0.03 | 0.06 | 0.07 | 0.07 | 0.01 | 0.08 | 0.08 | 0.05 | 0.06 | 0.06 | 0.02 | 0.02 | 0.00 | 0.01 | 0.03 | 0.01 | -0.01 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.31 | -0.56 | -0.93 | -0.27 | -1.27 | -0.56 | -0.93 |
| 2013 | 0.12 | 0.09 | -0.31 | 0.23 | -0.88 | 0.09 | -0.31 |
| 2014 | 0.06 | -0.35 | -0.71 | -0.37 | -1.39 | -0.35 | -0.71 |
| 2015 | 0.16 | 0.52 | 0.22 | 0.68 | -0.15 | 0.52 | 0.22 |
| 2016 | 0.16 | 0.88 | 0.54 | 2.48 | 1.60 | 0.88 | 0.54 |
| 2017 | 0.02 | 0.29 | -0.07 | -1.74 | -2.30 | 0.29 | -0.07 |
| 2018 | 0.04 | -0.13 | -0.49 | -0.06 | -0.97 | -0.13 | -0.49 |
| 2019 | 0.06 | -0.60 | -0.93 | -0.71 | -1.64 | -0.60 | -0.93 |
| 2020 | -0.07 | 0.86 | 0.59 | 0.46 | -0.08 | 0.86 | 0.59 |
| 2021 | -0.13 | 1.42 | 1.11 | -1.28 | -2.13 | 1.42 | 1.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.30

- Top 1% of name-days: 58% of the gross P&L (21% of the absolute contributions); top 10 names: 99%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.49% against 0.74%).
- Against the market: long side -0.12% a year (Sharpe -0.05), short side 0.90% (Sharpe 0.31; positive = its names lagged the market); long share -16%. Raw: long 7.71%, short -6.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.10% | 0.05 | 0.62 |
| mid | 70% | 0.52% | 0.34 | 0.35 |
| high | 17% | 0.12% | 0.17 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TRNE@2019-05-03 | DM | 0.172% | 23.3% | 224 |
| BCEI@2011-12-15 |  | 0.169% | 22.8% | 1480 |
| GME@2004-01-02 | GME | 0.108% | 14.6% | 796 |
| HNGR@2018-09-12 | HNGR | -0.104% | -14.1% | 356 |
| CDIS@2004-01-02 | HLX | 0.103% | 13.9% | 1968 |
| AMRS@2010-09-28 | AMRS | 0.101% | 13.7% | 235 |
| KPTI@2013-11-06 | KPTI | 0.094% | 12.8% | 1660 |
| THC@2004-01-02 | THC | 0.090% | 12.1% | 1329 |
| NTLA@2016-05-06 | NTLA | 0.088% | 11.8% | 933 |
| SGMS@2004-01-02 | SGMS | -0.087% | -11.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.01679 | -48.4% | -0.8134% | -11.0% |  |
| 2019-09-12 | AAVL@2014-07-31 | ADVM | -0.01549 | -50.3% | 0.7799% | 10.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00237 | 295.4% | 0.7007% | 9.5% |  |
| 2019-11-08 | ANAB@2017-01-26 | ANAB | -0.00876 | -71.8% | 0.6294% | 8.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00492 | 121.7% | 0.5983% | 8.1% |  |
| 2020-12-02 | FCEL@2004-01-02 | FCEL | 0.02812 | -20.0% | -0.5624% | -7.6% |  |
| 2019-09-16 | SEMG@2010-11-11 | SEMG | -0.00816 | 60.5% | -0.4938% | -6.7% |  |
| 2015-10-02 | FOLD@2007-05-31 | FOLD | 0.00842 | -53.5% | -0.4506% | -6.1% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | 0.00897 | 50.0% | 0.4489% | 6.1% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00480 | 92.4% | 0.4440% | 6.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.10

- Top 1% of name-days: 2% of the gross P&L (14% of the absolute contributions); top 10 names: 59%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.40% against -0.58%).
- Against the market: long side -1.90% a year (Sharpe -0.40), short side 1.34% (Sharpe 0.25; positive = its names lagged the market); long share 340%. Raw: long 5.96%, short -6.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 82% | -0.47% | -0.10 | 0.63 |
| mid | 84% | -0.49% | -0.14 | 0.34 |
| high | -65% | 0.38% | 0.22 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.590% | 101.7% | 221 |
| AAVL@2014-07-31 | ADVM | -0.384% | 66.2% | 219 |
| RNT@2004-01-02 | PRG | 0.326% | -56.2% | 376 |
| PENN@2004-01-02 | PENN | 0.275% | -47.4% | 234 |
| CDIS@2004-01-02 | HLX | 0.258% | -44.5% | 437 |
| NABI@2004-01-02 | VXRT | -0.244% | 42.0% | 74 |
| CUBI@2013-05-16 | CUBI | 0.219% | -37.8% | 354 |
| AERI@2013-10-25 | AERI | -0.203% | 34.9% | 153 |
| RVNC@2014-02-06 | RVNC | -0.201% | 34.6% | 264 |
| BXC@2004-12-14 | BXC | 0.200% | -34.5% | 43 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.03885 | 172.2% | -6.6906% | 115.4% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | 0.03341 | -57.8% | -1.9303% | 33.3% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | 0.02585 | -63.6% | -1.6447% | 28.4% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.02289 | -62.3% | -1.4263% | 24.6% |  |
| 2020-11-09 | CHEF@2011-07-28 | CHEF | -0.02958 | 42.7% | -1.2627% | 21.8% |  |
| 2019-08-09 | PUMP@2017-03-17 | PUMP | 0.04616 | -26.5% | -1.2219% | 21.1% |  |
| 2015-08-07 | TNGO@2011-07-27 | TNGO | -0.03856 | -31.5% | 1.2145% | -20.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.01361 | 87.7% | -1.1941% | 20.6% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.02068 | 55.7% | 1.1516% | -19.9% |  |
| 2015-01-13 | ASPS@2009-08-10 | ASPS | -0.02952 | -38.8% | 1.1452% | -19.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.07 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **16,102**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
