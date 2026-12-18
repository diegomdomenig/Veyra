# r2_ea4_rev_surp_z__z

EA4: revenue surprise (actual over consensus revenue - 1, clipped at +-0.5) scaled by the std of the firm's previous 8 revenue surprises (at least 4; else the median scale of the trailing 252 sessions), clipped at +-6, from the release's known session; linear decay over 42 sessions, z-scored.

Family EA, catalogue idea EA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.22 / 0.06 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.53 / 0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -113% / 17% / 8% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.24 |
| IC t-stat (Newey-West, 10 lags) | 3.37 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0034 / 3.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.63 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | -0.15 |
| annual return, net of 5 bps | 0.43% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.10% / -0.09% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.40 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.21 | 0.20 |
| residual Sharpe after momentum and reversal | 0.22 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.49 |
| rank IC x 100 | 0.26 | 0.29 |
| IC t-stat | 3.37 | 3.69 |
| P&L t-stat, gross, unsmoothed | 0.63 | 0.59 |
| Sharpe, gross, best-net half-life | 0.43 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.55 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.43 | **0.22** | 0.38 | 0.01 | 0.51 |
| unsmoothed (h0) | 0.21 | 0.06 | 0.26 | -0.03 | 0.30 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.11 | 0.15 | 0.05 | -0.07 | 0.06 | 0.65 | -0.02 | 0.40 | 0.11 | -0.36 | -0.32 | -0.26 | -0.23 | 0.39 | 0.55 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.79 | 0.21 | -1.75% | 1.97% | 15.7% |
| 2 | -0.60 | 0.12 | -1.27% | 1.29% | 10.2% |
| 5 | -0.33 | 0.23 | -0.67% | 0.90% | 7.1% |
| 10 | -0.11 | 0.31 | -0.24% | 0.64% | 5.1% |
| 20 | 0.01 | 0.34 | 0.03% | 0.49% | 3.9% |
| 40 | 0.13 | 0.40 | 0.30% | 0.40% | 3.2% |
| 60 | 0.18 | 0.43 | 0.43% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.26 | 0.26 | 0.24 | 0.23 | 0.24 | 0.24 | 0.24 | 0.24 | 0.24 | 0.26 | 0.24 | 0.23 | 0.22 | 0.19 | 0.18 | 0.17 | 0.19 | 0.20 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.47 | -0.55 | -0.81 | -0.40 | -1.05 | -0.55 | -0.81 |
| 2013 | 0.22 | 0.95 | 0.50 | 1.73 | 0.52 | 0.95 | 0.50 |
| 2014 | 0.38 | 2.31 | 1.90 | 2.64 | 0.96 | 2.31 | 1.90 |
| 2015 | 0.42 | 2.03 | 1.76 | 0.39 | -0.71 | 2.03 | 1.76 |
| 2016 | -0.02 | -2.91 | -3.19 | -3.01 | -4.18 | -2.91 | -3.19 |
| 2017 | 0.32 | 2.01 | 1.70 | 0.04 | -1.29 | 2.01 | 1.70 |
| 2018 | 0.25 | 2.01 | 1.73 | 0.34 | -0.89 | 2.01 | 1.73 |
| 2019 | 0.35 | -0.73 | -0.98 | -0.11 | -1.11 | -0.73 | -0.98 |
| 2020 | 0.48 | 0.38 | 0.20 | 0.85 | 0.16 | 0.38 | 0.20 |
| 2021 | 0.34 | 0.38 | 0.16 | 0.15 | -0.77 | 0.38 | 0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.43

