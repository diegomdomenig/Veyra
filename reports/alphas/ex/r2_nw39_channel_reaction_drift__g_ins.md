# r2_nw39_channel_reaction_drift__g_ins

Single group INS (insider trades): +z[k] of a FOC article in the group with |z[k]| >= 0.5, decayed over rows k+1 .. k+10 (variant a; the sign is the drift); sessions with fewer than 10 live names empty.

Family NW, catalogue idea NW39; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.39** |
| Sharpe, gross, unsmoothed | -0.32 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.41 / -0.28 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.43 / -0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 78% / 22% / -3% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.46 |
| IC t-stat (Newey-West, 10 lags) | 0.65 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0082 / 0.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.08 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -1.16 |
| annual return, net of 5 bps | 1.17% |
| daily turnover | 5.2% |
| cost-model cost a year | 8.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.05% / 0.81% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 19% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.06.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.30 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | -0.32 | 0.03 |
| residual Sharpe after momentum and reversal | 0.41 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.26 |
| rank IC x 100 | 0.07 | -0.05 |
| IC t-stat | 0.65 | -0.51 |
| P&L t-stat, gross, unsmoothed | -1.08 | 0.08 |
| Sharpe, gross, best-net half-life | 0.39 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.20 |
| best-net half-life | 2 | 40 |
| style R² | 0.00 | 0.00 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.39 | **0.41** | 0.01 | -0.03 | 0.00 |
| unsmoothed (h0) | -0.32 | -0.28 | -0.01 | -0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.00 | -0.01 | 0.01 | 0.02 | -0.02 | 0.00 | 0.03 | -0.00 | 0.03 | -0.01 | -0.02 | -0.02 | -0.03 | 0.01 | 0.00 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.51 | -0.32 | -1.69% | 0.61% | 4.8% |
| 2 | 0.25 | 0.39 | 1.17% | 0.65% | 5.2% |
| 5 | 0.03 | 0.14 | 0.15% | 0.52% | 4.2% |
| 10 | 0.03 | 0.13 | 0.13% | 0.44% | 3.5% |
| 20 | -0.14 | -0.06 | -0.78% | 0.36% | 2.8% |
| 40 | 0.21 | 0.30 | 1.00% | 0.32% | 2.6% |
| 60 | 0.00 | 0.08 | 0.03% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | -0.06 | 0.06 | -0.03 | 0.06 | 0.07 | 0.07 | 0.14 | -0.18 | 0.05 | 0.04 | 0.08 | 0.06 | 0.09 | 0.06 | -0.06 | -0.02 | 0.01 | -0.07 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.99 | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -1.26 | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 0.26 | 2.70 | 2.47 | 0.83 | 0.49 | 2.70 | 2.47 |
| 2015 | -0.01 | 0.15 | -0.04 | -0.88 | -1.05 | 0.15 | -0.04 |
| 2016 | 0.10 | -1.02 | -1.22 | -1.85 | -2.08 | -1.02 | -1.22 |
| 2017 | 0.43 | 0.37 | 0.30 | n/a | n/a | 0.37 | 0.30 |
| 2018 | -0.19 | 0.30 | 0.11 | 0.29 | 0.04 | 0.30 | 0.11 |
| 2019 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2020 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2021 | -0.07 | 0.79 | 0.53 | 0.49 | 0.07 | 0.79 | 0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.39

