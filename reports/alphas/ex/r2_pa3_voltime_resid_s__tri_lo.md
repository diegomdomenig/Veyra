# r2_pa3_voltime_resid_s__tri_lo

The same over light-volume days only (dv at or below its 10-session mean): do light moves revert?.

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.12** |
| Sharpe, gross, unsmoothed | 1.02 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.95 / 0.80 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.19 / 1.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 42% / 11% / -7% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.13 |
| IC t-stat (Newey-West, 10 lags) | 0.38 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.69 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.58 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | 0.28% |
| daily turnover | 6.0% |
| cost-model cost a year | 1.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / 0.74% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.12 | 1.25 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.02 | 1.13 |
| residual Sharpe after momentum and reversal | 0.95 | 1.20 |
| Sharpe, gross, returns clipped at ±30% | 1.19 | 1.33 |
| rank IC x 100 | 0.02 | 0.04 |
| IC t-stat | 0.38 | 0.67 |
| P&L t-stat, gross, unsmoothed | 2.69 | 3.06 |
| Sharpe, gross, best-net half-life | 0.81 | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.26 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.12 | **0.95** | -0.03 | 0.13 | 0.15 |
| unsmoothed (h0) | 1.02 | 0.80 | -0.02 | 0.15 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.22 | -0.09 | -0.06 | 0.07 | 0.02 | -0.41 | -0.17 | -0.16 | -0.19 | 0.19 | 0.24 | 0.21 | 0.19 | -0.16 | 0.26 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.21 | 1.02 | -2.90% | 4.00% | 31.7% |
| 2 | -0.58 | 1.12 | -0.73% | 1.89% | 15.0% |
| 5 | -0.20 | 1.08 | -0.26% | 1.37% | 10.9% |
| 10 | -0.07 | 1.00 | -0.09% | 1.13% | 9.0% |
| 20 | 0.04 | 0.93 | 0.06% | 0.96% | 7.6% |
| 40 | 0.15 | 0.87 | 0.22% | 0.82% | 6.5% |
| 60 | 0.17 | 0.81 | 0.28% | 0.76% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.09 | 0.12 | 0.12 | 0.13 | 0.10 | 0.10 | 0.08 | 0.08 | 0.12 | 0.12 | 0.08 | 0.08 | 0.04 | 0.06 | 0.07 | 0.05 | 0.01 | 0.03 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | 1.16 | -1.05 | 0.78 | -3.74 | 2.38 | 1.60 |
| 2013 | 0.37 | 2.60 | -0.08 | 2.45 | -2.85 | -0.46 | -1.41 |
| 2014 | 0.14 | 0.96 | -1.33 | 1.32 | -3.34 | -0.40 | -1.13 |
| 2015 | 0.10 | 0.79 | -1.54 | 0.88 | -3.64 | -1.11 | -1.84 |
| 2016 | -0.16 | 0.06 | -1.92 | -0.22 | -4.10 | 2.06 | 1.30 |
| 2017 | 0.09 | 2.78 | 0.33 | 2.76 | -2.35 | 3.10 | 2.20 |
| 2018 | 0.14 | 1.60 | -0.38 | 1.93 | -1.99 | -0.49 | -1.23 |
| 2019 | -0.33 | -0.06 | -2.05 | -0.56 | -4.53 | 0.14 | -0.57 |
| 2020 | 0.01 | 0.85 | -0.04 | 0.87 | -0.67 | 1.36 | 1.00 |
| 2021 | 0.03 | 2.10 | 0.63 | 1.87 | -1.05 | 1.50 | 0.91 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.12

- Top 1% of name-days: 42% of the gross P&L (11% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 1.19 (return a year 1.44% against 1.41%).
- Against the market: long side 0.85% a year (Sharpe 1.19), short side 0.56% (Sharpe 0.84; positive = its names lagged the market); long share 60%. Raw: long 8.73%, short -7.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.61% | 0.79 | 0.34 |
| mid | 44% | 0.62% | 0.85 | 0.33 |
| high | 13% | 0.18% | 0.29 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.034% | 2.4% | 1951 |
| PRTA@2012-12-21 | PRTA | -0.034% | -2.4% | 1911 |
| CSIQ@2006-11-09 | CSIQ | 0.032% | 2.3% | 2142 |
| ICPT@2012-10-11 | ICPT | -0.028% | -2.0% | 2013 |
| GEB@2004-01-02 | INO | -0.027% | -1.9% | 1305 |
| MUR@2004-01-02 | MUR | 0.027% | 1.9% | 2517 |
| STRP@2013-08-01 |  | -0.025% | -1.8% | 565 |
| RMTI@2004-01-02 | RMTI | -0.025% | -1.8% | 1130 |
| MGNX@2013-10-10 | MGNX | -0.025% | -1.7% | 1507 |
| DK@2006-05-04 | DK | -0.024% | -1.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00103 | 172.2% | 0.1772% | 1.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00055 | 281.1% | -0.1552% | -1.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00052 | 295.4% | 0.1538% | 1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00087 | 171.6% | 0.1490% | 1.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00088 | 168.1% | 0.1486% | 1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00074 | 193.5% | -0.1441% | -1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00095 | 151.2% | -0.1440% | -1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00060 | 230.9% | -0.1382% | -1.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00099 | 112.4% | 0.1117% | 0.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00096 | 112.2% | -0.1082% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.02

- Top 1% of name-days: 48% of the gross P&L (11% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 1.36% against 1.35%).
- Against the market: long side 0.82% a year (Sharpe 1.08), short side 0.53% (Sharpe 0.78; positive = its names lagged the market); long share 61%. Raw: long 8.70%, short -7.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.49% | 0.63 | 0.34 |
| mid | 47% | 0.63% | 0.86 | 0.33 |
| high | 16% | 0.22% | 0.34 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.039% | 2.9% | 1951 |
| PRTA@2012-12-21 | PRTA | -0.032% | -2.4% | 1911 |
| CSIQ@2006-11-09 | CSIQ | 0.029% | 2.1% | 2142 |
| GEB@2004-01-02 | INO | -0.029% | -2.1% | 1305 |
| SM@2004-01-02 | SM | -0.025% | -1.8% | 2307 |
| RMTI@2004-01-02 | RMTI | -0.024% | -1.8% | 1130 |
| DK@2006-05-04 | DK | -0.024% | -1.8% | 2517 |
| WRLD@2004-01-02 | WRLD | 0.023% | 1.7% | 2517 |
| ANGI@2011-11-17 | ANGI | 0.023% | 1.7% | 2034 |
| ICPT@2012-10-11 | ICPT | -0.023% | -1.7% | 2009 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00072 | 295.4% | 0.2118% | 1.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00093 | 172.2% | 0.1610% | 1.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00085 | 168.1% | 0.1428% | 1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00083 | 171.6% | 0.1417% | 1.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00094 | 151.2% | -0.1415% | -1.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00048 | 281.1% | -0.1354% | -1.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00060 | 193.5% | -0.1165% | -0.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00080 | 120.1% | -0.0965% | -0.7% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00125 | 76.6% | 0.0960% | 0.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00081 | 112.2% | -0.0911% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.07 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **11,468**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