- Top 1% of name-days: -113% of the gross P&L (17% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 1.24% against 1.03%).
- Against the market: long side 1.10% a year (Sharpe 0.71), short side -0.09% (Sharpe -0.07; positive = its names lagged the market); long share 109%. Raw: long 8.77%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.11% | 0.10 | 0.31 |
| mid | 62% | 0.64% | 0.55 | 0.32 |
| high | 28% | 0.29% | 0.23 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.124% | -12.0% | 2127 |
| CYBX@2004-01-02 | LIVN | 0.107% | 10.4% | 2409 |
| BLNK@2018-02-14 | BLNK | -0.071% | -6.8% | 336 |
| FIVN@2014-04-04 | FIVN | 0.061% | 5.9% | 1299 |
| SHOP@2015-05-21 | SHOP | 0.060% | 5.8% | 1407 |
| HUBS@2014-10-09 | HUBS | 0.058% | 5.6% | 1574 |
| IMMU@2004-01-02 |  | -0.057% | -5.5% | 926 |
| STMP@2004-01-02 |  | 0.052% | 5.1% | 2332 |
| VEEV@2013-10-16 | VEEV | 0.051% | 4.9% | 1826 |
| TSRO@2012-06-28 |  | -0.051% | -4.9% | 738 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-07 | CYBX@2004-01-02 | CYBX | 0.11849 | 4.6% | 0.5450% | 5.3% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00535 | 85.8% | 0.4590% | 4.5% |  |
| 2012-06-07 | UNFI@2004-01-02 | UNFI | 0.13283 | -3.2% | -0.4291% | -4.2% |  |
| 2012-06-18 | CYBX@2004-01-02 | CYBX | 0.07179 | 5.6% | 0.4001% | 3.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00218 | 171.6% | -0.3742% | -3.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00251 | 134.8% | -0.3384% | -3.3% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00499 | 61.9% | -0.3086% | -3.0% |  |
| 2012-06-11 | MOV@2004-01-02 | MOV | 0.05711 | -5.4% | -0.3082% | -3.0% |  |
| 2012-06-26 | TITN@2007-12-06 | TITN | 0.04073 | 7.3% | 0.2979% | 2.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00176 | 168.1% | -0.2959% | -2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.21

- Top 1% of name-days: -112% of the gross P&L (19% of the absolute contributions); top 10 names: -45%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.64% against 0.47%).
- Against the market: long side 1.12% a year (Sharpe 0.63), short side -0.68% (Sharpe -0.38; positive = its names lagged the market); long share 251%. Raw: long 8.80%, short -8.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.12% | 0.10 | 0.30 |
| mid | 44% | 0.21% | 0.16 | 0.31 |
| high | 30% | 0.14% | 0.11 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.153% | -32.7% | 1420 |
| BBBY@2004-01-02 | BBBY | -0.128% | -27.3% | 1478 |
| TITN@2007-12-06 | TITN | 0.104% | 22.2% | 645 |
| CYBX@2004-01-02 | LIVN | 0.101% | 21.6% | 1510 |
| BLNK@2018-02-14 | BLNK | -0.071% | -15.2% | 223 |
| OKTA@2017-04-07 | OKTA | 0.070% | 15.0% | 634 |
| AVII@2004-01-02 | SRPT | -0.068% | -14.6% | 1429 |
| SGH@2017-05-24 | SGH | -0.067% | -14.2% | 588 |
| COUP@2016-10-06 | COUP | 0.066% | 14.1% | 713 |
| QURE@2014-02-05 | QURE | -0.066% | -14.1% | 528 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-07 | CYBX@2004-01-02 | CYBX | 0.11849 | 4.6% | 0.5450% | 11.7% |  |
| 2012-06-07 | UNFI@2004-01-02 | UNFI | 0.13283 | -3.2% | -0.4291% | -9.2% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00380 | 108.0% | -0.4104% | -8.8% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00706 | 57.4% | -0.4050% | -8.7% |  |
| 2012-06-13 | FNSR@2004-01-02 | FNSR | -0.05795 | -6.9% | 0.3994% | 8.6% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.01398 | 27.8% | -0.3884% | -8.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00380 | 99.8% | -0.3788% | -8.1% |  |
| 2012-06-21 | TITN@2007-12-06 | TITN | 0.05766 | -6.4% | -0.3682% | -7.9% |  |
| 2012-06-26 | TITN@2007-12-06 | TITN | 0.05032 | 7.3% | 0.3679% | 7.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00192 | 171.6% | -0.3291% | -7.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.35 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **30,634**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
