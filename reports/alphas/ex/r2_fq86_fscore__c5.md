# r2_fq86_fscore__c5

Control (one check alone): lt_debt / A_avg below 4 quarters earlier (no debt at both dates passes).

Family FU-Q, catalogue idea FQ86; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.06** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.24 / -0.24 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.03 / -0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1631% / 11% / 303% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.65 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 34% |
| event IC (scored names only), mean / t-stat | 0.0015 / 0.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.16 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.50 |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -0.63% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.27% / -0.37% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.06 | -0.06 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.06 | -0.06 |
| residual Sharpe after momentum and reversal | -0.24 | -0.07 |
| Sharpe, gross, returns clipped at ±30% | -0.03 | -0.08 |
| rank IC x 100 | 0.14 | -0.12 |
| IC t-stat | 1.65 | -1.59 |
| P&L t-stat, gross, unsmoothed | -0.16 | -0.17 |
| Sharpe, gross, best-net half-life | -0.07 | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 | -0.43 |
| best-net half-life | 60 | 0 |
| style R² | 0.49 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.06 | **-0.24** | 0.16 | -0.03 | 0.29 |
| unsmoothed (h0) | -0.06 | -0.24 | 0.16 | -0.03 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.24 | -0.18 | 0.20 | 0.02 | -0.04 | -0.01 | 0.41 | 0.10 | 0.37 | 0.04 | -0.30 | -0.41 | -0.26 | -0.55 | 0.25 | 0.49 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.50 | -0.06 | -0.69% | 0.37% | 2.9% |
| 2 | -0.48 | -0.07 | -0.67% | 0.33% | 2.6% |
| 5 | -0.47 | -0.07 | -0.67% | 0.32% | 2.5% |
| 10 | -0.49 | -0.10 | -0.70% | 0.31% | 2.4% |
| 20 | -0.50 | -0.12 | -0.73% | 0.30% | 2.4% |
| 40 | -0.45 | -0.09 | -0.67% | 0.28% | 2.2% |
| 60 | -0.41 | -0.07 | -0.63% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.13 | 0.12 | 0.12 | 0.12 | 0.12 | 0.11 | 0.11 | 0.10 | 0.09 | 0.09 | 0.09 | 0.09 | 0.10 | 0.09 | 0.09 | 0.09 | 0.08 | 0.08 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | -0.41 | -1.09 | -0.41 | -1.09 | -0.51 | -1.04 |
| 2013 | -0.31 | -2.39 | -3.02 | -2.39 | -3.02 | -2.34 | -2.80 |
| 2014 | 0.90 | 2.17 | 1.56 | 2.17 | 1.56 | 2.10 | 1.64 |
| 2015 | 0.33 | 1.06 | 0.68 | 1.06 | 0.68 | 0.58 | 0.28 |
| 2016 | -0.24 | -1.80 | -2.19 | -1.80 | -2.19 | -2.23 | -2.53 |
| 2017 | 0.12 | -0.32 | -0.94 | -0.32 | -0.94 | -0.41 | -0.88 |
| 2018 | -0.06 | 1.58 | 1.09 | 1.58 | 1.09 | 1.45 | 1.07 |
| 2019 | -0.42 | -1.95 | -2.42 | -1.95 | -2.42 | -1.15 | -1.51 |
| 2020 | 0.23 | 0.84 | 0.53 | 0.84 | 0.53 | 1.17 | 0.91 |
| 2021 | 0.93 | -0.24 | -0.66 | -0.24 | -0.66 | -0.11 | -0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.06

- Top 1% of name-days: 1631% of the gross P&L (11% of the absolute contributions); top 10 names: 303%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.05% against -0.08%).
- Against the market: long side 0.16% a year (Sharpe 0.18), short side -0.23% (Sharpe -0.21; positive = its names lagged the market); long share -227%. Raw: long 8.03%, short -8.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 123% | -0.09% | -0.14 | 0.29 |
| mid | -95% | 0.07% | 0.09 | 0.33 |
| high | 71% | -0.05% | -0.08 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UBNT@2011-10-14 | UI | -0.042% | 54.3% | 2307 |
| MU@2004-01-02 | MU | -0.040% | 52.1% | 2517 |
| HTI@2004-11-01 | HALO | -0.040% | 51.8% | 2402 |
| INSM@2004-01-02 | INSM | -0.039% | 50.8% | 2055 |
| MUR@2004-01-02 | MUR | -0.038% | 50.0% | 2517 |
| AVII@2004-01-02 | SRPT | -0.037% | 48.4% | 2328 |
| TUP@2004-01-02 | TUP | 0.036% | -47.5% | 2368 |
| SPWRA@2008-09-30 | SPWR | 0.036% | -47.5% | 2331 |
| X@2004-01-02 | X | -0.035% | 45.4% | 2517 |
| RUN@2015-08-05 | RUN | -0.035% | 45.4% | 1300 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00132 | 199.7% | -0.2645% | 34.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00122 | 171.6% | -0.2100% | 27.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00153 | 124.5% | -0.1903% | 24.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00129 | 120.1% | -0.1550% | 20.2% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00137 | 108.3% | -0.1487% | 19.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00124 | 119.6% | -0.1479% | 19.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00159 | -92.8% | 0.1473% | -19.2% | yes |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00142 | 95.2% | -0.1352% | 17.6% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00131 | 97.6% | -0.1275% | 16.6% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00149 | 85.2% | -0.1267% | 16.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.22 | -0.19 |

## Trials

Trials in this window, every evaluation counted: **83,267**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
