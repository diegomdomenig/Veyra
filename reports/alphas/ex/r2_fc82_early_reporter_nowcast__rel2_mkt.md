# r2_fc82_early_reporter_nowcast__rel2_mkt

__rel2 (from two sessions before E_R to the release); neutralised to market + style.

Family FU-C, catalogue idea FC82; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.39 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.64 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -26% / 18% / 4% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 1.57 |
| IC t-stat (Newey-West, 10 lags) | 3.17 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0108 / 2.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.21 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 1.23% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.44% / 0.46% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 38% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.89.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.31 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.37 | 0.05 |
| residual Sharpe after momentum and reversal | 0.39 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.36 |
| rank IC x 100 | 0.30 | 0.20 |
| IC t-stat | 3.17 | 1.95 |
| P&L t-stat, gross, unsmoothed | 1.21 | 0.18 |
| Sharpe, gross, best-net half-life | 0.53 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.13 |
| best-net half-life | 40 | 20 |
| style R² | 0.50 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.59 | **0.39** | 0.34 | 0.00 | 0.30 |
| unsmoothed (h0) | 0.37 | 0.29 | 0.19 | 0.05 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.14 | 0.16 | 0.03 | -0.02 | 0.12 | 0.44 | -0.00 | 0.49 | -0.01 | -0.43 | -0.43 | -0.29 | -0.34 | 0.40 | 0.50 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.37 | -2.10% | 4.79% | 38.0% |
| 2 | -0.32 | 0.17 | -1.66% | 2.42% | 19.2% |
| 5 | -0.15 | 0.34 | -0.57% | 1.70% | 13.5% |
| 10 | -0.11 | 0.37 | -0.39% | 1.57% | 12.5% |
| 20 | 0.35 | 0.59 | 1.23% | 0.59% | 4.7% |
| 40 | 0.35 | 0.53 | 1.23% | 0.40% | 3.1% |
| 60 | 0.34 | 0.52 | 1.21% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.12 | -0.01 | 0.03 | 0.09 | 0.18 | 0.07 | 0.02 | -0.02 | 0.10 | 0.14 | 0.21 | 0.20 | 0.30 | 0.28 | 0.32 | 0.07 | 0.18 | 0.06 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 1.64 | 1.09 | 0.97 | 0.12 | 1.40 | 1.10 |
| 2013 | 0.34 | 1.29 | 0.89 | 0.49 | -0.31 | 1.41 | 1.08 |
| 2014 | 0.68 | 0.12 | -0.22 | 0.88 | 0.03 | -0.07 | -0.36 |
| 2015 | 0.22 | 0.85 | 0.67 | -0.57 | -1.09 | 0.83 | 0.66 |
| 2016 | -0.03 | -1.46 | -1.69 | 0.37 | -0.31 | -1.73 | -1.87 |
| 2017 | 0.45 | 1.83 | 1.59 | 1.43 | 0.75 | 1.80 | 1.61 |
| 2018 | 0.66 | 2.07 | 1.84 | 1.88 | 1.20 | 2.24 | 2.06 |
| 2019 | 0.29 | 0.18 | -0.07 | -0.01 | -0.59 | 0.15 | -0.05 |
| 2020 | 0.56 | 1.62 | 1.46 | 0.26 | -0.24 | 1.60 | 1.45 |
| 2021 | -0.43 | -1.08 | -1.28 | -1.53 | -2.24 | -1.18 | -1.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.59

