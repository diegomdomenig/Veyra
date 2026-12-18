# r2_in1_buy_scaled__dv

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; size ln(1 + value / mean dollar volume of the 63 sessions before), decayed over 40 sessions (variant b).

Family IN, catalogue idea IN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.14** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.26 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.32 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 869% / 20% / 156% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.61 |
| IC t-stat (Newey-West, 10 lags) | 2.06 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | 0.0017 / 0.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.41 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.61 |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.74 |
| annual return, net of 5 bps | -0.65% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.09% / -0.00% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.14 | 0.32 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.14 | 0.32 |
| residual Sharpe after momentum and reversal | 0.26 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.32 | 0.42 |
| rank IC x 100 | 0.27 | 0.01 |
| IC t-stat | 2.06 | 0.10 |
| P&L t-stat, gross, unsmoothed | 0.41 | 0.98 |
| Sharpe, gross, best-net half-life | -0.04 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.46 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.14 | **0.26** | -0.16 | 0.04 | 0.19 |
| unsmoothed (h0) | 0.14 | 0.26 | -0.16 | 0.04 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.18 | -0.21 | -0.11 | 0.07 | -0.06 | -0.51 | -0.08 | -0.31 | -0.09 | 0.36 | 0.38 | 0.31 | 0.40 | -0.24 | 0.46 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.61 | 0.14 | -1.02% | 1.01% | 8.0% |
| 2 | -0.58 | 0.01 | -0.98% | 0.75% | 6.0% |
| 5 | -0.53 | -0.01 | -0.89% | 0.63% | 5.0% |
| 10 | -0.48 | -0.02 | -0.81% | 0.53% | 4.2% |
| 20 | -0.44 | -0.04 | -0.75% | 0.44% | 3.5% |
| 40 | -0.38 | -0.03 | -0.66% | 0.36% | 2.9% |
| 60 | -0.37 | -0.04 | -0.65% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.27 | 0.26 | 0.27 | 0.26 | 0.25 | 0.25 | 0.25 | 0.26 | 0.24 | 0.28 | 0.26 | 0.27 | 0.26 | 0.26 | 0.22 | 0.24 | 0.22 | 0.22 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | -0.34 | -1.21 | -0.34 | -1.21 | 0.02 | -0.39 |
| 2013 | 0.65 | 1.22 | 0.31 | 1.22 | 0.31 | 1.14 | 0.69 |
| 2014 | 0.27 | -1.08 | -1.96 | -1.08 | -1.96 | -1.48 | -1.93 |
| 2015 | -0.13 | -1.42 | -2.13 | -1.42 | -2.13 | -0.71 | -1.01 |
| 2016 | -0.51 | 1.45 | 0.76 | 1.45 | 0.76 | 1.77 | 1.41 |
| 2017 | 0.50 | -0.03 | -0.88 | -0.03 | -0.88 | 0.29 | -0.13 |
| 2018 | 0.49 | 0.46 | -0.39 | 0.46 | -0.39 | -0.74 | -1.11 |
| 2019 | 1.03 | 1.22 | 0.49 | 1.22 | 0.49 | 1.49 | 1.21 |
| 2020 | 0.39 | -0.83 | -1.41 | -0.83 | -1.41 | -1.11 | -1.35 |
| 2021 | -0.01 | 0.98 | 0.26 | 0.98 | 0.26 | -0.49 | -0.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.14

- Top 1% of name-days: 869% of the gross P&L (20% of the absolute contributions); top 10 names: 156%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.51% against 0.24%).
- Against the market: long side 0.21% a year (Sharpe 0.09), short side 0.02% (Sharpe 0.01; positive = its names lagged the market); long share 93%. Raw: long 8.09%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 205% | 0.49% | 0.48 | 0.35 |
| mid | -34% | -0.08% | -0.08 | 0.33 |
| high | -71% | -0.17% | -0.21 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | 0.084% | 35.0% | 2517 |
| ASPS@2009-08-10 | ASPS | 0.070% | 29.2% | 2223 |
| AXK@2004-01-02 | AXDX | 0.067% | 27.9% | 1302 |
| AAVL@2014-07-31 | ADVM | -0.058% | -24.1% | 650 |
| WD@2010-12-15 | WD | 0.058% | 24.0% | 1616 |
| KMRT@2004-01-02 | SHLD | 0.055% | 22.9% | 1490 |
| KOD@2018-10-04 | KOD | 0.050% | 21.0% | 504 |
| ARVN@2018-09-27 | ARVN | 0.050% | 20.7% | 525 |
| SM@2004-01-02 | SM | -0.049% | -20.4% | 2307 |
| SN@2011-12-14 | SN | 0.048% | 20.1% | 1116 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00261 | 199.7% | 0.5220% | 21.8% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00356 | 95.1% | 0.3385% | 14.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00382 | -81.2% | -0.3103% | -12.9% | yes |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00479 | -62.3% | -0.2987% | -12.5% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00426 | -64.0% | -0.2727% | -11.4% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.00348 | 62.1% | 0.2159% | 9.0% |  |
| 2021-10-28 | LC@2014-12-11 | LC | 0.00646 | 33.0% | 0.2136% | 8.9% |  |
| 2019-05-09 | STMP@2004-01-02 | STMP | 0.00342 | -55.8% | -0.1908% | -8.0% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | 0.00482 | 38.4% | 0.1852% | 7.7% |  |
| 2013-05-02 | AVEO@2010-03-12 | AVEO | 0.00366 | -49.6% | -0.1817% | -7.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.29 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **13,316**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
