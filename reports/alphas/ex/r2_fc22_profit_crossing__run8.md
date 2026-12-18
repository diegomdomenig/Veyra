# r2_fc22_profit_crossing__run8

Up-event at the release of a quarter with net_income_q > 0 after at least eight consecutive losses, down-event after at least eight profits; score +-min(|net_income_q| / assets[1] / 0.01, 1); held 120 sessions; other universe names 0; no position on sessions with fewer than 30 live events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.28** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.12 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.28 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -293% / 36% / 120% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.29 |
| IC t-stat (Newey-West, 10 lags) | 0.98 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0067 / -2.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.88 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.03 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -0.07% |
| daily turnover | 5.1% |
| cost-model cost a year | 2.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.79% / 1.61% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.28 | 0.17 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.28 | 0.17 |
| residual Sharpe after momentum and reversal | 0.12 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.16 |
| rank IC x 100 | 0.18 | 0.11 |
| IC t-stat | 0.98 | 0.80 |
| P&L t-stat, gross, unsmoothed | 0.88 | 0.58 |
| Sharpe, gross, best-net half-life | 0.28 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | -0.05 |
| best-net half-life | 0 | 0 |
| style R² | 0.31 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.28 | **0.12** | 0.33 | -0.02 | 0.26 |
| unsmoothed (h0) | 0.28 | 0.12 | 0.33 | -0.02 | 0.26 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.15 | 0.18 | -0.01 | 0.02 | -0.00 | 0.47 | -0.01 | 0.23 | 0.04 | -0.24 | -0.29 | -0.26 | -0.21 | 0.30 | 0.31 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.03 | 0.28 | -0.07% | 0.65% | 5.1% |
| 2 | -0.10 | 0.16 | -0.29% | 0.50% | 4.0% |
| 5 | -0.15 | 0.09 | -0.44% | 0.44% | 3.5% |
| 10 | -0.17 | 0.05 | -0.52% | 0.41% | 3.2% |
| 20 | -0.22 | -0.00 | -0.62% | 0.37% | 2.9% |
| 40 | -0.29 | -0.07 | -0.78% | 0.33% | 2.6% |
| 60 | -0.35 | -0.13 | -0.89% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.18 | 0.18 | 0.19 | 0.20 | 0.20 | 0.20 | 0.20 | 0.18 | 0.14 | 0.18 | 0.19 | 0.20 | 0.21 | 0.23 | 0.23 | 0.23 | 0.26 | 0.24 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.20 | 1.11 | 0.76 | 1.11 | 0.76 | 1.11 | 0.76 |
| 2013 | -0.31 | -0.32 | -0.73 | -0.32 | -0.73 | -0.32 | -0.73 |
| 2014 | 0.22 | -0.10 | -0.49 | -0.10 | -0.49 | -0.10 | -0.49 |
| 2015 | -0.34 | 0.64 | 0.34 | 0.64 | 0.34 | 0.64 | 0.34 |
| 2016 | 0.20 | -0.84 | -1.14 | -0.84 | -1.14 | -0.84 | -1.14 |
| 2017 | 0.38 | 1.03 | 0.72 | 1.03 | 0.72 | 1.03 | 0.72 |
| 2018 | 0.31 | -1.08 | -1.42 | -1.08 | -1.42 | -1.08 | -1.42 |
| 2019 | -0.40 | 1.67 | 1.37 | 1.67 | 1.37 | 1.67 | 1.37 |
| 2020 | -0.19 | 0.55 | 0.33 | 0.55 | 0.33 | 0.55 | 0.33 |
| 2021 | 2.16 | -0.20 | -0.48 | -0.20 | -0.48 | -0.20 | -0.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.28

- Top 1% of name-days: -293% of the gross P&L (36% of the absolute contributions); top 10 names: 120%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.80% against 0.82%).
- Against the market: long side -0.79% a year (Sharpe -0.35), short side 1.61% (Sharpe 0.51; positive = its names lagged the market); long share -95%. Raw: long 7.08%, short -6.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 0.40% | 0.23 | 0.33 |
| mid | -26% | -0.22% | -0.12 | 0.32 |
| high | 77% | 0.64% | 0.39 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCG@2004-01-02 | PCG | 0.162% | 19.8% | 2517 |
| MARA@2014-07-28 | MARA | 0.141% | 17.2% | 251 |
| ARIA@2004-01-02 |  | 0.122% | 14.9% | 1257 |
| TSLA@2010-06-29 | TSLA | 0.117% | 14.3% | 2517 |
| TGTX@2013-05-30 | TGTX | 0.117% | 14.2% | 1579 |
| LSCC@2004-01-02 | LSCC | 0.114% | 13.9% | 1933 |
| ENPH@2012-03-30 | ENPH | 0.113% | 13.8% | 989 |
| EXXI@2007-08-01 | EXXI | 0.108% | 13.1% | 733 |
| AMRS@2010-09-28 | AMRS | -0.107% | -13.0% | 296 |
| AM@2014-11-05 | AM | 0.098% | 11.9% | 589 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.01185 | 72.9% | 0.8629% | 10.5% |  |
| 2018-10-31 | OMI@2004-01-02 | OMI | -0.01390 | -44.4% | 0.6167% | 7.5% |  |
| 2014-02-11 | BLOX@2012-04-20 | BLOX | 0.01216 | -48.1% | -0.5852% | -7.1% |  |
| 2021-11-09 | AMRS@2010-09-28 | AMRS | 0.01440 | -38.7% | -0.5569% | -6.8% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | -0.01010 | -52.4% | 0.5289% | 6.5% |  |
| 2021-04-29 | CARA@2014-01-31 | CARA | 0.01145 | -45.4% | -0.5203% | -6.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00431 | 114.4% | -0.4928% | -6.0% |  |
| 2018-11-16 | PCG@2004-01-02 | PCG | -0.01129 | 37.5% | -0.4237% | -5.2% |  |
| 2018-12-20 | SPPI@2004-01-02 | SPPI | 0.01078 | -38.8% | -0.4182% | -5.1% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | -0.00757 | -51.4% | 0.3889% | 4.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.15 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **68,161**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
