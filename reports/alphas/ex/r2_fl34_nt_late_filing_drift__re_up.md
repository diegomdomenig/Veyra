# r2_fl34_nt_late_filing_drift__re_up

FL34 late-filing drift: minus the sum over the firm's NT 10-K / NT 10-Q notices (known by 15:30, member on the known day, same form within 5 sessions counted once) of weight x 0.5^((t - t0)/h), weight 1.5 for an NT 10-Q and 1 for an NT 10-K, traded from the close of the known day; others 0, sessions with no live notice NaN; only notices that did not fall on the notice day: industry-adjusted return from the close before to 15:30 of the known day at or above 0; half-life 42 sessions, kernel cut at 210.

Family FL, catalogue idea FL34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.51 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.51 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -87% / 50% / -61% |
| rank IC (1 session ahead), mean | -0.0052 |
| IC information ratio, annualised | -0.82 |
| IC t-stat (Newey-West, 10 lags) | -2.70 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0052 / -0.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.85 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.43 |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 2.07% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.56% / 3.23% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.59 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.56 | 0.57 |
| residual Sharpe after momentum and reversal | 0.51 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.56 |
| rank IC x 100 | -0.52 | -0.08 |
| IC t-stat | -2.70 | -0.46 |
| P&L t-stat, gross, unsmoothed | 1.85 | 1.89 |
| Sharpe, gross, best-net half-life | 0.57 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.49 |
| best-net half-life | 10 | 10 |
| style R² | 0.03 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.57 | **0.51** | 0.17 | 0.02 | 0.03 |
| unsmoothed (h0) | 0.56 | 0.48 | 0.18 | 0.03 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.05 | 0.01 | 0.02 | 0.01 | -0.01 | 0.15 | 0.01 | 0.09 | 0.03 | -0.08 | -0.08 | -0.06 | -0.10 | 0.04 | 0.03 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.39 | 0.56 | 1.90% | 0.56% | 4.4% |
| 2 | 0.40 | 0.54 | 1.91% | 0.47% | 3.7% |
| 5 | 0.43 | 0.57 | 2.04% | 0.43% | 3.4% |
| 10 | 0.43 | 0.57 | 2.07% | 0.41% | 3.3% |
| 20 | 0.40 | 0.54 | 1.87% | 0.39% | 3.1% |
| 40 | 0.36 | 0.50 | 1.60% | 0.37% | 2.9% |
| 60 | 0.34 | 0.48 | 1.44% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.52 | -0.55 | -0.53 | -0.54 | -0.53 | -0.53 | -0.53 | -0.51 | -0.53 | -0.50 | -0.52 | -0.50 | -0.51 | -0.51 | -0.47 | -0.47 | -0.49 | -0.53 | -0.53 | -0.49 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.21 | -1.57 | -1.73 | -1.64 | -1.83 | -1.57 | -1.73 |
| 2013 | -0.80 | -0.31 | -0.49 | -0.05 | -0.25 | -0.31 | -0.49 |
| 2014 | -0.99 | 2.43 | 2.27 | 2.56 | 2.38 | 2.43 | 2.27 |
| 2015 | -0.94 | 0.70 | 0.54 | 0.80 | 0.60 | 0.70 | 0.54 |
| 2016 | 0.26 | -0.76 | -0.92 | -1.01 | -1.21 | -0.76 | -0.92 |
| 2017 | -0.31 | 1.08 | 0.92 | 1.36 | 1.18 | 1.08 | 0.92 |
| 2018 | -0.04 | 2.37 | 2.23 | 2.44 | 2.27 | 2.37 | 2.23 |
| 2019 | 0.23 | -0.34 | -0.47 | -0.05 | -0.20 | -0.34 | -0.47 |
| 2020 | 0.05 | 1.22 | 1.11 | 0.73 | 0.59 | 1.22 | 1.11 |
| 2021 | -1.50 | 0.63 | 0.50 | 0.46 | 0.31 | 0.63 | 0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.57

