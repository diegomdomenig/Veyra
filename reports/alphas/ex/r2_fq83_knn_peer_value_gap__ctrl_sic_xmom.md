# r2_fq83_knn_peer_value_gap__ctrl_sic_xmom

Control: __ctrl_sic at equal 12-1 momentum (rank residual).

Family FU-Q, catalogue idea FQ83; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.20** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.35 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.20 / 0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 40% / 12% / -111% |
| rank IC (1 session ahead), mean | -0.0024 |
| IC information ratio, annualised | -0.53 |
| IC t-stat (Newey-West, 10 lags) | -1.43 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0024 / -1.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.55 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | -0.30% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.17% / -0.82% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 51% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | 0.21 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.20 | 0.21 |
| residual Sharpe after momentum and reversal | 0.35 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.20 | 0.19 |
| rank IC x 100 | -0.24 | -0.37 |
| IC t-stat | -1.43 | -1.86 |
| P&L t-stat, gross, unsmoothed | 0.55 | 0.63 |
| Sharpe, gross, best-net half-life | 0.11 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.02 |
| best-net half-life | 2 | 0 |
| style R² | 0.62 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.20 | **0.35** | -0.29 | 0.05 | 0.20 |
| unsmoothed (h0) | 0.20 | 0.35 | -0.29 | 0.05 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.00 | -0.41 | -0.08 | 0.11 | -0.12 | -0.45 | -0.02 | -0.52 | 0.07 | 0.38 | 0.39 | 0.52 | 0.42 | -0.36 | 0.62 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.20 | -0.31% | 0.66% | 5.3% |
| 2 | -0.10 | 0.11 | -0.30% | 0.39% | 3.1% |
| 5 | -0.15 | 0.04 | -0.45% | 0.33% | 2.6% |
| 10 | -0.20 | -0.01 | -0.59% | 0.30% | 2.4% |
| 20 | -0.24 | -0.05 | -0.70% | 0.29% | 2.3% |
| 40 | -0.25 | -0.07 | -0.74% | 0.28% | 2.2% |
| 60 | -0.26 | -0.07 | -0.74% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.24 | -0.26 | -0.26 | -0.28 | -0.29 | -0.29 | -0.30 | -0.31 | -0.32 | -0.32 | -0.32 | -0.34 | -0.35 | -0.36 | -0.36 | -0.36 | -0.37 | -0.38 | -0.38 | -0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 1.43 | 0.90 | 1.43 | 0.90 | 1.31 | 0.94 |
| 2013 | 0.46 | 1.12 | 0.66 | 1.12 | 0.66 | 1.02 | 0.69 |
| 2014 | 0.59 | 1.35 | 0.92 | 1.35 | 0.92 | 1.34 | 1.03 |
| 2015 | -0.29 | 0.37 | -0.05 | 0.37 | -0.05 | 0.22 | -0.07 |
| 2016 | 0.77 | 2.31 | 1.93 | 2.31 | 1.93 | 2.21 | 1.94 |
| 2017 | -0.76 | -1.32 | -1.70 | -1.32 | -1.70 | -1.46 | -1.73 |
| 2018 | -0.94 | -1.10 | -1.43 | -1.10 | -1.43 | -1.27 | -1.50 |
| 2019 | -1.14 | -0.53 | -0.89 | -0.53 | -0.89 | -0.59 | -0.83 |
| 2020 | -1.71 | -1.98 | -2.21 | -1.98 | -2.21 | -2.15 | -2.32 |
| 2021 | 0.40 | 1.85 | 1.68 | 1.85 | 1.68 | 1.84 | 1.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.20

- Top 1% of name-days: 40% of the gross P&L (12% of the absolute contributions); top 10 names: -111%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.59% against 0.60%).
- Against the market: long side 1.30% a year (Sharpe 0.79), short side -0.70% (Sharpe -0.29; positive = its names lagged the market); long share 215%. Raw: long 9.18%, short -8.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 178% | 1.07% | 0.92 | 0.33 |
| mid | -20% | -0.12% | -0.08 | 0.34 |
| high | -58% | -0.35% | -0.25 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.105% | -17.4% | 565 |
| EXAS@2004-01-02 | EXAS | -0.069% | -11.5% | 1882 |
| UBNT@2011-10-14 | UI | -0.069% | -11.5% | 2307 |
| DXCM@2005-04-14 | DXCM | -0.069% | -11.4% | 2479 |
| AAON@2004-01-02 | AAON | -0.061% | -10.1% | 2466 |
| DPZ@2004-07-13 | DPZ | -0.060% | -9.9% | 2477 |
| BOOT@2014-10-30 | BOOT | -0.059% | -9.9% | 1471 |
| MPWR@2004-11-19 | MPWR | -0.059% | -9.8% | 2468 |
| WST@2004-01-02 | WST | -0.058% | -9.7% | 2517 |
| PODD@2007-05-15 | PODD | -0.057% | -9.4% | 2477 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00240 | 172.2% | -0.4127% | -6.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00263 | 151.2% | -0.3972% | -6.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00154 | 170.8% | -0.2624% | -4.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00173 | 130.0% | -0.2246% | -3.7% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00227 | 97.6% | -0.2221% | -3.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00209 | 99.8% | -0.2087% | -3.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00179 | 114.4% | -0.2052% | -3.4% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00244 | -73.9% | 0.1805% | 3.0% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | -0.00294 | -57.2% | 0.1681% | 2.8% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.00275 | 60.8% | -0.1672% | -2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | -0.27 | -0.50 |

## Trials

Trials in this window, every evaluation counted: **81,167**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
