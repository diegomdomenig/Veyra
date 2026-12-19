# r2_pa57_ll_big_small_ind__s_mkt

PA57 (ON-t) on followers in the less liquid half (tier S) only, market + style.

Family PX-A, catalogue idea PA57; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.48 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.50 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 80% / 17% / 7% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.81 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.65 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.41 |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -3.35 |
| annual return, net of 5 bps | -0.98% |
| daily turnover | 15.2% |
| cost-model cost a year | 9.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.99% / 0.20% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 41% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.95.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.41 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.20 | 0.19 |
| residual Sharpe after momentum and reversal | 0.48 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.43 |
| rank IC x 100 | 0.10 | 0.11 |
| IC t-stat | 0.81 | 0.81 |
| P&L t-stat, gross, unsmoothed | 0.65 | 0.62 |
| Sharpe, gross, best-net half-life | 0.49 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 | -0.43 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.49 | **0.48** | 0.09 | -0.06 | 0.06 |
| unsmoothed (h0) | 0.20 | 0.26 | -0.05 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.13 | 0.06 | 0.04 | -0.02 | -0.03 | 0.17 | 0.10 | 0.10 | 0.12 | -0.11 | -0.12 | -0.10 | -0.11 | 0.12 | 0.08 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.72 | 0.20 | -14.24% | 14.49% | 115.0% |
| 2 | -3.61 | 0.11 | -9.37% | 9.41% | 74.7% |
| 5 | -2.55 | -0.00 | -6.63% | 6.37% | 50.5% |
| 10 | -1.88 | -0.01 | -4.83% | 4.57% | 36.3% |
| 20 | -1.35 | 0.05 | -3.37% | 3.25% | 25.8% |
| 40 | -0.62 | 0.43 | -1.50% | 2.29% | 18.2% |
| 60 | -0.41 | 0.49 | -0.98% | 1.91% | 15.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | -0.07 | 0.05 | 0.12 | -0.09 | -0.05 | -0.02 | 0.01 | -0.04 | 0.19 | 0.22 | 0.00 | -0.22 | 0.18 | 0.07 | 0.05 | -0.15 | -0.11 | 0.00 | -0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | 1.74 | 0.50 | -0.14 | -8.58 | 1.74 | 0.50 |
| 2013 | -0.21 | -1.83 | -2.90 | -1.11 | -13.34 | -1.83 | -2.90 |
| 2014 | 0.51 | 1.17 | 0.29 | 1.26 | -7.20 | 1.17 | 0.29 |
| 2015 | -0.05 | 0.54 | -0.47 | -0.64 | -7.44 | 0.54 | -0.47 |
| 2016 | -0.30 | 0.92 | -0.14 | -1.18 | -7.90 | 0.92 | -0.14 |
| 2017 | -0.16 | 0.95 | -0.04 | -1.10 | -8.95 | 0.95 | -0.04 |
| 2018 | -0.48 | -1.34 | -2.31 | -2.92 | -10.81 | -1.34 | -2.31 |
| 2019 | 0.42 | 0.53 | -0.28 | 1.17 | -5.34 | 0.53 | -0.28 |
| 2020 | 0.81 | 0.38 | -0.16 | 1.84 | -0.96 | 0.38 | -0.16 |
| 2021 | 0.50 | 2.04 | 1.10 | 1.55 | -4.81 | 2.04 | 1.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.49

