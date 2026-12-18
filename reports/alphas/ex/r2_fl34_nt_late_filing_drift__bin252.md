# r2_fl34_nt_late_filing_drift__bin252

FL34 late-filing drift, plain: -1 for a firm with an NT 10-K / NT 10-Q notice (known by 15:30, member on the known day) known on rows t-251 .. t (held 252 sessions); others 0, sessions with none NaN.

Family FL, catalogue idea FL34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.45 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.43 / 0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -278% / 39% / -64% |
| rank IC (1 session ahead), mean | -0.0034 |
| IC information ratio, annualised | -0.58 |
| IC t-stat (Newey-West, 10 lags) | -1.95 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0091 / -2.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.73 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.88% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.12% / 1.35% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.42 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.51 | 0.42 |
| residual Sharpe after momentum and reversal | 0.45 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.40 |
| rank IC x 100 | -0.34 | 0.24 |
| IC t-stat | -1.95 | 1.87 |
| P&L t-stat, gross, unsmoothed | 1.73 | 1.36 |
| Sharpe, gross, best-net half-life | 0.50 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.27 |
| best-net half-life | 2 | 2 |
| style R² | 0.06 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.51 | **0.45** | 0.13 | -0.01 | 0.04 |
| unsmoothed (h0) | 0.51 | 0.45 | 0.13 | -0.01 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.03 | -0.04 | 0.01 | 0.02 | -0.09 | 0.18 | 0.00 | 0.05 | 0.08 | -0.09 | -0.10 | -0.07 | -0.10 | 0.02 | 0.06 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.28 | 0.51 | 0.84% | 0.43% | 3.4% |
| 2 | 0.30 | 0.50 | 0.88% | 0.37% | 2.9% |
| 5 | 0.29 | 0.49 | 0.85% | 0.35% | 2.8% |
| 10 | 0.29 | 0.49 | 0.83% | 0.34% | 2.7% |
| 20 | 0.27 | 0.48 | 0.77% | 0.33% | 2.6% |
| 40 | 0.25 | 0.46 | 0.68% | 0.32% | 2.5% |
| 60 | 0.24 | 0.45 | 0.62% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.34 | -0.34 | -0.35 | -0.34 | -0.34 | -0.34 | -0.33 | -0.31 | -0.32 | -0.32 | -0.30 | -0.29 | -0.30 | -0.30 | -0.30 | -0.28 | -0.28 | -0.27 | -0.27 | -0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.93 | -1.13 | -1.38 | -1.13 | -1.38 | -1.14 | -1.36 |
| 2013 | -0.38 | 1.67 | 1.37 | 1.67 | 1.37 | 1.63 | 1.36 |
| 2014 | -1.22 | 1.02 | 0.78 | 1.02 | 0.78 | 1.09 | 0.86 |
| 2015 | -0.37 | 0.44 | 0.19 | 0.44 | 0.19 | 0.45 | 0.23 |
| 2016 | 0.50 | -0.01 | -0.26 | -0.01 | -0.26 | -0.05 | -0.28 |
| 2017 | -0.29 | 1.64 | 1.37 | 1.64 | 1.37 | 1.65 | 1.41 |
| 2018 | 0.42 | 2.25 | 2.03 | 2.25 | 2.03 | 2.15 | 1.94 |
| 2019 | 0.32 | -0.72 | -0.95 | -0.72 | -0.95 | -0.77 | -0.99 |
| 2020 | 0.02 | 0.60 | 0.40 | 0.60 | 0.40 | 0.68 | 0.50 |
| 2021 | -1.51 | -0.05 | -0.24 | -0.05 | -0.24 | -0.06 | -0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.51

- Top 1% of name-days: -278% of the gross P&L (39% of the absolute contributions); top 10 names: -64%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 1.24% against 1.52%).
- Against the market: long side 0.09% a year (Sharpe 0.06), short side 1.41% (Sharpe 0.42; positive = its names lagged the market); long share 6%. Raw: long 7.96%, short -6.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 0.90% | 0.42 | 0.46 |
| mid | -19% | -0.30% | -0.16 | 0.32 |
| high | 60% | 0.91% | 0.61 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | -0.335% | -22.1% | 547 |
| CWEI@2004-01-02 |  | -0.249% | -16.4% | 1340 |
| TSLA@2010-06-29 | TSLA | -0.229% | -15.0% | 2517 |
| SOLR@2008-07-24 |  | 0.181% | 11.9% | 506 |
| NVAX@2004-01-02 | NVAX | -0.179% | -11.7% | 985 |
| FLR@2004-01-02 | FLR | -0.157% | -10.3% | 2517 |
| IRTC@2016-10-20 | IRTC | -0.156% | -10.3% | 1048 |
| PUMP@2017-03-17 | PUMP | 0.144% | 9.5% | 525 |
| OCN@2004-01-02 | OCN | 0.141% | 9.3% | 1125 |
| CRMT@2004-01-02 | CRMT | -0.135% | -8.9% | 1237 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.01425 | 64.9% | -0.9245% | -6.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00905 | -92.8% | 0.8394% | 5.5% | yes |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00865 | 76.2% | -0.6590% | -4.3% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | -0.01317 | -48.0% | 0.6320% | 4.2% |  |
| 2012-02-09 | DMND@2005-07-21 | DMND | -0.01660 | -36.9% | 0.6128% | 4.0% |  |
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.01278 | 45.2% | -0.5778% | -3.8% |  |
| 2021-09-13 | MWK@2019-06-12 | ATER | -0.01066 | 52.4% | -0.5584% | -3.7% |  |
| 2019-03-01 | PBYI@2012-10-19 | PBYI | -0.01310 | 40.0% | -0.5238% | -3.4% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00948 | -55.0% | 0.5213% | 3.4% |  |
| 2021-08-27 | MWK@2019-06-12 | ATER | -0.01058 | 47.2% | -0.4993% | -3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | -0.31 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **40,154**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
