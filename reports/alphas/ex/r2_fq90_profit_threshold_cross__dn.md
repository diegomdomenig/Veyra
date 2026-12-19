# r2_fq90_profit_threshold_cross__dn

Down-events only (catalogue form, streak 8): one-signed, short the new loss makers.

Family FU-Q, catalogue idea FQ90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.14** |
| Sharpe, gross, unsmoothed | -0.25 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.33 / -0.50 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.17 / -0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 954% / 29% / -54% |
| rank IC (1 session ahead), mean | -0.0031 |
| IC information ratio, annualised | -0.52 |
| IC t-stat (Newey-West, 10 lags) | -1.67 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0059 / -1.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.78 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.35 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.65 |
| annual return, net of 5 bps | -0.95% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / -0.92% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.14 | -0.27 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | -0.25 | -0.27 |
| residual Sharpe after momentum and reversal | -0.33 | -0.31 |
| Sharpe, gross, returns clipped at ±30% | -0.17 | -0.28 |
| rank IC x 100 | -0.31 | 0.13 |
| IC t-stat | -1.67 | 0.95 |
| P&L t-stat, gross, unsmoothed | -0.78 | -0.83 |
| Sharpe, gross, best-net half-life | -0.14 | -0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 | -0.43 |
| best-net half-life | 60 | 60 |
| style R² | 0.28 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.14 | **-0.33** | 0.28 | -0.02 | 0.22 |
| unsmoothed (h0) | -0.25 | -0.50 | 0.33 | 0.02 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.11 | 0.16 | -0.05 | 0.01 | 0.01 | 0.43 | 0.02 | 0.30 | 0.02 | -0.20 | -0.33 | -0.08 | -0.27 | 0.22 | 0.28 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.52 | -0.25 | -1.63% | 0.60% | 4.8% |
| 2 | -0.48 | -0.26 | -1.53% | 0.47% | 3.7% |
| 5 | -0.47 | -0.25 | -1.47% | 0.43% | 3.4% |
| 10 | -0.47 | -0.26 | -1.45% | 0.40% | 3.2% |
| 20 | -0.44 | -0.23 | -1.33% | 0.38% | 3.0% |
| 40 | -0.41 | -0.20 | -1.17% | 0.35% | 2.8% |
| 60 | -0.35 | -0.14 | -0.95% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.31 | -0.30 | -0.31 | -0.31 | -0.31 | -0.30 | -0.32 | -0.30 | -0.30 | -0.33 | -0.33 | -0.32 | -0.30 | -0.34 | -0.32 | -0.34 | -0.34 | -0.34 | -0.32 | -0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.88 | 0.52 | 0.31 | 1.11 | 0.85 | 0.52 | 0.31 |
| 2013 | -0.17 | -0.71 | -1.00 | -0.55 | -0.92 | -0.71 | -1.00 |
| 2014 | -1.29 | -0.89 | -1.16 | -1.31 | -1.62 | -0.89 | -1.16 |
| 2015 | -1.08 | 0.83 | 0.64 | 0.47 | 0.23 | 0.83 | 0.64 |
| 2016 | 0.13 | -1.28 | -1.46 | -2.11 | -2.34 | -1.28 | -1.46 |
| 2017 | -0.24 | -0.04 | -0.27 | -0.13 | -0.44 | -0.04 | -0.27 |
| 2018 | 0.61 | -1.14 | -1.38 | -0.88 | -1.21 | -1.14 | -1.38 |
| 2019 | -0.00 | 0.89 | 0.67 | 0.13 | -0.17 | 0.89 | 0.67 |
| 2020 | -0.36 | -0.03 | -0.21 | -0.02 | -0.23 | -0.03 | -0.21 |
| 2021 | 0.36 | 0.04 | -0.22 | 0.45 | 0.20 | 0.04 | -0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.14

