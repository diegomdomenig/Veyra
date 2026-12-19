# r2_fq86_fscore__fresh

The F-score only in the 63 sessions after the filing that revealed it.

Family FU-Q, catalogue idea FQ86; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.11** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.04 / -0.04 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.27 / 0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -897% / 12% / -66% |
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 2.11 |
| IC t-stat (Newey-West, 10 lags) | 6.21 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0053 / 6.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.32 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.43 |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | -0.64% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.11% / -0.22% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | -0.08 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.11 | -0.08 |
| residual Sharpe after momentum and reversal | -0.04 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.08 |
| rank IC x 100 | 0.47 | 0.60 |
| IC t-stat | 6.21 | 5.49 |
| P&L t-stat, gross, unsmoothed | 0.32 | -0.22 |
| Sharpe, gross, best-net half-life | -0.06 | -0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 | -0.38 |
| best-net half-life | 60 | 60 |
| style R² | 0.37 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.11 | **-0.04** | 0.12 | 0.02 | 0.09 |
| unsmoothed (h0) | 0.11 | -0.04 | 0.12 | 0.02 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.15 | -0.31 | 0.05 | 0.03 | -0.23 | 0.12 | 0.03 | 0.04 | 0.20 | 0.06 | 0.05 | 0.47 | 0.07 | -0.01 | 0.37 | -0.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | 0.11 | -0.77% | 0.72% | 5.7% |
| 2 | -0.40 | 0.05 | -0.69% | 0.53% | 4.2% |
| 5 | -0.43 | -0.03 | -0.74% | 0.43% | 3.4% |
| 10 | -0.44 | -0.08 | -0.76% | 0.37% | 2.9% |
| 20 | -0.44 | -0.10 | -0.74% | 0.33% | 2.6% |
| 40 | -0.41 | -0.08 | -0.68% | 0.30% | 2.4% |
| 60 | -0.38 | -0.06 | -0.64% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.45 | 0.43 | 0.43 | 0.43 | 0.41 | 0.40 | 0.41 | 0.39 | 0.38 | 0.38 | 0.36 | 0.35 | 0.36 | 0.36 | 0.34 | 0.34 | 0.34 | 0.35 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | -0.62 | -1.46 | -0.62 | -1.46 | -1.49 | -1.94 |
| 2013 | 0.22 | -0.79 | -1.68 | -0.79 | -1.68 | -0.33 | -0.77 |
| 2014 | 0.81 | 1.56 | 0.87 | 1.56 | 0.87 | 0.38 | 0.03 |
| 2015 | 0.72 | 0.97 | 0.36 | 0.97 | 0.36 | 0.68 | 0.34 |
| 2016 | 0.40 | -0.22 | -0.82 | -0.22 | -0.82 | -0.45 | -0.79 |
| 2017 | 0.61 | 0.02 | -0.63 | 0.02 | -0.63 | -0.82 | -1.19 |
| 2018 | 0.46 | 0.35 | -0.28 | 0.35 | -0.28 | -0.33 | -0.70 |
| 2019 | -0.08 | -1.74 | -2.45 | -1.74 | -2.45 | -1.59 | -1.95 |
| 2020 | 0.05 | -1.35 | -1.70 | -1.35 | -1.70 | -0.84 | -1.12 |
| 2021 | 1.15 | 2.30 | 1.93 | 2.30 | 1.93 | 2.43 | 2.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.11

- Top 1% of name-days: -897% of the gross P&L (12% of the absolute contributions); top 10 names: -66%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.47% against 0.19%).
- Against the market: long side 0.31% a year (Sharpe 0.24), short side -0.13% (Sharpe -0.09; positive = its names lagged the market); long share 175%. Raw: long 8.18%, short -7.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 141% | 0.27% | 0.29 | 0.31 |
| mid | 55% | 0.11% | 0.11 | 0.33 |
| high | -96% | -0.18% | -0.22 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | -0.058% | -30.2% | 2459 |
| AVII@2004-01-02 | SRPT | -0.055% | -28.6% | 2195 |
| RUN@2015-08-05 | RUN | -0.045% | -23.3% | 1232 |
| NFLX@2004-01-02 | NFLX | -0.044% | -22.7% | 2445 |
| NBIX@2004-01-02 | NBIX | -0.041% | -21.1% | 2340 |
| FLGT@2016-09-29 | FLGT | 0.040% | 20.9% | 422 |
| BWS@2004-01-02 | CAL | 0.038% | 19.7% | 2344 |
| PLAY@2014-10-10 | PLAY | 0.038% | 19.6% | 1446 |
| REGN@2004-01-02 | REGN | -0.037% | -19.1% | 2468 |
| SPWRA@2008-09-30 | SPWR | 0.037% | 19.0% | 2236 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00121 | 171.6% | -0.2068% | -10.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00072 | 281.1% | -0.2032% | -10.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00097 | 199.7% | -0.1940% | -10.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00217 | 87.7% | -0.1902% | -9.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00108 | 151.2% | -0.1628% | -8.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00055 | 295.4% | -0.1620% | -8.4% |  |
| 2012-06-18 | BODY@2010-10-15 | BODY | 0.00296 | -48.6% | -0.1439% | -7.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00154 | -92.8% | 0.1433% | 7.5% | yes |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00150 | 91.1% | 0.1362% | 7.1% |  |
| 2014-02-14 | CRAY@2004-01-02 | CRAY | -0.00345 | 39.0% | -0.1347% | -7.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.55 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **84,177**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
