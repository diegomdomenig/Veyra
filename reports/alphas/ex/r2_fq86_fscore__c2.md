# r2_fq86_fscore__c2

Control (one check alone): CFO > 0.

Family FU-Q, catalogue idea FQ86; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.12** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.26 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.29 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -961% / 19% / -229% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.60 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 10% |
| event IC (scored names only), mean / t-stat | -0.0047 / -1.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.36 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.05 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / -0.27% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | 0.00 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.12 | 0.00 |
| residual Sharpe after momentum and reversal | 0.26 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.18 |
| rank IC x 100 | 0.09 | 0.69 |
| IC t-stat | 0.60 | 5.47 |
| P&L t-stat, gross, unsmoothed | 0.36 | 0.00 |
| Sharpe, gross, best-net half-life | 0.12 | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | -0.09 |
| best-net half-life | 0 | 0 |
| style R² | 0.61 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.12 | **0.26** | -0.33 | 0.00 | 0.11 |
| unsmoothed (h0) | 0.12 | 0.26 | -0.33 | 0.00 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.04 | -0.45 | 0.07 | 0.02 | -0.24 | -0.33 | -0.00 | -0.34 | 0.18 | 0.28 | 0.35 | 0.67 | 0.39 | -0.27 | 0.61 | -0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.05 | 0.12 | -0.22% | 0.50% | 4.0% |
| 2 | -0.08 | 0.07 | -0.36% | 0.41% | 3.3% |
| 5 | -0.10 | 0.05 | -0.43% | 0.39% | 3.1% |
| 10 | -0.11 | 0.03 | -0.49% | 0.38% | 3.0% |
| 20 | -0.12 | 0.02 | -0.53% | 0.37% | 2.9% |
| 40 | -0.12 | 0.02 | -0.55% | 0.37% | 2.9% |
| 60 | -0.13 | 0.01 | -0.56% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.08 | 0.07 | 0.06 | 0.06 | 0.06 | 0.07 | 0.07 | 0.06 | 0.06 | 0.05 | 0.05 | 0.05 | 0.04 | 0.04 | 0.03 | 0.03 | 0.02 | 0.02 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.23 | 0.02 | -0.25 | 0.02 | -0.25 | 0.02 | -0.25 |
| 2013 | -0.16 | 0.82 | 0.57 | 0.82 | 0.57 | 0.82 | 0.57 |
| 2014 | -0.34 | -0.58 | -0.76 | -0.58 | -0.76 | -0.58 | -0.76 |
| 2015 | -0.76 | -0.48 | -0.64 | -0.48 | -0.64 | -0.48 | -0.64 |
| 2016 | 0.93 | 2.19 | 2.06 | 2.19 | 2.06 | 2.19 | 2.06 |
| 2017 | 0.11 | -0.95 | -1.13 | -0.95 | -1.13 | -0.95 | -1.13 |
| 2018 | 0.42 | 0.65 | 0.46 | 0.65 | 0.46 | 0.65 | 0.46 |
| 2019 | 0.06 | -1.24 | -1.44 | -1.24 | -1.44 | -1.24 | -1.44 |
| 2020 | -0.02 | -1.41 | -1.54 | -1.41 | -1.54 | -1.41 | -1.54 |
| 2021 | 0.94 | 2.28 | 2.12 | 2.28 | 2.12 | 2.28 | 2.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.12

- Top 1% of name-days: -961% of the gross P&L (19% of the absolute contributions); top 10 names: -229%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 1.24% against 0.53%).
- Against the market: long side 0.78% a year (Sharpe 0.36), short side -0.27% (Sharpe -0.05; positive = its names lagged the market); long share 154%. Raw: long 8.65%, short -8.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 212% | 1.13% | 0.49 | 0.38 |
| mid | -72% | -0.38% | -0.18 | 0.34 |
| high | -40% | -0.21% | -0.16 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | -0.187% | -35.1% | 2517 |
| AVII@2004-01-02 | SRPT | -0.167% | -31.4% | 2328 |
| EXAS@2004-01-02 | EXAS | -0.139% | -26.1% | 2469 |
| STRP@2013-08-01 |  | -0.124% | -23.3% | 565 |
| REGN@2004-01-02 | REGN | -0.117% | -22.0% | 2517 |
| NBIX@2004-01-02 | NBIX | -0.101% | -19.0% | 2454 |
| NKTR@2004-01-02 | NKTR | -0.100% | -18.8% | 2476 |
| RUN@2015-08-05 | RUN | -0.098% | -18.4% | 1300 |
| AMD@2004-01-02 | AMD | -0.094% | -17.7% | 1532 |
| ICPT@2012-10-11 | ICPT | -0.089% | -16.8% | 2014 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00336 | 281.1% | -0.9433% | -17.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00346 | 199.7% | -0.6901% | -13.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00206 | 295.4% | -0.6095% | -11.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00337 | 168.1% | -0.5661% | -10.6% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.01283 | 38.4% | -0.4932% | -9.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00267 | 170.8% | -0.4566% | -8.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00301 | 151.2% | -0.4546% | -8.5% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00520 | 86.9% | -0.4514% | -8.5% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00392 | 97.6% | -0.3829% | -7.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00149 | 230.9% | -0.3436% | -6.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.48 | -0.02 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **83,176**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
