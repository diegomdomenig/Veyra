# r2_fl34_nt_late_filing_drift__first

FL34 late-filing drift: minus the sum over the firm's NT 10-K / NT 10-Q notices (known by 15:30, member on the known day, same form within 5 sessions counted once) of weight x 0.5^((t - t0)/h), weight 1.5 for an NT 10-Q and 1 for an NT 10-K, traded from the close of the known day; others 0, sessions with no live notice NaN; only a firm's first notice in 504 sessions (no NT of either form on rows t0-504 .. t0-1); half-life 42 sessions, kernel cut at 210.

Family FL, catalogue idea FL34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.55 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.53 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -125% / 46% / -16% |
| rank IC (1 session ahead), mean | -0.0045 |
| IC information ratio, annualised | -0.71 |
| IC t-stat (Newey-West, 10 lags) | -2.34 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0018 / 0.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.03 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.39 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 1.58% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.02% / 2.26% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.55 |
| best-gross half-life | 0 | 5 |
| Sharpe, gross, unsmoothed | 0.60 | 0.54 |
| residual Sharpe after momentum and reversal | 0.55 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.52 |
| rank IC x 100 | -0.45 | 0.13 |
| IC t-stat | -2.34 | 0.99 |
| P&L t-stat, gross, unsmoothed | 2.03 | 1.73 |
| Sharpe, gross, best-net half-life | 0.59 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.43 |
| best-net half-life | 5 | 5 |
| style R² | 0.05 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.60 | **0.55** | 0.12 | -0.00 | 0.02 |
| unsmoothed (h0) | 0.60 | 0.55 | 0.12 | -0.00 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.01 | -0.05 | 0.01 | -0.01 | -0.11 | 0.12 | 0.00 | 0.03 | 0.07 | -0.07 | -0.07 | -0.09 | -0.09 | 0.00 | 0.05 | 0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.39 | 0.60 | 1.51% | 0.54% | 4.3% |
| 2 | 0.41 | 0.60 | 1.59% | 0.45% | 3.6% |
| 5 | 0.42 | 0.59 | 1.58% | 0.41% | 3.3% |
| 10 | 0.41 | 0.58 | 1.52% | 0.39% | 3.1% |
| 20 | 0.35 | 0.52 | 1.25% | 0.36% | 2.9% |
| 40 | 0.28 | 0.46 | 0.94% | 0.34% | 2.7% |
| 60 | 0.25 | 0.44 | 0.80% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.45 | -0.48 | -0.48 | -0.46 | -0.43 | -0.43 | -0.45 | -0.44 | -0.43 | -0.43 | -0.43 | -0.41 | -0.42 | -0.43 | -0.42 | -0.41 | -0.43 | -0.43 | -0.41 | -0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.53 | -1.38 | -1.60 | -1.38 | -1.60 | -1.41 | -1.59 |
| 2013 | -0.56 | 1.21 | 0.92 | 1.21 | 0.92 | 1.24 | 1.00 |
| 2014 | -1.34 | 1.75 | 1.54 | 1.75 | 1.54 | 1.85 | 1.67 |
| 2015 | -0.39 | 0.44 | 0.22 | 0.44 | 0.22 | 0.60 | 0.42 |
| 2016 | 0.54 | -0.49 | -0.72 | -0.49 | -0.72 | -0.41 | -0.61 |
| 2017 | -0.16 | 0.89 | 0.66 | 0.89 | 0.66 | 0.71 | 0.51 |
| 2018 | 0.37 | 2.26 | 2.07 | 2.26 | 2.07 | 2.22 | 2.05 |
| 2019 | 0.03 | 0.38 | 0.17 | 0.38 | 0.17 | 0.13 | -0.04 |
| 2020 | -0.30 | 1.15 | 0.96 | 1.15 | 0.96 | 1.33 | 1.17 |
| 2021 | -2.12 | -0.29 | -0.46 | -0.29 | -0.46 | -0.46 | -0.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.60

- Top 1% of name-days: -125% of the gross P&L (46% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 1.93% against 2.31%).
- Against the market: long side -0.11% a year (Sharpe -0.06), short side 2.41% (Sharpe 0.58; positive = its names lagged the market); long share -5%. Raw: long 7.76%, short -5.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | 1.45% | 0.53 | 0.44 |
| mid | 4% | 0.08% | 0.03 | 0.33 |
| high | 34% | 0.77% | 0.36 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | -0.570% | -24.7% | 547 |
| NVAX@2004-01-02 | NVAX | -0.384% | -16.7% | 985 |
| CWEI@2004-01-02 |  | -0.348% | -15.1% | 1340 |
| SOLR@2008-07-24 |  | 0.333% | 14.5% | 506 |
| ESI@2004-01-02 | ESI | 0.276% | 12.0% | 691 |
| AEGR@2010-10-22 | AEGR | 0.271% | 11.8% | 817 |
| XON@2013-08-08 |  | 0.224% | 9.7% | 1343 |
| PUMP@2017-03-17 | PUMP | 0.224% | 9.7% | 525 |
| TSLA@2010-06-29 | TSLA | -0.201% | -8.7% | 2517 |
| CRS@2004-01-02 | CRS | -0.199% | -8.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.03508 | 64.9% | -2.2755% | -9.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01665 | -92.8% | 1.5445% | 6.7% | yes |
| 2019-03-01 | XON@2013-08-08 | XON | -0.03171 | -36.5% | 1.1579% | 5.0% |  |
| 2012-02-09 | DMND@2005-07-21 | DMND | -0.02912 | -36.9% | 1.0748% | 4.7% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.01765 | -55.0% | 0.9709% | 4.2% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | -0.02010 | -48.0% | 0.9648% | 4.2% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.01164 | 76.2% | -0.8869% | -3.9% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.01707 | -51.9% | 0.8853% | 3.8% |  |
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.01943 | 45.2% | -0.8783% | -3.8% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.01675 | 51.2% | -0.8583% | -3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.42 | -0.36 | -0.20 |

## Trials

Trials in this window, every evaluation counted: **39,440**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
