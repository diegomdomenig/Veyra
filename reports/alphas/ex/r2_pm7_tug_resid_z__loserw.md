# r2_pm7_tug_resid_z__loserw

Main weighted by 1 - pct(12-1 total T-stat): losers count fully, winners not at all.

Family PM, catalogue idea PM7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.97 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.96 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 9% / 14% / 5% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 1.06 |
| IC t-stat (Newey-West, 10 lags) | 3.24 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 3.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.48 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.96 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.66 |
| Sharpe, net, traded one session later | 0.67 |
| Sharpe, net of the cost model ($100M) | 0.35 |
| annual return, net of 5 bps | 1.18% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / 1.38% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.70.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.29 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.83 | 0.12 |
| residual Sharpe after momentum and reversal | 0.97 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 0.34 |
| rank IC x 100 | 0.24 | 0.35 |
| IC t-stat | 3.24 | 2.82 |
| P&L t-stat, gross, unsmoothed | 2.48 | 0.34 |
| Sharpe, gross, best-net half-life | 0.96 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.66 | 0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.39 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.96 | **0.97** | 0.20 | -0.04 | 0.27 |
| unsmoothed (h0) | 0.83 | 0.81 | 0.23 | -0.03 | 0.30 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.10 | -0.15 | 0.01 | -0.01 | -0.24 | 0.50 | 0.10 | 0.11 | 0.19 | -0.14 | -0.17 | 0.02 | -0.12 | -0.00 | 0.39 | 0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.09 | 0.83 | 0.17% | 1.13% | 9.0% |
| 2 | 0.40 | 0.84 | 0.75% | 0.57% | 4.5% |
| 5 | 0.50 | 0.87 | 0.94% | 0.43% | 3.4% |
| 10 | 0.56 | 0.89 | 1.03% | 0.37% | 2.9% |
| 20 | 0.60 | 0.91 | 1.09% | 0.32% | 2.6% |
| 40 | 0.64 | 0.94 | 1.15% | 0.30% | 2.4% |
| 60 | 0.66 | 0.96 | 1.18% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.24 | 0.26 | 0.26 | 0.26 | 0.27 | 0.28 | 0.29 | 0.29 | 0.29 | 0.29 | 0.28 | 0.28 | 0.29 | 0.30 | 0.30 | 0.30 | 0.30 | 0.31 | 0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 1.55 | 1.26 | 1.25 | 0.55 | 1.55 | 1.26 |
| 2013 | 0.17 | 1.90 | 1.56 | 1.78 | 0.84 | 1.90 | 1.56 |
| 2014 | 0.22 | 2.15 | 1.75 | 2.26 | 1.16 | 2.15 | 1.75 |
| 2015 | 0.25 | 0.95 | 0.61 | 1.23 | 0.42 | 0.95 | 0.61 |
| 2016 | 0.33 | 1.88 | 1.56 | 2.26 | 1.47 | 1.88 | 1.56 |
| 2017 | 0.09 | 1.30 | 0.98 | 1.52 | 0.69 | 1.30 | 0.98 |
| 2018 | 1.02 | 2.04 | 1.72 | 2.50 | 1.72 | 2.04 | 1.72 |
| 2019 | 0.34 | -0.28 | -0.58 | 0.34 | -0.42 | -0.28 | -0.58 |
| 2020 | -0.15 | -0.47 | -0.72 | -1.56 | -2.05 | -0.47 | -0.72 |
| 2021 | -0.10 | 0.27 | 0.01 | -0.36 | -1.08 | 0.27 | 0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.96

- Top 1% of name-days: 9% of the gross P&L (14% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 1.67% against 1.72%).
- Against the market: long side 0.33% a year (Sharpe 0.33), short side 1.38% (Sharpe 0.78; positive = its names lagged the market); long share 20%. Raw: long 8.20%, short -6.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 0.89% | 0.89 | 0.38 |
| mid | 34% | 0.59% | 0.65 | 0.32 |
| high | 14% | 0.23% | 0.28 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGH@2007-10-10 | TGH | 0.044% | 2.6% | 2517 |
| CLVS@2011-11-16 | CLVS | 0.039% | 2.3% | 1913 |
| MRNA@2018-12-07 | MRNA | -0.036% | -2.1% | 525 |
| W@2014-10-02 | W | 0.036% | 2.1% | 1574 |
| APA@2004-01-02 | APA | -0.036% | -2.1% | 2496 |
| BCEI@2011-12-15 |  | -0.035% | -2.1% | 1590 |
| CAND@2004-01-02 | ICON | 0.034% | 2.0% | 1469 |
| VET@2013-03-12 | VET | 0.033% | 1.9% | 335 |
| KERX@2004-01-02 | KERX | 0.033% | 1.9% | 991 |
| NTN@2004-01-02 | BTX | -0.032% | -1.9% | 127 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00242 | 146.0% | -0.3538% | -2.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00158 | 171.6% | -0.2707% | -1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00063 | 230.9% | -0.1465% | -0.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00152 | 95.2% | -0.1450% | -0.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00117 | 120.1% | 0.1401% | 0.8% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00163 | 85.8% | -0.1398% | -0.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00048 | 281.1% | 0.1362% | 0.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00079 | 168.1% | -0.1329% | -0.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00063 | 199.7% | -0.1256% | -0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00072 | 170.8% | -0.1236% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.83

- Top 1% of name-days: -23% of the gross P&L (14% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 1.49% against 1.56%).
- Against the market: long side 0.33% a year (Sharpe 0.28), short side 1.20% (Sharpe 0.58; positive = its names lagged the market); long share 22%. Raw: long 8.21%, short -6.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 0.81% | 0.77 | 0.38 |
| mid | 42% | 0.66% | 0.70 | 0.32 |
| high | 6% | 0.09% | 0.10 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CAND@2004-01-02 | ICON | 0.037% | 2.4% | 1469 |
| APA@2004-01-02 | APA | -0.035% | -2.3% | 2496 |
| MGG@2004-01-02 | MGM | -0.033% | -2.1% | 2517 |
| W@2014-10-02 | W | 0.033% | 2.1% | 1574 |
| EDMC@2009-10-02 | EDMC | 0.031% | 2.0% | 147 |
| TGH@2007-10-10 | TGH | 0.031% | 2.0% | 2517 |
| AIMT@2015-08-06 |  | -0.031% | -2.0% | 945 |
| PETD@2004-01-02 | PDCE | 0.030% | 1.9% | 2517 |
| PVAC@2016-12-28 | PVAC | 0.030% | 1.9% | 440 |
| SIG@2004-11-16 | SIG | 0.030% | 1.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00201 | 171.6% | -0.3444% | -2.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00215 | 146.0% | -0.3143% | -2.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00154 | 91.1% | -0.1405% | -0.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00081 | 168.1% | -0.1354% | -0.9% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00180 | -74.4% | -0.1335% | -0.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00133 | 95.2% | -0.1268% | -0.8% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00152 | 82.2% | -0.1249% | -0.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00059 | 199.7% | -0.1187% | -0.8% |  |
| 2018-11-27 | GSM@2009-07-30 | GSM | -0.00190 | -62.3% | 0.1182% | 0.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00105 | 112.4% | 0.1180% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.28 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **19,350**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
