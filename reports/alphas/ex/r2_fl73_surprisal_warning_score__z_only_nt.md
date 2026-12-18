# r2_fl73_surprisal_warning_score__z_only_nt

FL73 single component nt: minus the sum over the firm's NT 10-K / NT 10-Q events (known by 15:30, member on the known day, within 5 sessions counted once) of 0.5^((t - t0)/126), kernel cut at 1,003 sessions; others 0, sessions with none NaN; z transform (the weights size the bets).

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.42 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.40 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -298% / 33% / -33% |
| rank IC (1 session ahead), mean | -0.0026 |
| IC information ratio, annualised | -0.49 |
| IC t-stat (Newey-West, 10 lags) | -1.61 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | 0.0029 / 1.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.68 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 0.70% |
| daily turnover | 2.4% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.27% / 0.97% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.44 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | 0.50 | 0.41 |
| residual Sharpe after momentum and reversal | 0.42 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.38 |
| rank IC x 100 | -0.26 | 0.41 |
| IC t-stat | -1.61 | 3.51 |
| P&L t-stat, gross, unsmoothed | 1.68 | 1.32 |
| Sharpe, gross, best-net half-life | 0.51 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.27 |
| best-net half-life | 10 | 20 |
| style R² | 0.07 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.51 | **0.42** | 0.13 | 0.01 | 0.06 |
| unsmoothed (h0) | 0.50 | 0.41 | 0.13 | 0.01 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.01 | 0.01 | 0.03 | -0.00 | -0.05 | 0.21 | -0.00 | 0.11 | 0.06 | -0.11 | -0.14 | -0.09 | -0.15 | 0.06 | 0.07 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.26 | 0.50 | 0.65% | 0.37% | 2.9% |
| 2 | 0.27 | 0.50 | 0.67% | 0.33% | 2.6% |
| 5 | 0.27 | 0.50 | 0.68% | 0.32% | 2.5% |
| 10 | 0.28 | 0.51 | 0.70% | 0.31% | 2.4% |
| 20 | 0.27 | 0.50 | 0.67% | 0.30% | 2.4% |
| 40 | 0.25 | 0.47 | 0.59% | 0.29% | 2.3% |
| 60 | 0.22 | 0.46 | 0.52% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.26 | -0.27 | -0.26 | -0.25 | -0.25 | -0.24 | -0.24 | -0.24 | -0.23 | -0.24 | -0.24 | -0.24 | -0.24 | -0.24 | -0.24 | -0.22 | -0.22 | -0.23 | -0.23 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.89 | -1.52 | -1.75 | -1.73 | -1.99 | -1.52 | -1.75 |
| 2013 | -0.28 | 1.74 | 1.47 | 1.71 | 1.40 | 1.74 | 1.47 |
| 2014 | -0.89 | 1.37 | 1.15 | 1.39 | 1.14 | 1.37 | 1.15 |
| 2015 | -0.47 | 0.36 | 0.15 | 0.37 | 0.13 | 0.36 | 0.15 |
| 2016 | 0.58 | 0.23 | -0.00 | 0.16 | -0.09 | 0.23 | -0.00 |
| 2017 | -0.09 | 1.42 | 1.18 | 1.52 | 1.26 | 1.42 | 1.18 |
| 2018 | 0.35 | 2.46 | 2.21 | 2.60 | 2.33 | 2.46 | 2.21 |
| 2019 | 0.17 | -0.92 | -1.16 | -0.81 | -1.07 | -0.92 | -1.16 |
| 2020 | 0.20 | 0.75 | 0.54 | 0.63 | 0.41 | 0.75 | 0.54 |
| 2021 | -1.33 | -0.27 | -0.48 | -0.23 | -0.45 | -0.27 | -0.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.51

