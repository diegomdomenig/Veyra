# r2_fq49_owner_earnings_yield__xval_nosbc_ind

__xval_nosbc with the owner earnings, EBIT and E/P yields demeaned within industry (ind()).

Family FU-Q, catalogue idea FQ49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.70 / 0.70 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.58 / 0.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -30% / 12% / -25% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 1.12 |
| IC t-stat (Newey-West, 10 lags) | 3.19 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 3.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.41 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | 0.26% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / 0.40% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 69% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.45 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.49 | 0.45 |
| residual Sharpe after momentum and reversal | 0.70 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.55 |
| rank IC x 100 | 0.34 | 0.44 |
| IC t-stat | 3.19 | 3.63 |
| P&L t-stat, gross, unsmoothed | 1.41 | 1.29 |
| Sharpe, gross, best-net half-life | 0.49 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.14 |
| best-net half-life | 0 | 0 |
| style R² | 0.54 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.49 | **0.70** | -0.19 | -0.00 | 0.16 |
| unsmoothed (h0) | 0.49 | 0.70 | -0.19 | -0.00 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.00 | -0.35 | 0.00 | 0.05 | -0.12 | -0.40 | -0.01 | -0.49 | 0.14 | 0.32 | 0.32 | 0.56 | 0.38 | -0.28 | 0.54 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.12 | 0.49 | 0.26% | 0.57% | 4.5% |
| 2 | 0.06 | 0.35 | 0.14% | 0.38% | 3.0% |
| 5 | 0.01 | 0.27 | 0.02% | 0.34% | 2.7% |
| 10 | -0.03 | 0.23 | -0.06% | 0.31% | 2.5% |
| 20 | -0.06 | 0.19 | -0.13% | 0.30% | 2.4% |
| 40 | -0.11 | 0.13 | -0.24% | 0.28% | 2.3% |
| 60 | -0.12 | 0.12 | -0.26% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.29 | 0.26 | 0.24 | 0.23 | 0.22 | 0.21 | 0.20 | 0.19 | 0.18 | 0.19 | 0.19 | 0.18 | 0.19 | 0.19 | 0.19 | 0.18 | 0.18 | 0.17 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 0.45 | -0.19 | 0.45 | -0.19 | 0.45 | -0.19 |
| 2013 | 0.77 | 2.80 | 2.17 | 2.80 | 2.17 | 2.80 | 2.17 |
| 2014 | 1.01 | 0.86 | 0.37 | 0.86 | 0.37 | 0.86 | 0.37 |
| 2015 | 0.13 | 0.04 | -0.33 | 0.04 | -0.33 | 0.04 | -0.33 |
| 2016 | 0.87 | 2.90 | 2.52 | 2.90 | 2.52 | 2.90 | 2.52 |
| 2017 | 0.24 | -1.03 | -1.49 | -1.03 | -1.49 | -1.03 | -1.49 |
| 2018 | 0.46 | 0.76 | 0.33 | 0.76 | 0.33 | 0.76 | 0.33 |
| 2019 | -0.69 | -1.95 | -2.37 | -1.95 | -2.37 | -1.95 | -2.37 |
| 2020 | -0.77 | -1.38 | -1.65 | -1.38 | -1.65 | -1.38 | -1.65 |
| 2021 | 1.14 | 2.56 | 2.29 | 2.56 | 2.29 | 2.56 | 2.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.49

- Top 1% of name-days: -30% of the gross P&L (12% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.25% against 1.08%).
- Against the market: long side 0.68% a year (Sharpe 0.45), short side 0.40% (Sharpe 0.26; positive = its names lagged the market); long share 63%. Raw: long 8.56%, short -7.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.44% | 0.39 | 0.36 |
| mid | 13% | 0.14% | 0.12 | 0.32 |
| high | 46% | 0.50% | 0.59 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.058% | -5.4% | 2327 |
| BOOT@2014-10-30 | BOOT | -0.051% | -4.7% | 1471 |
| SGMS@2004-01-02 | SGMS | 0.047% | 4.4% | 2100 |
| MNK@2013-07-01 | MNK | -0.046% | -4.3% | 1302 |
| AMD@2004-01-02 | AMD | -0.041% | -3.8% | 1532 |
| SGY@2004-01-02 | SGY | -0.041% | -3.8% | 988 |
| BCEI@2011-12-15 | BCEI | -0.040% | -3.7% | 926 |
| BBG@2004-12-10 | HPR | -0.040% | -3.7% | 1364 |
| ITCI@2014-01-31 | ITCI | -0.039% | -3.6% | 1595 |
| MTDR@2012-02-02 | MTDR | 0.039% | 3.6% | 1992 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00104 | 230.9% | -0.2403% | -2.2% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00159 | 124.5% | -0.1981% | -1.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00096 | 199.7% | -0.1909% | -1.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00092 | 193.5% | -0.1775% | -1.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00102 | 171.6% | -0.1756% | -1.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00147 | 112.4% | -0.1656% | -1.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00184 | 87.7% | 0.1618% | 1.5% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00188 | 75.0% | 0.1413% | 1.3% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00167 | 83.0% | 0.1388% | 1.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00081 | 168.1% | -0.1361% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.45 | 0.27 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **59,964**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