- Top 1% of name-days: -26% of the gross P&L (18% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 2.22% against 2.07%).
- Against the market: long side 1.38% a year (Sharpe 0.68), short side 0.73% (Sharpe 0.35; positive = its names lagged the market); long share 66%. Raw: long 8.75%, short -6.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.44% | 0.31 | 0.30 |
| mid | 52% | 1.07% | 0.64 | 0.34 |
| high | 27% | 0.56% | 0.32 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.091% | -4.4% | 1380 |
| ETSY@2015-04-16 | ETSY | 0.078% | 3.8% | 1365 |
| SPW@2004-01-02 | SPXC | -0.076% | -3.7% | 2471 |
| DK@2006-05-04 | DK | -0.069% | -3.3% | 2353 |
| IRTC@2016-10-20 | IRTC | 0.067% | 3.2% | 862 |
| HUBS@2014-10-09 | HUBS | 0.066% | 3.2% | 1363 |
| WTW@2004-01-02 | WW | -0.066% | -3.2% | 2317 |
| DXCM@2005-04-14 | DXCM | 0.065% | 3.1% | 2351 |
| MELI@2007-08-10 | MELI | 0.061% | 3.0% | 2457 |
| CAND@2004-01-02 | ICON | 0.057% | 2.8% | 1229 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-26 | GHL@2004-05-06 | GHL | -0.03935 | 12.3% | -0.4854% | -2.3% |  |
| 2016-01-27 | X@2004-01-02 | X | -0.03183 | -14.2% | 0.4506% | 2.2% |  |
| 2016-01-28 | JNPR@2004-01-02 | JNPR | 0.02879 | -15.4% | -0.4426% | -2.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00459 | 95.2% | -0.4368% | -2.1% |  |
| 2012-07-25 | SVU@2004-01-02 | SVU | -0.02296 | -15.6% | 0.3584% | 1.7% |  |
| 2016-02-23 | NEWP@2004-01-02 | NEWP | 0.00684 | 51.3% | 0.3511% | 1.7% |  |
| 2016-01-28 | OSIS@2004-01-02 | OSIS | 0.01097 | -31.8% | -0.3486% | -1.7% |  |
| 2012-07-20 | FSL@2011-05-26 | FSL | -0.05084 | -6.5% | 0.3286% | 1.6% |  |
| 2012-01-27 | FII@2004-01-02 | FII | -0.05245 | -5.9% | 0.3111% | 1.5% |  |
| 2016-02-05 | DATA@2013-05-17 | DATA | 0.00626 | -49.4% | -0.3093% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.37

- Top 1% of name-days: 2% of the gross P&L (21% of the absolute contributions); top 10 names: 43%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 2.98% against 2.78%).
- Against the market: long side 1.91% a year (Sharpe 0.33), short side 0.88% (Sharpe 0.18; positive = its names lagged the market); long share 69%. Raw: long 6.27%, short -3.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.07% | 0.02 | 0.11 |
| mid | 68% | 1.88% | 0.42 | 0.13 |
| high | 30% | 0.83% | 0.22 | 0.14 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HIBB@2004-01-02 | HIBB | 0.380% | 13.7% | 89 |
| EXPR@2010-05-13 | EXPR | 0.324% | 11.7% | 48 |
| AMBA@2012-10-10 | AMBA | -0.309% | -11.1% | 44 |
| MENT@2004-01-02 | MENT | -0.296% | -10.7% | 50 |
| KORS@2011-12-15 | CPRI | 0.291% | 10.5% | 81 |
| DDS@2004-01-02 | DDS | 0.286% | 10.3% | 62 |
| CSC@2004-01-02 | CSC | 0.270% | 9.7% | 50 |
| NUAN@2004-01-02 | NUAN | -0.259% | -9.3% | 107 |
| AZPN@2004-01-02 | AZPN | 0.257% | 9.3% | 72 |
| SIG@2004-11-16 | SIG | 0.246% | 8.9% | 86 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-11-20 | MENT@2004-01-02 | MENT | 0.09721 | -35.7% | -3.4749% | -12.5% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | 0.06428 | 42.1% | 2.7045% | 9.8% |  |
| 2020-03-06 | SWB@2004-01-02 | AOBC | -0.07150 | -30.8% | 2.2005% | 7.9% |  |
| 2018-05-25 | ZOES@2014-04-11 | ZOES | 0.04974 | -40.2% | -2.0006% | -7.2% |  |
| 2020-08-13 | AZPN@2004-01-02 | AZPN | 0.06085 | 29.1% | 1.7693% | 6.4% |  |
| 2017-11-10 | XON@2013-08-08 | XON | 0.06491 | -25.6% | -1.6637% | -6.0% |  |
| 2019-12-06 | GCO@2004-01-02 | GCO | -0.05114 | 32.3% | -1.6502% | -6.0% |  |
| 2015-03-04 | BV@2012-02-24 | BV | 0.05545 | -29.4% | -1.6304% | -5.9% |  |
| 2020-03-03 | OMER@2009-10-08 | OMER | -0.02940 | 55.4% | -1.6275% | -5.9% |  |
| 2020-05-13 | EGHT@2004-01-02 | EGHT | 0.05901 | -26.4% | -1.5576% | -5.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.34 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **90,295**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
