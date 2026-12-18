# r2_xs19_ea_drift_short_response__add

SEC seasonal surprise S (XS18's mean z of a new eps_sue / revenue_sue) from a+3, conf = -sign(S) rk(AS), AS = mean abnormal FINRA short ratio Z_63(q*) over the trade dates a .. a+2; additive S - 2 rk(AS) (no interaction), decayed over 30 sessions.

Family XS, catalogue idea XS19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.35** |
| Sharpe, gross, unsmoothed | -0.34 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.04 / -0.64 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.44 / -0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -188% / 14% / 10% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.66 |
| IC t-stat (Newey-West, 10 lags) | 2.02 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.05 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | 0.11% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.99% / -0.24% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.24 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.34 | -0.33 |
| residual Sharpe after momentum and reversal | 0.04 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.30 |
| rank IC x 100 | 0.11 | 0.10 |
| IC t-stat | 2.02 | 1.73 |
| P&L t-stat, gross, unsmoothed | -1.01 | -1.01 |
| Sharpe, gross, best-net half-life | 0.35 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | 0.00 |
| best-net half-life | 60 | 60 |
| style R² | 0.63 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.35 | **0.04** | 0.36 | 0.03 | 0.56 |
| unsmoothed (h0) | -0.34 | -0.64 | 0.26 | 0.03 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.24 | 0.09 | 0.01 | 0.00 | 0.01 | 0.65 | -0.08 | 0.39 | 0.16 | -0.37 | -0.37 | -0.17 | -0.25 | 0.46 | 0.63 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.57 | -0.34 | -3.71% | 2.66% | 21.1% |
| 2 | -0.98 | -0.09 | -2.15% | 1.71% | 13.5% |
| 5 | -0.69 | 0.03 | -1.33% | 1.15% | 9.1% |
| 10 | -0.50 | 0.04 | -0.93% | 0.76% | 6.0% |
| 20 | -0.28 | 0.13 | -0.55% | 0.55% | 4.4% |
| 40 | -0.05 | 0.28 | -0.11% | 0.44% | 3.5% |
| 60 | 0.05 | 0.35 | 0.11% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.13 | 0.13 | 0.14 | 0.16 | 0.18 | 0.17 | 0.18 | 0.19 | 0.17 | 0.17 | 0.18 | 0.17 | 0.17 | 0.16 | 0.15 | 0.12 | 0.12 | 0.16 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 0.85 | 0.43 | -0.78 | -2.36 | 0.85 | 0.43 |
| 2013 | 0.16 | 0.07 | -0.51 | -0.52 | -2.35 | 0.07 | -0.51 |
| 2014 | 0.43 | 0.89 | 0.39 | 0.61 | -1.17 | 0.89 | 0.39 |
| 2015 | 0.29 | 1.20 | 0.90 | 0.20 | -1.11 | 1.20 | 0.90 |
| 2016 | 0.01 | -1.21 | -1.48 | -1.18 | -2.61 | -1.21 | -1.48 |
| 2017 | 0.22 | 0.65 | 0.27 | -0.52 | -1.91 | 0.65 | 0.27 |
| 2018 | 0.13 | 1.35 | 0.97 | 0.54 | -0.80 | 1.35 | 0.97 |
| 2019 | 0.10 | -0.76 | -1.05 | -1.12 | -2.41 | -0.76 | -1.05 |
| 2020 | -0.25 | 0.20 | 0.02 | -0.36 | -1.12 | 0.20 | 0.02 |
| 2021 | 0.12 | 1.36 | 1.06 | -0.27 | -1.26 | 1.36 | 1.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.35

- Top 1% of name-days: -188% of the gross P&L (14% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 0.93% against 0.76%).
- Against the market: long side 0.99% a year (Sharpe 0.68), short side -0.24% (Sharpe -0.21; positive = its names lagged the market); long share 132%. Raw: long 8.85%, short -8.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.13% | 0.15 | 0.32 |
| mid | 26% | 0.20% | 0.19 | 0.34 |
| high | 56% | 0.43% | 0.35 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IPOA@2017-09-29 | SPCE | -0.054% | -7.1% | 534 |
| SOLR@2008-07-24 |  | 0.044% | 5.9% | 370 |
| Z@2011-07-20 | Z | 0.044% | 5.8% | 2362 |
| PBYI@2012-10-19 | PBYI | -0.044% | -5.8% | 1907 |
| EXPI@2018-05-21 | EXPI | 0.043% | 5.7% | 285 |
| TGTX@2013-05-30 | TGTX | 0.042% | 5.5% | 1549 |
| EPAM@2012-02-08 | EPAM | 0.040% | 5.3% | 2047 |
| STRP@2013-08-01 |  | -0.040% | -5.3% | 555 |
| DXCM@2005-04-14 | DXCM | 0.040% | 5.3% | 2429 |
| HOME@2016-08-04 |  | -0.037% | -4.9% | 616 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00124 | 295.4% | -0.3672% | -4.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00163 | 151.2% | -0.2467% | -3.3% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00355 | 68.6% | -0.2433% | -3.2% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00189 | 108.0% | -0.2036% | -2.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00116 | 170.8% | -0.1982% | -2.6% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00220 | 87.3% | 0.1924% | 2.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00144 | 130.0% | 0.1874% | 2.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00103 | 172.2% | -0.1771% | -2.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00199 | 87.7% | -0.1747% | -2.3% |  |
| 2021-04-26 | MVIS@2004-01-02 | MVIS | -0.00327 | 47.1% | -0.1541% | -2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.34

- Top 1% of name-days: 183% of the gross P&L (20% of the absolute contributions); top 10 names: 53%.
- Returns clipped at ±30%: gross Sharpe -0.25 (return a year -0.56% against -0.79%).
- Against the market: long side 0.14% a year (Sharpe 0.07), short side -0.97% (Sharpe -0.44; positive = its names lagged the market); long share -17%. Raw: long 8.03%, short -8.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | -0.30% | -0.23 | 0.31 |
| mid | 36% | -0.29% | -0.21 | 0.32 |
| high | 25% | -0.20% | -0.14 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RECN@2004-01-02 | RGP | -0.188% | 23.7% | 1110 |
| STRP@2013-08-01 | STRP | -0.155% | 19.6% | 200 |
| BBBY@2004-01-02 | BBBY | -0.109% | 13.8% | 932 |
| MU@2004-01-02 | MU | -0.099% | 12.6% | 1202 |
| KMX@2004-01-02 | KMX | -0.095% | 12.0% | 1153 |
| APPY@2007-08-28 | RIOT | -0.089% | 11.2% | 167 |
| ADBE@2004-01-02 | ADBE | 0.084% | -10.6% | 1201 |
| FNSR@2004-01-02 |  | 0.080% | -10.1% | 855 |
| FUL@2004-01-02 | FUL | 0.077% | -9.7% | 1080 |
| ANF@2004-01-02 | ANF | 0.074% | -9.4% | 1198 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00678 | 151.2% | -1.0258% | 13.0% |  |
| 2019-10-10 | BBBY@2004-01-02 | BBBY | -0.02265 | 21.6% | -0.4889% | 6.2% |  |
| 2014-09-29 | TIBX@2004-01-02 | TIBX | -0.02230 | 21.2% | -0.4731% | 6.0% |  |
| 2020-01-13 | CVM@2004-01-02 | CVM | 0.02120 | 20.1% | 0.4251% | -5.4% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.01517 | 27.8% | -0.4216% | 5.3% |  |
| 2012-04-24 | BLI@2004-01-02 | BIG | -0.01692 | -24.1% | 0.4073% | -5.1% |  |
| 2015-01-07 | AMBA@2012-10-10 | AMBA | 0.02922 | 13.5% | 0.3934% | -5.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00418 | 92.7% | -0.3876% | 4.9% |  |
| 2018-01-05 | FRAN@2011-07-22 | FRAN | -0.01768 | -20.7% | 0.3654% | -4.6% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00498 | 72.5% | -0.3610% | 4.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.17 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **34,120**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
