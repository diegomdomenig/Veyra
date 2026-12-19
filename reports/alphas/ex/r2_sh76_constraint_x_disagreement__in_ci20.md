# r2_sh76_constraint_x_disagreement__in_ci20

SH76: overpricing needs both a short-sale constraint and disagreement: DIS = xr(xz(ln M_63(V / sh)) + xz(sd of the abnormal short ratio a over 63 sessions)), FINRA files and bars through t-1; CI = SH77's constraint index known at t; raw = -max(xr(CI), 0) * max(DIS, 0); inside the most constrained fifth only (xr(CI) >= 0.3; gated): -DIS (does disagreement sort constrained stocks?).

Family SH, catalogue idea SH76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.84** |
| Sharpe, gross, unsmoothed | -0.86 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.78 / -0.85 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.86 / -0.88 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 85% / 24% / 20% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.00 |
| IC t-stat (Newey-West, 10 lags) | -0.01 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0015 / -1.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.76 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.11 |
| Sharpe, net, traded one session later | -1.11 |
| Sharpe, net of the cost model ($100M) | -1.56 |
| annual return, net of 5 bps | -3.02% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.86% / -0.52% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.67.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.84 | -0.47 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.86 | -0.68 |
| residual Sharpe after momentum and reversal | -0.78 | -0.34 |
| Sharpe, gross, returns clipped at ±30% | -0.86 | -0.34 |
| rank IC x 100 | -0.00 | 0.13 |
| IC t-stat | -0.01 | 2.23 |
| P&L t-stat, gross, unsmoothed | -2.76 | -2.07 |
| Sharpe, gross, best-net half-life | -0.84 | -0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.11 | -0.63 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.84 | **-0.78** | 0.01 | -0.06 | 0.01 |
| unsmoothed (h0) | -0.86 | -0.85 | -0.00 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.04 | 0.05 | -0.07 | -0.00 | -0.34 | 0.02 | 0.08 | 0.06 | -0.10 | -0.02 | -0.05 | -0.17 | -0.03 | -0.00 | 0.20 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.65 | -0.86 | -4.82% | 2.06% | 16.4% |
| 2 | -1.53 | -0.99 | -4.36% | 1.29% | 10.2% |
| 5 | -1.45 | -1.01 | -4.06% | 1.00% | 7.9% |
| 10 | -1.36 | -0.98 | -3.75% | 0.80% | 6.4% |
| 20 | -1.29 | -0.96 | -3.51% | 0.64% | 5.0% |
| 40 | -1.17 | -0.89 | -3.20% | 0.52% | 4.1% |
| 60 | -1.11 | -0.84 | -3.02% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | -0.01 | -0.02 | -0.02 | -0.00 | 0.02 | -0.01 | -0.03 | -0.01 | -0.00 | 0.01 | 0.01 | 0.01 | -0.01 | -0.00 | -0.01 | -0.00 | -0.00 | 0.01 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | -1.11 | -1.40 | 0.16 | -0.69 | -1.11 | -1.40 |
| 2013 | 0.01 | -0.37 | -0.71 | 0.05 | -0.97 | -0.37 | -0.71 |
| 2014 | -0.37 | -0.17 | -0.42 | -0.85 | -1.77 | -0.17 | -0.42 |
| 2015 | 0.23 | 1.82 | 1.53 | -0.02 | -0.84 | 1.82 | 1.53 |
| 2016 | -0.46 | -3.15 | -3.45 | -3.13 | -4.01 | -3.15 | -3.45 |
| 2017 | 0.15 | -0.59 | -0.85 | -0.35 | -1.21 | -0.59 | -0.85 |
| 2018 | 0.07 | -2.47 | -2.75 | -1.21 | -1.99 | -2.47 | -2.75 |
| 2019 | 0.22 | -0.52 | -0.78 | -0.03 | -0.77 | -0.52 | -0.78 |
| 2020 | -0.00 | -1.40 | -1.62 | -0.74 | -1.34 | -1.40 | -1.62 |
| 2021 | -0.07 | -0.54 | -0.78 | -2.23 | -2.90 | -0.54 | -0.78 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.84