- Top 1% of name-days: -298% of the gross P&L (33% of the absolute contributions); top 10 names: -33%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.95% against 1.25%).
- Against the market: long side 0.27% a year (Sharpe 0.20), short side 0.97% (Sharpe 0.36; positive = its names lagged the market); long share 22%. Raw: long 8.13%, short -6.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.48% | 0.27 | 0.46 |
| mid | -19% | -0.23% | -0.15 | 0.32 |
| high | 80% | 1.01% | 0.82 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.205% | -16.3% | 1340 |
| BE@2018-07-25 | BE | -0.198% | -15.8% | 547 |
| TSLA@2010-06-29 | TSLA | -0.174% | -13.9% | 2517 |
| SOLR@2008-07-24 |  | 0.162% | 12.9% | 506 |
| OCN@2004-01-02 | OCN | 0.146% | 11.6% | 1125 |
| FLR@2004-01-02 | FLR | -0.140% | -11.2% | 2517 |
| CSC@2004-01-02 |  | -0.137% | -11.0% | 1340 |
| TEN@2004-01-02 | TEN | 0.120% | 9.6% | 2181 |
| AEGR@2010-10-22 | AEGR | 0.118% | 9.4% | 817 |
| WCC@2004-01-02 | WCC | -0.110% | -8.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00800 | -92.8% | 0.7423% | 5.9% | yes |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.01000 | 64.9% | -0.6490% | -5.2% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00817 | -55.0% | 0.4493% | 3.6% |  |
| 2015-02-13 | MX@2011-03-11 | MX | -0.00867 | -49.9% | 0.4327% | 3.5% |  |
| 2015-11-06 | CAND@2004-01-02 | ICON | -0.00754 | -57.2% | 0.4314% | 3.4% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | -0.00888 | -48.0% | 0.4265% | 3.4% |  |
| 2021-09-13 | MWK@2019-06-12 | ATER | -0.00792 | 52.4% | -0.4145% | -3.3% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00799 | -51.9% | 0.4140% | 3.3% |  |
| 2016-08-10 | DXPE@2004-01-02 | DXPE | -0.00706 | 58.3% | -0.4114% | -3.3% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.00801 | 51.2% | -0.4103% | -3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.50

- Top 1% of name-days: -295% of the gross P&L (33% of the absolute contributions); top 10 names: -38%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.98% against 1.27%).
- Against the market: long side 0.23% a year (Sharpe 0.17), short side 1.02% (Sharpe 0.37; positive = its names lagged the market); long share 18%. Raw: long 8.10%, short -6.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.54% | 0.30 | 0.46 |
| mid | -15% | -0.20% | -0.13 | 0.32 |
| high | 73% | 0.92% | 0.75 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | -0.238% | -18.8% | 547 |
| CWEI@2004-01-02 |  | -0.208% | -16.4% | 1340 |
| TSLA@2010-06-29 | TSLA | -0.182% | -14.4% | 2517 |
| SOLR@2008-07-24 |  | 0.158% | 12.4% | 506 |
| OCN@2004-01-02 | OCN | 0.140% | 11.1% | 1125 |
| CSC@2004-01-02 |  | -0.132% | -10.5% | 1340 |
| NVAX@2004-01-02 | NVAX | -0.128% | -10.1% | 985 |
| FLR@2004-01-02 | FLR | -0.127% | -10.1% | 2517 |
| TEN@2004-01-02 | TEN | 0.124% | 9.8% | 2181 |
| AEGR@2010-10-22 | AEGR | 0.116% | 9.2% | 817 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00789 | -92.8% | 0.7321% | 5.8% | yes |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.01022 | 64.9% | -0.6632% | -5.2% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00661 | 76.2% | -0.5035% | -4.0% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00823 | -55.0% | 0.4524% | 3.6% |  |
| 2015-11-06 | CAND@2004-01-02 | ICON | -0.00764 | -57.2% | 0.4371% | 3.5% |  |
| 2015-02-13 | MX@2011-03-11 | MX | -0.00874 | -49.9% | 0.4366% | 3.5% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | -0.00887 | -48.0% | 0.4260% | 3.4% |  |
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.00940 | 45.2% | -0.4250% | -3.4% |  |
| 2021-09-13 | MWK@2019-06-12 | ATER | -0.00786 | 52.4% | -0.4117% | -3.3% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00794 | -51.9% | 0.4116% | 3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | -0.29 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **64,087**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