- Top 1% of name-days: 954% of the gross P&L (29% of the absolute contributions); top 10 names: -54%.
- Returns clipped at ±30%: gross Sharpe -0.17 (return a year -0.45% against -0.38%).
- Against the market: long side 0.56% a year (Sharpe 0.30), short side -0.92% (Sharpe -0.26; positive = its names lagged the market); long share -155%. Raw: long 8.03%, short -8.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | -0.29% | -0.17 | 0.38 |
| mid | -31% | 0.12% | 0.07 | 0.33 |
| high | 55% | -0.21% | -0.18 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.128% | -34.1% | 1302 |
| FSLR@2006-11-17 | FSLR | -0.116% | 30.8% | 2501 |
| FOSL@2004-01-02 | FOSL | -0.105% | 28.0% | 2037 |
| BCEI@2011-12-15 |  | 0.099% | -26.3% | 1590 |
| APA@2004-01-02 | APA | 0.098% | -26.1% | 2480 |
| SPWRA@2008-09-30 | SPWR | 0.090% | -23.9% | 2315 |
| OMI@2004-01-02 | OMI | 0.090% | -23.9% | 2351 |
| SIG@2004-11-16 | SIG | 0.087% | -23.2% | 2501 |
| ARBA@2004-01-02 |  | -0.085% | 22.6% | 194 |
| ENTA@2013-03-21 | ENTA | -0.082% | 21.7% | 1953 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.01013 | -87.3% | 0.8844% | -23.6% | yes |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00879 | 87.7% | -0.7712% | 20.5% |  |
| 2012-07-18 | MVSN@2004-01-02 | ROVI | -0.01434 | -43.3% | 0.6206% | -16.5% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00658 | 84.2% | -0.5543% | 14.8% |  |
| 2019-10-30 | QUAD@2010-07-06 | QUAD | -0.00820 | -57.0% | 0.4674% | -12.5% |  |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | -0.01015 | 45.6% | -0.4629% | 12.3% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00612 | 75.0% | -0.4585% | 12.2% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00817 | 55.7% | -0.4550% | 12.1% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00689 | 65.2% | -0.4489% | 12.0% |  |
| 2012-02-16 | ITRI@2004-01-02 | ITRI | -0.02104 | 20.2% | -0.4259% | 11.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.25

- Top 1% of name-days: 566% of the gross P&L (37% of the absolute contributions); top 10 names: -38%.
- Returns clipped at ±30%: gross Sharpe -0.29 (return a year -0.89% against -0.79%).
- Against the market: long side -0.18% a year (Sharpe -0.08), short side -0.62% (Sharpe -0.15; positive = its names lagged the market); long share 22%. Raw: long 7.16%, short -7.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 66% | -0.52% | -0.26 | 0.36 |
| mid | 9% | -0.07% | -0.04 | 0.32 |
| high | 26% | -0.20% | -0.14 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EDMC@2009-10-02 | EDMC | 0.164% | -20.7% | 131 |
| ANR@2005-02-15 | ANR | 0.154% | -19.5% | 548 |
| SM@2004-01-02 | SM | -0.133% | 16.8% | 2203 |
| BCEI@2011-12-15 | BCEI | 0.117% | -14.7% | 1523 |
| AMD@2004-01-02 | AMD | 0.113% | -14.2% | 1428 |
| CVI@2007-10-23 | CVI | -0.108% | 13.7% | 2413 |
| VIRT@2015-04-16 | VIRT | -0.107% | 13.5% | 1131 |
| INSY@2013-05-02 | INSY | 0.102% | -12.8% | 1176 |
| HOMS@2004-01-02 |  | -0.100% | 12.6% | 271 |
| MVSN@2004-01-02 |  | 0.097% | -12.2% | 1180 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.01065 | -87.3% | 0.9302% | -11.8% | yes |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00710 | 114.4% | -0.8123% | 10.3% |  |
| 2012-07-18 | MVSN@2004-01-02 | ROVI | -0.01623 | -43.3% | 0.7025% | -8.9% |  |
| 2018-10-31 | OMI@2004-01-02 | OMI | -0.01536 | -44.4% | 0.6817% | -8.6% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00748 | 83.0% | -0.6206% | 7.8% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00705 | 84.2% | -0.5935% | 7.5% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00933 | 55.7% | -0.5193% | 6.6% |  |
| 2020-03-19 | RRR@2016-04-27 | RRR | -0.00924 | 53.7% | -0.4966% | 6.3% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00662 | 75.0% | -0.4963% | 6.3% |  |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | -0.01072 | 45.6% | -0.4890% | 6.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | -0.21 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **91,002**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