- Top 1% of name-days: 85% of the gross P&L (24% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe -0.86 (return a year -2.21% against -2.30%).
- Against the market: long side -1.86% a year (Sharpe -0.54), short side -0.52% (Sharpe -0.14; positive = its names lagged the market); long share 78%. Raw: long 6.02%, short -8.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -50% | 1.14% | 0.34 | 0.31 |
| mid | 72% | -1.65% | -0.64 | 0.38 |
| high | 78% | -1.79% | -1.10 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ROKU@2017-09-28 | ROKU | -0.140% | 6.1% | 819 |
| EDMC@2009-10-02 | EDMC | -0.139% | 6.0% | 147 |
| CVM@2004-01-02 | CVM | 0.118% | -5.1% | 588 |
| ESPR@2013-06-26 | ESPR | 0.107% | -4.6% | 1762 |
| GME@2004-01-02 | GME | -0.106% | 4.6% | 2285 |
| CRC@2014-12-01 | CRC | -0.105% | 4.6% | 943 |
| PLUG@2004-01-02 | PLUG | -0.098% | 4.2% | 442 |
| PTCT@2013-06-20 | PTCT | -0.096% | 4.2% | 1798 |
| MPET@2004-01-02 | TELL | -0.095% | 4.1% | 465 |
| OSTK@2004-01-02 | OSTK | 0.088% | -3.8% | 2118 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00325 | 295.4% | 0.9607% | -4.2% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | 0.00796 | 72.5% | 0.5771% | -2.5% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00634 | 86.9% | 0.5507% | -2.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00406 | 120.1% | -0.4875% | 2.1% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00515 | 87.3% | -0.4496% | 2.0% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00500 | 85.8% | -0.4289% | 1.9% |  |
| 2018-12-27 | WATT@2014-03-28 | WATT | 0.00798 | 53.7% | 0.4286% | -1.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00247 | 171.6% | -0.4232% | 1.8% |  |
| 2020-03-26 | TLRY@2018-07-19 | TLRY | 0.00711 | 56.7% | 0.4035% | -1.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00432 | -92.8% | 0.4012% | -1.7% | yes |

### Book at the unsmoothed (h=0), gross Sharpe -0.86

- Top 1% of name-days: 41% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe -0.88 (return a year -2.47% against -2.50%).
- Against the market: long side -1.79% a year (Sharpe -0.47), short side -0.82% (Sharpe -0.22; positive = its names lagged the market); long share 69%. Raw: long 6.10%, short -8.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -41% | 1.04% | 0.34 | 0.30 |
| mid | 79% | -1.98% | -0.87 | 0.40 |
| high | 62% | -1.56% | -0.92 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.131% | -5.3% | 821 |
| TGTX@2013-05-30 | TGTX | -0.126% | 5.0% | 966 |
| ESPR@2013-06-26 | ESPR | 0.115% | -4.6% | 1654 |
| GME@2004-01-02 | GME | -0.114% | 4.6% | 2233 |
| SM@2004-01-02 | SM | 0.114% | -4.5% | 890 |
| MWK@2019-06-12 | ATER | 0.108% | -4.3% | 149 |
| SNTA@2007-02-06 | MDGL | -0.107% | 4.3% | 1081 |
| CWEI@2004-01-02 |  | -0.105% | 4.2% | 608 |
| RUBI@2014-04-02 | MGNI | -0.103% | 4.1% | 426 |
| ZYNE@2015-08-05 | ZYNE | -0.103% | 4.1% | 632 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00396 | 193.5% | 0.7653% | -3.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00538 | 120.1% | -0.6464% | 2.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00327 | 171.6% | -0.5617% | 2.2% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00579 | -75.9% | 0.4393% | -1.8% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00506 | 85.2% | 0.4313% | -1.7% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00493 | 87.3% | -0.4307% | 1.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00296 | 145.0% | -0.4287% | 1.7% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00413 | 97.6% | 0.4028% | -1.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00358 | 112.4% | 0.4025% | -1.6% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00512 | 73.9% | 0.3783% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.12 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **79,753**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
