# r2_ma26_aday_beta_spread__neg

Announcement-day beta spread: on the eve of an A-day (FOMC statement, payrolls, CPI), the stock's market beta on past A-days minus its beta on the other sessions, shrunk to the SIC2 median, held over the A-day: beta_A from A-days with a negative market only (at least 25).

Family MA, catalogue idea MA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.71 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.76 / 0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -8% / 13% / -1% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.37 |
| IC t-stat (Newey-West, 10 lags) | 1.46 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 1.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.49 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.45 |
| Sharpe, net, traded one session later | 0.45 |
| Sharpe, net of the cost model ($100M) | 0.17 |
| annual return, net of 5 bps | 0.67% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.66% / 0.52% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.64 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.15 | 0.33 |
| residual Sharpe after momentum and reversal | 0.71 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.64 |
| rank IC x 100 | 0.37 | 0.52 |
| IC t-stat | 1.46 | 1.71 |
| P&L t-stat, gross, unsmoothed | 0.49 | 1.07 |
| Sharpe, gross, best-net half-life | 0.78 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 | 0.37 |
| best-net half-life | 60 | 60 |
| style R² | 0.31 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.78 | **0.71** | 0.12 | -0.01 | 0.13 |
| unsmoothed (h0) | 0.15 | 0.14 | 0.00 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.07 | 0.04 | 0.04 | 0.01 | 0.03 | 0.30 | 0.03 | 0.41 | 0.03 | -0.34 | -0.33 | -0.28 | -0.25 | 0.24 | 0.31 | 0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.60 | 0.15 | -2.93% | 2.98% | 23.6% |
| 2 | -1.68 | 0.35 | -1.93% | 2.18% | 17.3% |
| 5 | -0.39 | 0.48 | -0.56% | 1.02% | 8.1% |
| 10 | 0.26 | 0.62 | 0.37% | 0.27% | 2.1% |
| 20 | 0.37 | 0.72 | 0.53% | 0.25% | 2.0% |
| 40 | 0.44 | 0.77 | 0.65% | 0.25% | 2.0% |
| 60 | 0.45 | 0.78 | 0.67% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.31 | 0.13 | 0.22 | 0.27 | 0.36 | -0.01 | 0.74 | 0.02 | 0.25 | 0.03 | 0.23 | 0.74 | 0.26 | 0.64 | 0.12 | 0.10 | 0.27 | -0.07 | 0.50 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 1.02 | 0.58 | -0.53 | -6.55 | 1.02 | 0.58 |
| 2013 | 0.56 | 2.37 | 1.97 | -0.14 | -5.64 | 2.37 | 1.97 |
| 2014 | 0.48 | 1.03 | 0.58 | 0.87 | -5.17 | 1.03 | 0.58 |
| 2015 | -0.29 | 1.24 | 0.81 | -0.12 | -5.40 | 1.24 | 0.81 |
| 2016 | -0.27 | -0.73 | -1.05 | -0.70 | -3.62 | -0.73 | -1.05 |
| 2017 | 1.99 | 0.35 | 0.06 | 1.60 | -3.35 | 0.35 | 0.06 |
| 2018 | 1.30 | 1.52 | 1.24 | 0.85 | -4.67 | 1.52 | 1.24 |
| 2019 | 0.29 | 0.52 | 0.24 | -0.30 | -6.32 | 0.52 | 0.24 |
| 2020 | 0.27 | 2.38 | 2.07 | 0.74 | -3.06 | 2.38 | 2.07 |
| 2021 | -0.58 | -1.48 | -1.81 | -0.70 | -5.46 | -1.48 | -1.81 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.78

