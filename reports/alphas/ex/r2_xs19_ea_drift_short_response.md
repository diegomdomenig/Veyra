# r2_xs19_ea_drift_short_response

SEC seasonal surprise S (XS18's mean z of a new eps_sue / revenue_sue) from a+3, conf = -sign(S) rk(AS), AS = mean abnormal FINRA short ratio Z_63(q*) over the trade dates a .. a+2; S (1 + 2 conf), decayed over 30 sessions (catalogue (a)).

Family XS, catalogue idea XS19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.41** |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.12 / -0.37 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.50 / 0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -122% / 15% / 16% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 1.15 |
| IC t-stat (Newey-West, 10 lags) | 3.29 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 2.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.07 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 0.58% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.26% / -0.08% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.26 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.02 | -0.06 |
| residual Sharpe after momentum and reversal | 0.12 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.32 |
| rank IC x 100 | 0.23 | 0.30 |
| IC t-stat | 3.29 | 3.69 |
| P&L t-stat, gross, unsmoothed | -0.07 | -0.19 |
| Sharpe, gross, best-net half-life | 0.41 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.73 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.41 | **0.12** | 0.50 | 0.04 | 0.62 |
| unsmoothed (h0) | -0.02 | -0.37 | 0.45 | 0.03 | 0.39 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.20 | 0.16 | 0.03 | -0.03 | 0.05 | 0.70 | -0.08 | 0.44 | 0.14 | -0.41 | -0.41 | -0.22 | -0.29 | 0.52 | 0.73 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.95 | -0.02 | -3.12% | 2.79% | 22.2% |
| 2 | -0.48 | 0.16 | -1.50% | 1.77% | 14.0% |
| 5 | -0.22 | 0.27 | -0.63% | 1.18% | 9.3% |
| 10 | -0.05 | 0.31 | -0.15% | 0.77% | 6.1% |
| 20 | 0.07 | 0.34 | 0.19% | 0.53% | 4.2% |
| 40 | 0.16 | 0.39 | 0.47% | 0.41% | 3.2% |
| 60 | 0.20 | 0.41 | 0.58% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.24 | 0.26 | 0.30 | 0.31 | 0.32 | 0.29 | 0.31 | 0.30 | 0.29 | 0.26 | 0.21 | 0.25 | 0.25 | 0.25 | 0.26 | 0.24 | 0.25 | 0.30 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | 0.58 | 0.26 | -0.02 | -1.40 | 0.58 | 0.26 |
| 2013 | -0.06 | -0.64 | -1.07 | -1.31 | -2.81 | -0.64 | -1.07 |
| 2014 | 0.30 | 1.07 | 0.63 | -0.01 | -1.54 | 1.07 | 0.63 |
| 2015 | 0.56 | 1.43 | 1.20 | 0.64 | -0.40 | 1.43 | 1.20 |
| 2016 | 0.05 | -1.33 | -1.54 | -1.61 | -2.69 | -1.33 | -1.54 |
| 2017 | 0.65 | 1.13 | 0.86 | 0.68 | -0.36 | 1.13 | 0.86 |
| 2018 | 0.28 | 1.31 | 1.01 | 1.05 | -0.25 | 1.31 | 1.01 |
| 2019 | 0.24 | -0.55 | -0.77 | -0.64 | -1.65 | -0.55 | -0.77 |
| 2020 | -0.04 | 0.66 | 0.54 | 0.18 | -0.33 | 0.66 | 0.54 |
| 2021 | 0.47 | 0.86 | 0.66 | 0.21 | -0.56 | 0.86 | 0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.41

- Top 1% of name-days: -122% of the gross P&L (15% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 1.42% against 1.20%).
- Against the market: long side 1.26% a year (Sharpe 0.65), short side -0.08% (Sharpe -0.06; positive = its names lagged the market); long share 107%. Raw: long 9.13%, short -7.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.13% | 0.12 | 0.30 |
| mid | 50% | 0.60% | 0.45 | 0.34 |
| high | 39% | 0.47% | 0.30 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DXCM@2005-04-14 | DXCM | 0.065% | 5.5% | 2429 |
| SGMS@2004-01-02 | SGMS | -0.054% | -4.5% | 2517 |
| STRP@2013-08-01 |  | -0.052% | -4.4% | 555 |
| Z@2011-07-20 | Z | 0.052% | 4.3% | 2362 |
| EPAM@2012-02-08 | EPAM | 0.050% | 4.2% | 2047 |
| IPOA@2017-09-29 | SPCE | -0.049% | -4.1% | 534 |
| ANET@2014-06-06 | ANET | 0.044% | 3.7% | 1609 |
| COUP@2016-10-06 | COUP | 0.044% | 3.7% | 1022 |
| TRUP@2014-07-18 | TRUP | 0.044% | 3.7% | 921 |
| TWST@2018-10-31 | TWST | 0.042% | 3.5% | 413 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00406 | 68.6% | -0.2784% | -2.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00183 | 151.2% | -0.2765% | -2.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00093 | 295.4% | -0.2737% | -2.3% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00225 | 108.0% | -0.2433% | -2.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00221 | 87.7% | -0.1942% | -1.6% |  |
| 2021-04-26 | MVIS@2004-01-02 | MVIS | -0.00391 | 47.1% | -0.1842% | -1.5% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | -0.00301 | 59.9% | -0.1800% | -1.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00189 | -92.8% | 0.1750% | 1.5% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00144 | 121.7% | -0.1750% | -1.5% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | -0.00238 | -69.6% | 0.1659% | 1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.02

- Top 1% of name-days: 2045% of the gross P&L (23% of the absolute contributions); top 10 names: 695%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.23% against -0.08%).
- Against the market: long side 0.88% a year (Sharpe 0.33), short side -1.01% (Sharpe -0.38; positive = its names lagged the market); long share -699%. Raw: long 8.77%, short -8.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 155% | -0.12% | -0.08 | 0.30 |
| mid | 223% | -0.17% | -0.10 | 0.32 |
| high | -278% | 0.22% | 0.11 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 | STRP | -0.199% | 254.0% | 200 |
| MU@2004-01-02 | MU | -0.144% | 184.7% | 1202 |
| ADBE@2004-01-02 | ADBE | 0.142% | -181.9% | 1201 |
| RECN@2004-01-02 | RGP | -0.129% | 165.5% | 1110 |
| APPY@2007-08-28 | RIOT | -0.105% | 133.8% | 167 |
| GME@2004-01-02 | GME | -0.098% | 125.6% | 976 |
| ZS@2018-03-16 | ZS | -0.096% | 123.2% | 318 |
| JOYG@2004-01-02 |  | 0.087% | -111.3% | 652 |
| DBRN@2004-01-02 | ASNA | -0.083% | 106.1% | 597 |
| JBL@2004-01-02 | JBL | 0.082% | -104.6% | 1204 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00872 | 151.2% | -1.3182% | 168.7% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.01114 | 72.5% | -0.8078% | 103.4% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.02220 | 27.8% | -0.6168% | 78.9% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.04294 | 14.1% | -0.6037% | 77.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00645 | 92.7% | -0.5981% | 76.5% |  |
| 2020-01-13 | CVM@2004-01-02 | CVM | 0.02964 | 20.1% | 0.5944% | -76.1% |  |
| 2012-04-24 | BLI@2004-01-02 | BIG | -0.02344 | -24.1% | 0.5641% | -72.2% |  |
| 2020-01-21 | CVM@2004-01-02 | CVM | 0.02457 | 22.9% | 0.5634% | -72.1% |  |
| 2019-10-10 | BBBY@2004-01-02 | BBBY | -0.02598 | 21.6% | -0.5607% | 71.8% |  |
| 2018-01-05 | FRAN@2011-07-22 | FRAN | -0.02484 | -20.7% | 0.5133% | -65.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.21 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **33,840**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
