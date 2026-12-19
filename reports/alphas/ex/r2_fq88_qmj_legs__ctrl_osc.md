# r2_fq88_qmj_legs__ctrl_osc

Control (SAFE component, FQ35a minimal): -Ohlson O-score.

Family FU-Q, catalogue idea FQ88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.20** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.30 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.36 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -308% / 12% / 7% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 1.11 |
| IC t-stat (Newey-West, 10 lags) | 3.29 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0030 / 3.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.50 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | -0.20% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / -0.04% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | -0.16 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.20 | -0.16 |
| residual Sharpe after momentum and reversal | 0.30 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | -0.01 |
| rank IC x 100 | 0.30 | 0.52 |
| IC t-stat | 3.29 | 3.71 |
| P&L t-stat, gross, unsmoothed | 0.50 | -0.43 |
| Sharpe, gross, best-net half-life | 0.20 | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.32 |
| best-net half-life | 0 | 0 |
| style R² | 0.47 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.20 | **0.30** | -0.02 | -0.06 | 0.01 |
| unsmoothed (h0) | 0.20 | 0.30 | -0.02 | -0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.13 | -0.25 | 0.04 | 0.14 | -0.31 | -0.06 | 0.11 | -0.05 | 0.10 | 0.09 | 0.07 | 0.40 | -0.31 | -0.11 | 0.47 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.20 | -0.20% | 0.34% | 2.7% |
| 2 | -0.14 | 0.13 | -0.28% | 0.30% | 2.4% |
| 5 | -0.18 | 0.09 | -0.36% | 0.28% | 2.2% |
| 10 | -0.19 | 0.07 | -0.39% | 0.28% | 2.2% |
| 20 | -0.19 | 0.07 | -0.37% | 0.27% | 2.1% |
| 40 | -0.16 | 0.10 | -0.31% | 0.26% | 2.1% |
| 60 | -0.14 | 0.12 | -0.27% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.29 | 0.27 | 0.26 | 0.26 | 0.25 | 0.25 | 0.25 | 0.24 | 0.23 | 0.23 | 0.23 | 0.22 | 0.23 | 0.22 | 0.23 | 0.23 | 0.23 | 0.23 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | -1.84 | -2.21 | -1.84 | -2.21 | -1.84 | -2.21 |
| 2013 | -0.38 | -1.60 | -1.96 | -1.60 | -1.96 | -1.60 | -1.96 |
| 2014 | 0.49 | 0.14 | -0.20 | 0.14 | -0.20 | 0.14 | -0.20 |
| 2015 | 0.31 | 1.44 | 1.10 | 1.44 | 1.10 | 1.44 | 1.10 |
| 2016 | 0.44 | 0.79 | 0.48 | 0.79 | 0.48 | 0.79 | 0.48 |
| 2017 | 0.30 | -1.46 | -1.81 | -1.46 | -1.81 | -1.46 | -1.81 |
| 2018 | 0.70 | 1.71 | 1.37 | 1.71 | 1.37 | 1.71 | 1.37 |
| 2019 | -0.21 | -1.36 | -1.70 | -1.36 | -1.70 | -1.36 | -1.70 |
| 2020 | 0.41 | 0.66 | 0.44 | 0.66 | 0.44 | 0.66 | 0.44 |
| 2021 | 0.94 | 1.91 | 1.65 | 1.91 | 1.65 | 1.91 | 1.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.20

- Top 1% of name-days: -308% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.69% against 0.39%).
- Against the market: long side 0.40% a year (Sharpe 0.25), short side -0.04% (Sharpe -0.02; positive = its names lagged the market); long share 110%. Raw: long 8.28%, short -7.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 412% | 1.59% | 1.23 | 0.34 |
| mid | -140% | -0.54% | -0.41 | 0.33 |
| high | -172% | -0.66% | -0.85 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLGT@2016-09-29 | FLGT | 0.061% | 15.8% | 442 |
| MED@2004-01-02 | MED | 0.056% | 14.4% | 2465 |
| EPAM@2012-02-08 | EPAM | 0.053% | 13.7% | 2098 |
| RGEN@2004-01-02 | RGEN | 0.052% | 13.4% | 1911 |
| DPZ@2004-07-13 | DPZ | -0.050% | -13.0% | 2477 |
| AVII@2004-01-02 | SRPT | -0.049% | -12.7% | 2328 |
| PODD@2007-05-15 | PODD | -0.049% | -12.6% | 2477 |
| NKTR@2004-01-02 | NKTR | -0.048% | -12.5% | 2476 |
| BCEI@2011-12-15 |  | 0.046% | 12.0% | 1285 |
| PANW@2012-07-20 | PANW | -0.045% | -11.8% | 2081 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00177 | 168.1% | -0.2971% | -7.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00096 | 295.4% | -0.2830% | -7.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00099 | 281.1% | -0.2775% | -7.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00135 | 199.7% | -0.2698% | -7.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00159 | 130.4% | 0.2076% | 5.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00118 | 171.6% | -0.2017% | -5.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00096 | 193.5% | -0.1857% | -4.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00171 | -92.8% | 0.1583% | 4.1% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00066 | 230.9% | -0.1533% | -4.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00089 | 170.8% | -0.1527% | -4.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.84 | 0.25 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **86,333**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