- Top 1% of name-days: -8% of the gross P&L (13% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 1.13% against 1.17%).
- Against the market: long side 0.66% a year (Sharpe 0.76), short side 0.52% (Sharpe 0.57; positive = its names lagged the market); long share 56%. Raw: long 8.52%, short -7.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.48% | 0.57 | 0.34 |
| mid | 6% | 0.07% | 0.08 | 0.33 |
| high | 53% | 0.62% | 0.81 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.055% | -4.7% | 974 |
| FLGT@2016-09-29 | FLGT | 0.050% | 4.3% | 441 |
| IMMU@2004-01-02 |  | -0.047% | -4.0% | 920 |
| AMD@2004-01-02 | AMD | 0.044% | 3.8% | 1529 |
| STRP@2013-08-01 |  | -0.042% | -3.6% | 563 |
| GLOB@2014-07-18 | GLOB | 0.042% | 3.6% | 1382 |
| LII@2004-01-02 | LII | 0.038% | 3.2% | 2517 |
| RCII@2004-01-02 | RCII | -0.037% | -3.2% | 2517 |
| BMI@2004-01-02 | BMI | -0.037% | -3.2% | 2517 |
| WIX@2013-11-06 | WIX | 0.037% | 3.2% | 1342 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00090 | 230.9% | 0.2068% | 1.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00126 | 151.2% | -0.1903% | -1.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00099 | 168.1% | 0.1666% | 1.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00134 | 112.2% | 0.1504% | 1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00073 | 193.5% | 0.1419% | 1.2% |  |
| 2018-04-19 | ACET@2004-01-02 | ACET | 0.00219 | -64.1% | -0.1400% | -1.2% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.00169 | 82.0% | 0.1383% | 1.2% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | -0.00184 | -67.2% | 0.1239% | 1.1% |  |
| 2020-06-23 | GEB@2004-01-02 | INO | -0.00299 | 41.0% | -0.1227% | -1.1% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.00182 | -63.6% | -0.1155% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.15

- Top 1% of name-days: -126% of the gross P&L (12% of the absolute contributions); top 10 names: -115%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.08% against 0.08%).
- Against the market: long side -0.01% a year (Sharpe -0.03), short side 0.09% (Sharpe 0.26; positive = its names lagged the market); long share -13%. Raw: long 2.07%, short -1.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.01% | 0.02 | 0.04 |
| mid | 134% | 0.11% | 0.33 | 0.04 |
| high | -41% | -0.03% | -0.12 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TRGP@2010-12-07 | TRGP | -0.017% | -21.7% | 289 |
| OXY@2004-01-02 | OXY | 0.014% | 16.9% | 310 |
| SNCR@2006-06-15 | SNCR | -0.012% | -15.3% | 199 |
| NKTR@2004-01-02 | NKTR | -0.012% | -14.4% | 310 |
| UNFI@2004-01-02 | UNFI | -0.011% | -13.6% | 310 |
| WHR@2004-01-02 | WHR | -0.011% | -13.6% | 310 |
| SUPN@2012-05-01 | SUPN | -0.011% | -13.5% | 201 |
| TCK@2006-06-29 | TECK | -0.011% | -13.4% | 299 |
| RCII@2004-01-02 | RCII | -0.011% | -13.4% | 310 |
| OKE@2004-01-02 | OKE | -0.010% | -12.9% | 310 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-02 | CEMP@2012-02-03 | CEMP | -0.00121 | -60.9% | 0.0737% | 9.2% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00083 | -84.5% | 0.0699% | 8.7% | yes |
| 2017-10-06 | SNCR@2006-06-15 | SNCR | -0.00198 | 32.0% | -0.0632% | -7.9% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.00100 | 62.5% | -0.0625% | -7.8% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00064 | 96.0% | 0.0614% | 7.6% |  |
| 2019-03-08 | NVEE@2013-09-30 | NVEE | 0.00183 | -32.3% | -0.0591% | -7.3% |  |
| 2019-05-10 | LINTA@2006-05-10 | QRTEA | -0.00207 | -27.1% | 0.0562% | 7.0% |  |
| 2021-04-13 | NVCR@2015-10-02 | NVCR | 0.00109 | 49.6% | 0.0543% | 6.7% |  |
| 2015-11-06 | MW@2004-01-02 | MW | -0.00121 | -43.4% | 0.0524% | 6.5% |  |
| 2020-06-05 | OXY@2004-01-02 | OXY | 0.00148 | 33.7% | 0.0498% | 6.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.61 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **63,506**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
