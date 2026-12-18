# r2_fq29_cash_backing_3y__old

The main score over quarters 4-11 only (the two years before the latest; at least 4 counted): do the older years carry anything?.

Family FU-Q, catalogue idea FQ29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.55 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.55 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 75% / 13% / 22% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.14 |
| IC t-stat (Newey-West, 10 lags) | -0.46 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.59 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | -0.02 |
| annual return, net of 5 bps | 0.51% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.37% / 0.67% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.43 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.49 | 0.39 |
| residual Sharpe after momentum and reversal | 0.55 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.34 |
| rank IC x 100 | -0.04 | -0.13 |
| IC t-stat | -0.46 | -1.39 |
| P&L t-stat, gross, unsmoothed | 1.59 | 1.27 |
| Sharpe, gross, best-net half-life | 0.60 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.28 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.60 | **0.55** | 0.13 | -0.02 | 0.12 |
| unsmoothed (h0) | 0.49 | 0.45 | 0.13 | -0.03 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.08 | 0.20 | 0.00 | -0.01 | 0.11 | 0.27 | 0.05 | 0.21 | -0.02 | -0.29 | -0.34 | -0.39 | -0.21 | 0.27 | 0.28 | 0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.14 | 0.49 | 0.24% | 0.35% | 2.8% |
| 2 | 0.19 | 0.52 | 0.33% | 0.31% | 2.4% |
| 5 | 0.22 | 0.54 | 0.38% | 0.29% | 2.3% |
| 10 | 0.24 | 0.55 | 0.41% | 0.28% | 2.3% |
| 20 | 0.27 | 0.57 | 0.46% | 0.28% | 2.2% |
| 40 | 0.29 | 0.59 | 0.49% | 0.27% | 2.1% |
| 60 | 0.30 | 0.60 | 0.51% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.04 | -0.04 | -0.04 | -0.04 | -0.03 | -0.04 | -0.04 | -0.04 | -0.04 | -0.04 | -0.04 | -0.04 | -0.03 | -0.03 | -0.03 | -0.03 | -0.02 | -0.02 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 0.64 | 0.18 | 0.90 | 0.35 | 0.64 | 0.18 |
| 2013 | -0.32 | -0.22 | -0.62 | -0.52 | -0.99 | -0.22 | -0.62 |
| 2014 | 0.35 | 1.69 | 1.31 | 1.56 | 1.12 | 1.69 | 1.31 |
| 2015 | 0.21 | 2.05 | 1.73 | 1.56 | 1.20 | 2.05 | 1.73 |
| 2016 | -0.25 | -0.45 | -0.69 | -0.75 | -1.02 | -0.45 | -0.69 |
| 2017 | 0.15 | 0.86 | 0.56 | 0.93 | 0.56 | 0.86 | 0.56 |
| 2018 | 0.09 | 1.74 | 1.43 | 1.39 | 1.02 | 1.74 | 1.43 |
| 2019 | -0.33 | -1.00 | -1.36 | -0.83 | -1.23 | -1.00 | -1.36 |
| 2020 | -0.14 | 0.49 | 0.26 | 0.54 | 0.28 | 0.49 | 0.26 |
| 2021 | -0.16 | 0.72 | 0.37 | 0.77 | 0.36 | 0.72 | 0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.60

- Top 1% of name-days: 75% of the gross P&L (13% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 0.92% against 1.03%).
- Against the market: long side 0.37% a year (Sharpe 0.23), short side 0.67% (Sharpe 0.49; positive = its names lagged the market); long share 35%. Raw: long 8.23%, short -7.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -8% | -0.08% | -0.08 | 0.33 |
| mid | 52% | 0.53% | 0.57 | 0.33 |
| high | 56% | 0.58% | 0.76 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | 0.080% | 7.8% | 2517 |
| TTD@2016-09-21 | TTD | -0.055% | -5.3% | 1039 |
| ZGNX@2010-11-23 | ZGNX | -0.053% | -5.2% | 1574 |
| GME@2004-01-02 | GME | 0.053% | 5.2% | 2285 |
| ADPT@2014-06-25 | ADPT | 0.051% | 5.0% | 420 |
| W@2014-10-02 | W | 0.051% | 4.9% | 1543 |
| MRNA@2018-12-07 | MRNA | -0.049% | -4.8% | 465 |
| IMMU@2004-01-02 |  | 0.049% | 4.7% | 926 |
| WFR@2004-01-02 | SUNE | 0.049% | 4.7% | 671 |
| BCEI@2011-12-15 |  | 0.047% | 4.6% | 1519 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00195 | 172.2% | -0.3363% | -3.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00107 | 295.4% | 0.3147% | 3.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00148 | 168.1% | 0.2496% | 2.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00123 | 199.7% | -0.2460% | -2.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00139 | 170.8% | -0.2374% | -2.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00144 | 146.0% | -0.2098% | -2.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00194 | 97.6% | -0.1895% | -1.8% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00169 | 108.3% | 0.1835% | 1.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00071 | 230.9% | -0.1633% | -1.6% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00159 | 95.9% | -0.1524% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.49

- Top 1% of name-days: 105% of the gross P&L (12% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 0.74% against 0.85%).
- Against the market: long side 0.28% a year (Sharpe 0.18), short side 0.58% (Sharpe 0.43; positive = its names lagged the market); long share 32%. Raw: long 8.13%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3% | -0.03% | -0.03 | 0.33 |
| mid | 45% | 0.38% | 0.40 | 0.33 |
| high | 58% | 0.49% | 0.65 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | 0.076% | 8.9% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.058% | 6.9% | 2331 |
| ZGNX@2010-11-23 | ZGNX | -0.054% | -6.4% | 1574 |
| GME@2004-01-02 | GME | 0.054% | 6.4% | 2285 |
| TTD@2016-09-21 | TTD | -0.052% | -6.1% | 1039 |
| WFR@2004-01-02 | SUNE | 0.051% | 6.1% | 671 |
| W@2014-10-02 | W | 0.049% | 5.8% | 1543 |
| ADPT@2014-06-25 | ADPT | 0.048% | 5.6% | 420 |
| ALNY@2004-05-28 | ALNY | -0.046% | -5.4% | 2517 |
| BCEI@2011-12-15 |  | 0.045% | 5.3% | 1519 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00194 | 172.2% | -0.3335% | -3.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00096 | 295.4% | 0.2824% | 3.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00159 | 168.1% | 0.2669% | 3.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00148 | 170.8% | -0.2528% | -3.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00126 | 199.7% | -0.2515% | -3.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00168 | 146.0% | -0.2449% | -2.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00082 | 230.9% | -0.1886% | -2.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00180 | 97.6% | -0.1758% | -2.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00177 | -92.8% | 0.1645% | 1.9% | yes |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00151 | 108.3% | 0.1636% | 1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | 0.06 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **38,208**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
