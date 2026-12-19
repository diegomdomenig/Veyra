# r2_fc32_cash_confirmation__fill

The main, and from a newer release until its 10-Q 0.5 x clip(eps_sue, +-3) / 3 of that release (the main's expected score before c is known), held at most 60 sessions from the release; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.24 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.46 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -137% / 12% / 19% |
| rank IC (1 session ahead), mean | 0.0057 |
| IC information ratio, annualised | 2.33 |
| IC t-stat (Newey-West, 10 lags) | 6.94 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 3% |
| event IC (scored names only), mean / t-stat | 0.0072 / 7.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.41 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | -0.34% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / -0.11% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.34 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.44 | 0.34 |
| residual Sharpe after momentum and reversal | 0.24 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.38 |
| rank IC x 100 | 0.57 | 0.67 |
| IC t-stat | 6.94 | 6.78 |
| P&L t-stat, gross, unsmoothed | 1.41 | 1.03 |
| Sharpe, gross, best-net half-life | 0.12 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | -0.16 |
| best-net half-life | 60 | 0 |
| style R² | 0.52 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.44 | **0.24** | 0.28 | 0.00 | 0.49 |
| unsmoothed (h0) | 0.44 | 0.24 | 0.28 | 0.00 | 0.49 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.19 | -0.03 | 0.03 | -0.01 | -0.07 | 0.61 | -0.02 | 0.20 | 0.21 | -0.22 | -0.26 | 0.03 | -0.13 | 0.32 | 0.52 | -0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.44 | -0.33% | 0.87% | 6.9% |
| 2 | -0.30 | 0.18 | -0.54% | 0.61% | 4.8% |
| 5 | -0.34 | 0.08 | -0.61% | 0.50% | 4.0% |
| 10 | -0.32 | 0.06 | -0.58% | 0.44% | 3.5% |
| 20 | -0.25 | 0.09 | -0.46% | 0.38% | 3.0% |
| 40 | -0.20 | 0.12 | -0.37% | 0.34% | 2.7% |
| 60 | -0.18 | 0.12 | -0.34% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.57 | 0.50 | 0.48 | 0.47 | 0.45 | 0.44 | 0.44 | 0.43 | 0.42 | 0.39 | 0.40 | 0.40 | 0.40 | 0.38 | 0.37 | 0.36 | 0.37 | 0.36 | 0.34 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.58 | 1.56 | 0.51 | 1.56 | 0.51 | 1.16 | 0.80 |
| 2013 | 0.48 | 0.33 | -0.78 | 0.33 | -0.78 | -0.79 | -1.26 |
| 2014 | 0.68 | 1.04 | -0.06 | 1.04 | -0.06 | 0.88 | 0.35 |
| 2015 | 1.33 | 2.04 | 1.43 | 2.04 | 1.43 | 1.30 | 1.00 |
| 2016 | 0.55 | -0.16 | -0.86 | -0.16 | -0.86 | -1.02 | -1.32 |
| 2017 | 1.20 | 2.22 | 1.46 | 2.22 | 1.46 | 0.23 | -0.10 |
| 2018 | 0.27 | 0.11 | -0.74 | 0.11 | -0.74 | -0.03 | -0.39 |
| 2019 | -0.30 | -1.79 | -2.56 | -1.79 | -2.56 | -2.03 | -2.40 |
| 2020 | 0.02 | -1.12 | -1.45 | -1.12 | -1.45 | -0.57 | -0.78 |
| 2021 | 0.92 | 2.49 | 1.89 | 2.49 | 1.89 | 2.14 | 1.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.44

- Top 1% of name-days: -137% of the gross P&L (12% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.80% against 0.79%).
- Against the market: long side 0.98% a year (Sharpe 0.83), short side -0.20% (Sharpe -0.18; positive = its names lagged the market); long share 126%. Raw: long 8.85%, short -8.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.30% | 0.36 | 0.29 |
| mid | 5% | 0.04% | 0.05 | 0.32 |
| high | 57% | 0.45% | 0.46 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | 0.045% | 5.7% | 2456 |
| NVAX@2004-01-02 | NVAX | -0.045% | -5.7% | 893 |
| FSLR@2006-11-17 | FSLR | 0.044% | 5.7% | 2297 |
| ABFS@2004-01-02 | ARCB | 0.039% | 5.0% | 2389 |
| W@2014-10-02 | W | -0.035% | -4.5% | 1204 |
| UNFI@2004-01-02 | UNFI | 0.035% | 4.5% | 1019 |
| WTW@2004-01-02 | WW | 0.033% | 4.1% | 2124 |
| OSTK@2004-01-02 | OSTK | 0.032% | 4.1% | 1668 |
| ATW@2004-01-02 |  | -0.031% | -4.0% | 1259 |
| EDMC@2009-10-02 | EDMC | 0.031% | 3.9% | 125 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00052 | 295.4% | -0.1543% | -2.0% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00272 | 55.4% | 0.1504% | 1.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00076 | 193.5% | 0.1462% | 1.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00097 | 151.2% | -0.1461% | -1.9% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00154 | 92.5% | 0.1427% | 1.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00119 | 112.2% | -0.1331% | -1.7% |  |
| 2012-07-10 | QSC@2004-01-02 | QCOR | 0.00589 | -21.8% | -0.1285% | -1.6% |  |
| 2012-04-18 | GNW@2004-05-25 | GNW | 0.00472 | -23.8% | -0.1122% | -1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00049 | 230.9% | 0.1120% | 1.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00104 | 108.0% | -0.1118% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.48 | 0.47 | 0.80 |

## Trials

Trials in this window, every evaluation counted: **78,241**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