- Top 1% of name-days: 80% of the gross P&L (17% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 1.15% against 1.18%).
- Against the market: long side 0.99% a year (Sharpe 0.47), short side 0.20% (Sharpe 0.09; positive = its names lagged the market); long share 83%. Raw: long 8.85%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 81% | 0.96% | 0.60 | 0.53 |
| mid | 11% | 0.13% | 0.08 | 0.45 |
| high | 8% | 0.09% | 0.17 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EXEL@2004-01-02 | EXEL | 0.170% | 14.4% | 418 |
| IMMU@2004-01-02 | IMMU | -0.141% | -11.9% | 543 |
| UPL@2004-01-02 | UPL | 0.138% | 11.7% | 160 |
| AAOI@2013-09-26 | AAOI | 0.125% | 10.6% | 1115 |
| DPII@2004-01-02 | INFI | -0.117% | -9.9% | 823 |
| WAL@2005-06-30 | WAL | -0.099% | -8.4% | 1718 |
| AUXL@2004-07-23 |  | 0.083% | 7.0% | 749 |
| AFG@2004-01-02 | AFG | -0.074% | -6.3% | 1767 |
| PLCE@2004-01-02 | PLCE | -0.073% | -6.2% | 1233 |
| AAVL@2014-07-31 | ADVM | 0.071% | 6.0% | 396 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-03 | DPII@2004-01-02 | INFI | 0.02169 | -39.1% | -0.8484% | -7.2% |  |
| 2015-01-12 | TKMR@2010-11-15 | TKMR | -0.01437 | 57.2% | -0.8222% | -7.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00659 | 98.0% | -0.6459% | -5.5% |  |
| 2014-09-17 | AUXL@2004-07-23 | AUXL | 0.01411 | 44.9% | 0.6333% | 5.4% |  |
| 2013-06-04 | DPII@2004-01-02 | INFI | 0.02231 | 23.5% | 0.5235% | 4.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00521 | 99.8% | -0.5199% | -4.4% |  |
| 2018-02-02 | PI@2016-07-21 | PI | -0.01051 | -46.8% | 0.4918% | 4.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00249 | 193.5% | 0.4812% | 4.1% |  |
| 2013-05-16 | DPII@2004-01-02 | INFI | 0.02014 | -22.6% | -0.4561% | -3.9% |  |
| 2013-10-31 | CRR@2004-01-02 | CRR | -0.01418 | 28.3% | -0.4016% | -3.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.20

- Top 1% of name-days: 9% of the gross P&L (11% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.54% against 0.50%).
- Against the market: long side 0.79% a year (Sharpe 0.33), short side -0.29% (Sharpe -0.12; positive = its names lagged the market); long share 157%. Raw: long 8.67%, short -8.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 133% | 0.67% | 0.34 | 0.67 |
| mid | -33% | -0.16% | -0.14 | 0.33 |
| high | 0% | 0.00% | 0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HRTX@2014-01-23 | HRTX | -0.063% | -12.6% | 1384 |
| RRGB@2004-01-02 | RRGB | 0.059% | 11.7% | 2513 |
| NTGR@2004-01-02 | NTGR | 0.058% | 11.6% | 2434 |
| GES@2004-01-02 | GES | 0.055% | 11.0% | 1742 |
| ITCI@2014-01-31 | ITCI | 0.054% | 10.7% | 1338 |
| SGMO@2004-01-02 | SGMO | 0.050% | 10.0% | 1430 |
| KPTI@2013-11-06 | KPTI | -0.049% | -9.7% | 1481 |
| AAWW@2006-05-31 | AAWW | -0.046% | -9.1% | 2456 |
| ACLS@2004-01-02 | ACLS | 0.046% | 9.1% | 986 |
| AXK@2004-01-02 | AXDX | 0.045% | 9.0% | 1175 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00244 | 193.5% | 0.4712% | 9.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00253 | 146.0% | 0.3698% | 7.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00210 | 130.4% | -0.2744% | -5.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00234 | 112.4% | -0.2628% | -5.2% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00275 | 86.9% | -0.2391% | -4.8% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00246 | 96.0% | -0.2357% | -4.7% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00302 | -74.4% | -0.2243% | -4.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00132 | 168.1% | -0.2218% | -4.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00170 | 130.0% | 0.2211% | 4.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00128 | 170.8% | 0.2184% | 4.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | -0.11 | nan |

## Trials

Trials in this window, every evaluation counted: **85,752**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
