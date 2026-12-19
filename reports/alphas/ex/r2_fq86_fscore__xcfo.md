# r2_fq86_fscore__xcfo

Rank of the F-score less its fit on the rank of (CFO + R&D) / A_lag (FQ2's main quantity, wider coverage than CBOP).

Family FU-Q, catalogue idea FQ86; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.44** |
| Sharpe, gross, unsmoothed | -0.44 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.54 / -0.54 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.32 / -0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 222% / 11% / 21% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 1.21 |
| IC t-stat (Newey-West, 10 lags) | 3.56 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 3.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.34 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.90 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.90 |
| Sharpe, net, traded one session later | -0.98 |
| Sharpe, net of the cost model ($100M) | -1.44 |
| annual return, net of 5 bps | -1.41% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.11% / -0.60% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.44 | -0.35 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.44 | -0.35 |
| residual Sharpe after momentum and reversal | -0.54 | -0.24 |
| Sharpe, gross, returns clipped at ±30% | -0.32 | -0.21 |
| rank IC x 100 | 0.28 | 0.43 |
| IC t-stat | 3.56 | 4.12 |
| P&L t-stat, gross, unsmoothed | -1.34 | -1.00 |
| Sharpe, gross, best-net half-life | -0.44 | -0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.90 | -0.66 |
| best-net half-life | 0 | 0 |
| style R² | 0.40 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.44 | **-0.54** | 0.05 | 0.02 | 0.02 |
| unsmoothed (h0) | -0.44 | -0.54 | 0.05 | 0.02 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.11 | -0.33 | -0.01 | 0.05 | -0.24 | 0.11 | -0.06 | -0.11 | 0.23 | 0.13 | 0.16 | 0.46 | 0.21 | -0.06 | 0.40 | -1.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.90 | -0.44 | -1.41% | 0.48% | 3.8% |
| 2 | -0.91 | -0.50 | -1.42% | 0.39% | 3.1% |
| 5 | -0.94 | -0.54 | -1.45% | 0.36% | 2.9% |
| 10 | -0.97 | -0.58 | -1.50% | 0.34% | 2.7% |
| 20 | -1.00 | -0.63 | -1.54% | 0.32% | 2.6% |
| 40 | -0.96 | -0.61 | -1.49% | 0.30% | 2.4% |
| 60 | -0.96 | -0.61 | -1.50% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.26 | 0.24 | 0.23 | 0.23 | 0.23 | 0.22 | 0.23 | 0.22 | 0.20 | 0.20 | 0.20 | 0.19 | 0.19 | 0.19 | 0.18 | 0.18 | 0.18 | 0.18 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.42 | -0.49 | -1.19 | -0.49 | -1.19 | -0.49 | -1.19 |
| 2013 | 0.30 | -0.82 | -1.48 | -0.82 | -1.48 | -0.82 | -1.48 |
| 2014 | 0.67 | 0.85 | 0.31 | 0.85 | 0.31 | 0.85 | 0.31 |
| 2015 | 0.56 | 0.33 | -0.15 | 0.33 | -0.15 | 0.33 | -0.15 |
| 2016 | 0.42 | -0.14 | -0.64 | -0.14 | -0.64 | -0.14 | -0.64 |
| 2017 | 0.44 | -0.25 | -0.79 | -0.25 | -0.79 | -0.25 | -0.79 |
| 2018 | -0.17 | -1.84 | -2.36 | -1.84 | -2.36 | -1.84 | -2.36 |
| 2019 | -0.12 | -0.95 | -1.51 | -0.95 | -1.51 | -0.95 | -1.51 |
| 2020 | -0.30 | -2.01 | -2.34 | -2.01 | -2.34 | -2.01 | -2.34 |
| 2021 | 0.58 | 1.13 | 0.79 | 1.13 | 0.79 | 1.13 | 0.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.44

- Top 1% of name-days: 222% of the gross P&L (11% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe -0.32 (return a year -0.49% against -0.68%).
- Against the market: long side -0.11% a year (Sharpe -0.10), short side -0.60% (Sharpe -0.46; positive = its names lagged the market); long share 15%. Raw: long 7.77%, short -8.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | -0.02% | -0.02 | 0.31 |
| mid | 18% | -0.12% | -0.14 | 0.33 |
| high | 80% | -0.55% | -0.75 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | -0.041% | 6.0% | 2517 |
| LE@2014-04-07 | LE | 0.040% | -5.9% | 1689 |
| SPWRA@2008-09-30 | SPWR | 0.040% | -5.8% | 2331 |
| REGN@2004-01-02 | REGN | -0.039% | 5.7% | 2517 |
| AVII@2004-01-02 | SRPT | -0.039% | 5.7% | 2328 |
| PI@2016-07-21 | PI | -0.036% | 5.3% | 1103 |
| NFLX@2004-01-02 | NFLX | -0.035% | 5.1% | 2517 |
| BWS@2004-01-02 | CAL | 0.031% | -4.6% | 2457 |
| ALGN@2004-01-02 | ALGN | -0.031% | 4.5% | 2517 |
| HTI@2004-11-01 | HALO | -0.031% | 4.5% | 2402 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00087 | 199.7% | -0.1747% | 2.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00084 | 171.6% | -0.1436% | 2.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00051 | 281.1% | -0.1425% | 2.1% |  |
| 2012-06-18 | BODY@2010-10-15 | BODY | 0.00288 | -48.6% | -0.1400% | 2.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00082 | 151.2% | -0.1238% | 1.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00116 | -92.8% | 0.1080% | -1.6% | yes |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00114 | 92.8% | -0.1060% | 1.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00093 | 114.4% | -0.1060% | 1.5% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00129 | 81.1% | -0.1044% | 1.5% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00153 | 66.2% | 0.1015% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.40 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **83,120**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
