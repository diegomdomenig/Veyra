# r2_an34_pt_against_price__ug_h63

As ug, DECAY over 63 sessions.

Family AN, catalogue idea AN34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.47 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.61 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 92% / 42% / -19% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.05 |
| IC t-stat (Newey-West, 10 lags) | -0.15 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0034 / 1.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.95 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | 0.48% |
| daily turnover | 5.3% |
| cost-model cost a year | 2.24% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.04% / 0.31% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.42 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.55 | 0.42 |
| residual Sharpe after momentum and reversal | 0.47 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.46 |
| rank IC x 100 | -0.03 | -0.18 |
| IC t-stat | -0.15 | -1.04 |
| P&L t-stat, gross, unsmoothed | 1.95 | 1.48 |
| Sharpe, gross, best-net half-life | 0.48 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.11 |
| best-net half-life | 2 | 2 |
| style R² | 0.06 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.55 | **0.47** | 0.10 | 0.03 | 0.03 |
| unsmoothed (h0) | 0.55 | 0.47 | 0.10 | 0.03 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.08 | 0.10 | -0.01 | 0.04 | -0.04 | 0.15 | -0.09 | 0.11 | -0.03 | -0.13 | -0.10 | -0.04 | -0.09 | 0.09 | 0.06 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.16 | 0.55 | 0.43% | 0.90% | 7.1% |
| 2 | 0.17 | 0.48 | 0.48% | 0.67% | 5.3% |
| 5 | -0.09 | 0.18 | -0.25% | 0.56% | 4.4% |
| 10 | -0.22 | 0.04 | -0.61% | 0.50% | 4.0% |
| 20 | -0.29 | -0.04 | -0.77% | 0.44% | 3.5% |
| 40 | -0.25 | -0.01 | -0.62% | 0.38% | 3.0% |
| 60 | -0.14 | 0.10 | -0.34% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | 0.08 | 0.10 | 0.08 | 0.14 | 0.10 | 0.05 | 0.03 | -0.05 | -0.04 | -0.02 | 0.02 | -0.02 | -0.04 | -0.05 | -0.01 | 0.00 | 0.00 | -0.02 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | -0.52 | -1.29 | -0.52 | -1.29 | -0.61 | -1.03 |
| 2013 | -0.62 | -0.91 | -1.38 | -0.91 | -1.38 | -1.23 | -1.64 |
| 2014 | 0.63 | 1.63 | 1.30 | 1.63 | 1.30 | 1.35 | 1.07 |
| 2015 | -0.09 | 0.37 | -0.01 | 0.37 | -0.01 | 0.24 | -0.06 |
| 2016 | -0.41 | 0.53 | 0.13 | 0.53 | 0.13 | 0.69 | 0.43 |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | 0.92 | 2.27 | 1.80 | 2.27 | 1.80 | 2.82 | 2.44 |
| 2019 | 0.30 | -0.88 | -1.25 | -0.88 | -1.25 | -1.00 | -1.32 |
| 2020 | -0.76 | 1.28 | 0.90 | 1.28 | 0.90 | 1.03 | 0.70 |
| 2021 | -0.12 | 1.22 | 0.84 | 1.22 | 0.84 | 1.24 | 0.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.55

- Top 1% of name-days: 92% of the gross P&L (42% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.59% against 1.52%).
- Against the market: long side 1.12% a year (Sharpe 0.45), short side 0.41% (Sharpe 0.17; positive = its names lagged the market); long share 73%. Raw: long 8.05%, short -6.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.57% | 0.40 | 0.16 |
| mid | 29% | 0.43% | 0.24 | 0.23 |
| high | 34% | 0.52% | 0.26 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FB@2012-05-18 | FB | 0.194% | 12.7% | 1683 |
| ACHN@2006-10-26 |  | 0.159% | 10.4% | 810 |
| GDP@2004-01-02 | GDP | -0.158% | -10.4% | 639 |
| SPWRA@2008-09-30 | SPWR | -0.154% | -10.2% | 1815 |
| AVII@2004-01-02 | SRPT | -0.150% | -9.9% | 1806 |
| CLF@2004-01-02 | CLF | -0.150% | -9.8% | 1704 |
| AERI@2013-10-25 | AERI | -0.145% | -9.5% | 1244 |
| STX@2004-01-02 | STX | 0.123% | 8.1% | 1922 |
| RRC@2004-01-02 | RRC | -0.120% | -7.9% | 1735 |
| OIS@2004-01-02 | OIS | 0.112% | 7.4% | 1480 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.02191 | 50.0% | -1.0962% | -7.2% |  |
| 2016-09-01 | GCO@2004-01-02 | GCO | -0.02874 | -32.8% | 0.9435% | 6.2% |  |
| 2014-09-17 | AUXL@2004-07-23 | AUXL | 0.01978 | 44.9% | 0.8878% | 5.8% |  |
| 2019-02-22 | DPLO@2014-10-10 | DPLO | 0.01521 | -56.4% | -0.8577% | -5.6% |  |
| 2016-11-01 | VRX@2004-01-02 | VRX | 0.02536 | 33.7% | 0.8557% | 5.6% |  |
| 2015-01-12 | TKMR@2010-11-15 | TKMR | -0.01477 | 57.2% | -0.8446% | -5.6% |  |
| 2014-11-07 | ZONA@2004-01-02 | RPRX | -0.01178 | 56.9% | -0.6704% | -4.4% |  |
| 2014-10-17 | ZONA@2004-01-02 | RPRX | -0.01510 | -40.0% | 0.6033% | 4.0% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.00792 | 74.3% | 0.5886% | 3.9% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | 0.01269 | 45.4% | 0.5757% | 3.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | -0.09 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **92,325**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
