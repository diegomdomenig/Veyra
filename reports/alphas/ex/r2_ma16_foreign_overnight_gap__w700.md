# r2_ma16_foreign_overnight_gap__w700

Foreign overnight gap: the move a stock's within-industry exposures to market-purged country ETF returns imply from today's overnight country-ETF moves (the foreign sessions), the part not in its own open: main with exposures fitted over 700 sessions (the catalogue's three-year form, capped by the look-back rule).

Family MA, catalogue idea MA16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.40 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.37 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 71% / 11% / 20% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.37 |
| IC t-stat (Newey-West, 10 lags) | 1.16 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 1.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -10.23 |
| Sharpe, net, traded one session later | -1.07 |
| Sharpe, net of the cost model ($100M) | -2.67 |
| annual return, net of 5 bps | -1.90% |
| daily turnover | 14.0% |
| cost-model cost a year | 4.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / -0.46% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 81% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.44 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.41 | 0.44 |
| residual Sharpe after momentum and reversal | 0.40 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.43 |
| rank IC x 100 | 0.10 | 0.14 |
| IC t-stat | 1.16 | 1.20 |
| P&L t-stat, gross, unsmoothed | 1.33 | 1.49 |
| Sharpe, gross, best-net half-life | 0.07 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.13 | -0.58 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.41 | **0.40** | -0.00 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.41 | 0.40 | -0.00 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.16 | 0.13 | 0.01 | -0.01 | 0.05 | 0.24 | 0.09 | 0.13 | 0.05 | -0.12 | -0.19 | -0.20 | -0.19 | 0.13 | 0.13 | -1.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.23 | 0.41 | -15.52% | 15.87% | 125.9% |
| 2 | -6.34 | 0.37 | -9.70% | 10.00% | 79.4% |
| 5 | -4.25 | 0.32 | -6.45% | 6.68% | 53.0% |
| 10 | -3.11 | 0.15 | -4.70% | 4.68% | 37.1% |
| 20 | -2.15 | 0.08 | -3.33% | 3.21% | 25.5% |
| 40 | -1.41 | 0.09 | -2.30% | 2.19% | 17.4% |
| 60 | -1.13 | 0.07 | -1.90% | 1.77% | 14.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.19 | 0.05 | 0.02 | -0.02 | 0.05 | 0.02 | 0.12 | 0.00 | 0.14 | 0.04 | 0.00 | 0.02 | -0.14 | 0.01 | 0.10 | 0.05 | -0.07 | 0.07 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 0.92 | -13.80 | 0.92 | -13.80 | 0.04 | -1.91 |
| 2013 | 0.00 | 0.92 | -16.26 | 0.92 | -16.26 | -0.10 | -2.29 |
| 2014 | -0.31 | -1.25 | -15.57 | -1.25 | -15.57 | -1.37 | -3.22 |
| 2015 | -0.12 | -0.33 | -10.85 | -0.33 | -10.85 | -0.40 | -1.71 |
| 2016 | 0.06 | 0.31 | -9.04 | 0.31 | -9.04 | -1.16 | -2.95 |
| 2017 | 0.13 | 0.19 | -12.69 | 0.19 | -12.69 | -1.87 | -3.31 |
| 2018 | 0.46 | 1.62 | -11.32 | 1.62 | -11.32 | 1.20 | -0.01 |
| 2019 | 0.73 | 1.68 | -8.89 | 1.68 | -8.89 | -0.96 | -2.14 |
| 2020 | 0.13 | 0.76 | -6.33 | 0.76 | -6.33 | 1.65 | 1.03 |
| 2021 | -0.31 | -0.51 | -8.59 | -0.51 | -8.59 | 0.93 | 0.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.41

- Top 1% of name-days: 71% of the gross P&L (11% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.55% against 0.60%).
- Against the market: long side 0.87% a year (Sharpe 0.72), short side -0.27% (Sharpe -0.21; positive = its names lagged the market); long share 145%. Raw: long 8.75%, short -8.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -17% | -0.10% | -0.13 | 0.30 |
| mid | 67% | 0.40% | 0.50 | 0.32 |
| high | 51% | 0.30% | 0.35 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLNE@2007-05-25 | CLNE | 0.035% | 5.8% | 1136 |
| IIVI@2004-01-02 | IIVI | 0.031% | 5.2% | 2517 |
| TCBI@2004-01-02 | TCBI | 0.029% | 4.9% | 2517 |
| SEE@2004-01-02 | SEE | 0.028% | 4.7% | 2517 |
| KORS@2011-12-15 | CPRI | 0.028% | 4.6% | 1740 |
| WPXw@2011-12-12 |  | -0.028% | -4.6% | 1513 |
| AIR@2004-01-02 | AIR | -0.026% | -4.4% | 2517 |
| URBN@2004-01-02 | URBN | -0.026% | -4.4% | 2517 |
| STL@2004-01-02 | STL | 0.025% | 4.2% | 1595 |
| BWA@2004-01-02 | BWA | 0.025% | 4.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00114 | 171.6% | 0.1955% | 3.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00147 | 92.7% | -0.1364% | -2.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00109 | 121.7% | -0.1331% | -2.2% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00148 | -64.1% | 0.0948% | 1.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00072 | 130.4% | -0.0942% | -1.6% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.00136 | -61.3% | 0.0831% | 1.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00067 | 120.1% | -0.0804% | -1.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00083 | 95.2% | 0.0787% | 1.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00063 | 124.5% | 0.0785% | 1.3% |  |
| 2018-12-24 | MB@2015-06-19 | MB | -0.00118 | 65.0% | -0.0769% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.12 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **33,168**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