- Top 1% of name-days: 78% of the gross P&L (22% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 2.02% against 1.86%).
- Against the market: long side 1.05% a year (Sharpe 0.23), short side 0.81% (Sharpe 0.20; positive = its names lagged the market); long share 57%. Raw: long 2.75%, short -0.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | 1.17% | 0.50 | 0.03 |
| mid | 77% | 1.43% | 0.42 | 0.06 |
| high | -40% | -0.74% | -0.24 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | VRX | -0.678% | -36.4% | 130 |
| WFR@2004-01-02 | SUNE | 0.537% | 28.8% | 16 |
| OREX@2007-04-26 | OREX | 0.493% | 26.5% | 11 |
| CRK@2004-01-02 | CRK | 0.474% | 25.4% | 35 |
| BAS@2005-12-09 | BAS | -0.461% | -24.8% | 22 |
| FMC@2004-01-02 | FMC | -0.426% | -22.9% | 49 |
| BCEI@2011-12-15 | BCEI | -0.372% | -20.0% | 18 |
| XONE@2013-02-07 | XONE | 0.368% | 19.7% | 24 |
| FOSL@2004-01-02 | FOSL | 0.358% | 19.2% | 12 |
| FEYE@2013-09-20 | MNDT | -0.352% | -18.9% | 170 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-03-15 | VRX@2004-01-02 | VRX | 0.07155 | -51.5% | -3.6822% | -19.8% |  |
| 2014-10-02 | ARIA@2004-01-02 | ARIA | 0.33435 | 10.8% | 3.6094% | 19.4% |  |
| 2014-12-17 | BCEI@2011-12-15 | BCEI | -0.20324 | 17.5% | -3.5517% | -19.1% |  |
| 2014-09-30 | ARIA@2004-01-02 | ARIA | 0.41983 | -6.6% | -2.7601% | -14.8% |  |
| 2014-09-26 | ARIA@2004-01-02 | ARIA | 0.42390 | 5.6% | 2.3594% | 12.7% |  |
| 2014-12-17 | CRK@2004-01-02 | CRK | 0.09960 | 23.6% | 2.3551% | 12.7% |  |
| 2015-12-03 | INSY@2013-05-02 | INSY | -0.11934 | -18.5% | 2.2122% | 11.9% |  |
| 2016-05-26 | OVAS@2013-04-30 | OVAS | 0.07349 | -29.1% | -2.1415% | -11.5% |  |
| 2015-11-10 | WFR@2004-01-02 | SUNE | -0.09426 | -22.0% | 2.0763% | 11.2% |  |
| 2014-12-19 | CRK@2004-01-02 | CRK | 0.08669 | 22.5% | 1.9541% | 10.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.32

- Top 1% of name-days: 84% of the gross P&L (13% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe -0.28 (return a year -0.89% against -1.07%).
- Against the market: long side -0.52% a year (Sharpe -0.17), short side -0.55% (Sharpe -0.22; positive = its names lagged the market); long share 49%. Raw: long 0.53%, short -1.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | -0.62% | -0.37 | 0.01 |
| mid | -40% | 0.43% | 0.23 | 0.02 |
| high | 82% | -0.88% | -0.35 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | VRX | -0.622% | 58.4% | 38 |
| WFR@2004-01-02 | SUNE | 0.309% | -29.0% | 6 |
| FTK@2005-07-27 | FTK | 0.286% | -26.9% | 19 |
| U@2020-09-18 | U | 0.211% | -19.8% | 20 |
| TUES@2004-01-02 | TUES | -0.207% | 19.4% | 10 |
| VIR@2019-10-11 | VIR | 0.189% | -17.8% | 10 |
| WING@2015-06-12 | WING | -0.178% | 16.7% | 9 |
| OVAS@2013-04-30 | OVAS | -0.176% | 16.6% | 12 |
| ADT@2012-10-01 | ADT | 0.172% | -16.2% | 5 |
| FB@2012-05-18 | FB | -0.171% | 16.0% | 73 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-03-15 | VRX@2004-01-02 | VRX | 0.08548 | -51.5% | -4.3992% | 41.3% |  |
| 2016-03-21 | AVII@2004-01-02 | SRPT | 0.09665 | 20.6% | 1.9921% | -18.7% |  |
| 2014-12-18 | CRK@2004-01-02 | CRK | 0.14134 | -13.9% | -1.9602% | 18.4% |  |
| 2015-11-10 | WFR@2004-01-02 | SUNE | -0.08262 | -22.0% | 1.8199% | -17.1% |  |
| 2016-05-26 | OVAS@2013-04-30 | OVAS | 0.05845 | -29.1% | -1.7033% | 16.0% |  |
| 2021-10-01 | VIR@2019-10-11 | VIR | -0.07905 | -21.1% | 1.6656% | -15.7% |  |
| 2018-01-29 | VMW@2007-08-14 | VMW | 0.09933 | -16.6% | -1.6522% | 15.5% |  |
| 2015-12-16 | PAH@2014-01-23 | PAH | -0.07709 | 20.9% | -1.6141% | 15.2% |  |
| 2014-12-04 | CRK@2004-01-02 | CRK | -0.13278 | -10.6% | 1.4078% | -13.2% |  |
| 2016-03-02 | MACK@2012-03-29 | MACK | 0.27650 | 4.6% | 1.2723% | -12.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.07 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **76,386**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