- Top 1% of name-days: -87% of the gross P&L (50% of the absolute contributions); top 10 names: -61%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 2.32% against 2.73%).
- Against the market: long side -0.56% a year (Sharpe -0.31), short side 3.23% (Sharpe 0.66; positive = its names lagged the market); long share -21%. Raw: long 7.31%, short -4.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 2.13% | 0.59 | 0.45 |
| mid | -27% | -0.74% | -0.25 | 0.32 |
| high | 49% | 1.33% | 0.70 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.575% | -21.1% | 1340 |
| PUMP@2017-03-17 | PUMP | 0.513% | 18.8% | 525 |
| GVA@2004-01-02 | GVA | -0.415% | -15.2% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.404% | -14.8% | 2517 |
| WCC@2004-01-02 | WCC | -0.402% | -14.7% | 2517 |
| UCTT@2004-03-25 | UCTT | -0.374% | -13.7% | 1196 |
| FLR@2004-01-02 | FLR | -0.372% | -13.6% | 2517 |
| MDP@2004-01-02 |  | 0.362% | 13.3% | 2517 |
| SOLR@2008-07-24 |  | 0.335% | 12.3% | 506 |
| ASTE@2004-01-02 | ASTE | -0.321% | -11.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | PUMP@2017-03-17 | PUMP | -0.04998 | -41.8% | 2.0872% | 7.7% |  |
| 2019-03-14 | WAGE@2012-05-10 | WAGE | -0.06437 | 30.5% | -1.9654% | -7.2% |  |
| 2020-03-19 | PUMP@2017-03-17 | PUMP | -0.04044 | 39.7% | -1.6067% | -5.9% |  |
| 2019-04-30 | PI@2016-07-21 | PI | -0.04495 | 34.9% | -1.5681% | -5.8% |  |
| 2019-05-09 | TEN@2004-01-02 | TEN | -0.04139 | -37.5% | 1.5515% | 5.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01669 | -92.8% | 1.5483% | 5.7% | yes |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | -0.03141 | -48.0% | 1.5080% | 5.5% |  |
| 2020-03-16 | PUMP@2017-03-17 | PUMP | -0.04312 | -33.5% | 1.4450% | 5.3% |  |
| 2015-02-13 | MX@2011-03-11 | MX | -0.02764 | -49.9% | 1.3803% | 5.1% |  |
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.02914 | 45.2% | -1.3176% | -4.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.56

- Top 1% of name-days: -77% of the gross P&L (50% of the absolute contributions); top 10 names: -42%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 2.34% against 2.70%).
- Against the market: long side -0.45% a year (Sharpe -0.24), short side 3.10% (Sharpe 0.62; positive = its names lagged the market); long share -17%. Raw: long 7.42%, short -4.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 1.72% | 0.47 | 0.45 |
| mid | -7% | -0.19% | -0.06 | 0.32 |
| high | 43% | 1.17% | 0.60 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.494% | -18.3% | 1340 |
| UCTT@2004-03-25 | UCTT | -0.443% | -16.4% | 1196 |
| GVA@2004-01-02 | GVA | -0.422% | -15.6% | 2517 |
| WCC@2004-01-02 | WCC | -0.412% | -15.2% | 2517 |
| CUTR@2004-03-31 | CUTR | 0.398% | 14.7% | 1007 |
| TSLA@2010-06-29 | TSLA | -0.385% | -14.3% | 2517 |
| SOLR@2008-07-24 |  | 0.342% | 12.6% | 506 |
| SUPN@2012-05-01 | SUPN | -0.339% | -12.5% | 1638 |
| PUMP@2017-03-17 | PUMP | 0.324% | 12.0% | 525 |
| AEGR@2010-10-22 | AEGR | 0.305% | 11.3% | 817 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.02434 | 76.2% | -1.8545% | -6.9% |  |
| 2019-01-07 | CUTR@2004-03-31 | CUTR | -0.08173 | -21.7% | 1.7706% | 6.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01735 | -92.8% | 1.6092% | 6.0% | yes |
| 2019-05-09 | TEN@2004-01-02 | TEN | -0.04206 | -37.5% | 1.5766% | 5.8% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | -0.03177 | -48.0% | 1.5254% | 5.6% |  |
| 2019-04-30 | PI@2016-07-21 | PI | -0.04301 | 34.9% | -1.5004% | -5.6% |  |
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.03284 | 45.2% | -1.4848% | -5.5% |  |
| 2020-03-09 | PUMP@2017-03-17 | PUMP | -0.03296 | -41.8% | 1.3767% | 5.1% |  |
| 2019-04-05 | CYBX@2004-01-02 | LIVN | -0.04911 | -27.9% | 1.3691% | 5.1% |  |
| 2015-02-13 | MX@2011-03-11 | MX | -0.02708 | -49.9% | 1.3521% | 5.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.52 | -0.51 | -0.29 |

## Trials

Trials in this window, every evaluation counted: **40,854**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
