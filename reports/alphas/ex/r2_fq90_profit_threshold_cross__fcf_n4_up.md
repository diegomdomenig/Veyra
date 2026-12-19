# r2_fq90_profit_threshold_cross__fcf_n4_up

Free-cash-flow crossing, streak 4, up-events only.

Family FU-Q, catalogue idea FQ90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.43 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.56 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 420% / 42% / 25% |
| rank IC (1 session ahead), mean | 0.0059 |
| IC information ratio, annualised | 0.92 |
| IC t-stat (Newey-West, 10 lags) | 2.97 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0033 / 0.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.65 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | 0.72% |
| daily turnover | 5.0% |
| cost-model cost a year | 2.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.32% / 0.29% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.37 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.50 | 0.37 |
| residual Sharpe after momentum and reversal | 0.43 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.37 |
| rank IC x 100 | 0.59 | -0.04 |
| IC t-stat | 2.97 | -0.30 |
| P&L t-stat, gross, unsmoothed | 1.65 | 1.24 |
| Sharpe, gross, best-net half-life | 0.50 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.17 |
| best-net half-life | 0 | 0 |
| style R² | 0.13 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.50 | **0.43** | 0.21 | -0.02 | 0.09 |
| unsmoothed (h0) | 0.50 | 0.43 | 0.21 | -0.02 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.13 | 0.15 | 0.01 | -0.02 | 0.04 | 0.27 | -0.00 | 0.05 | 0.02 | -0.16 | -0.12 | -0.12 | -0.11 | 0.22 | 0.13 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.23 | 0.50 | 0.72% | 0.63% | 5.0% |
| 2 | 0.17 | 0.41 | 0.55% | 0.50% | 4.0% |
| 5 | 0.12 | 0.35 | 0.38% | 0.46% | 3.7% |
| 10 | 0.08 | 0.29 | 0.26% | 0.42% | 3.3% |
| 20 | 0.03 | 0.24 | 0.11% | 0.38% | 3.0% |
| 40 | -0.05 | 0.16 | -0.14% | 0.36% | 2.9% |
| 60 | -0.10 | 0.11 | -0.29% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.59 | 0.57 | 0.56 | 0.54 | 0.56 | 0.53 | 0.50 | 0.46 | 0.46 | 0.45 | 0.43 | 0.43 | 0.42 | 0.39 | 0.39 | 0.38 | 0.42 | 0.41 | 0.41 | 0.43 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.70 | 0.71 | 0.35 | 0.71 | 0.35 | 0.71 | 0.35 |
| 2013 | 0.74 | 1.14 | 0.81 | 1.14 | 0.81 | 1.14 | 0.81 |
| 2014 | 0.38 | 2.09 | 1.82 | 2.09 | 1.82 | 2.09 | 1.82 |
| 2015 | 1.17 | 1.80 | 1.48 | 1.80 | 1.48 | 1.80 | 1.48 |
| 2016 | 0.22 | -0.77 | -1.08 | -0.77 | -1.08 | -0.77 | -1.08 |
| 2017 | 0.24 | 1.32 | 1.04 | 1.32 | 1.04 | 1.32 | 1.04 |
| 2018 | 0.45 | 0.10 | -0.24 | 0.10 | -0.24 | 0.10 | -0.24 |
| 2019 | 0.52 | -0.22 | -0.49 | -0.22 | -0.49 | -0.22 | -0.49 |
| 2020 | -0.04 | -0.17 | -0.38 | -0.17 | -0.38 | -0.17 | -0.38 |
| 2021 | 1.49 | -0.11 | -0.36 | -0.11 | -0.36 | -0.11 | -0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.50

- Top 1% of name-days: 420% of the gross P&L (42% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.70% against 1.58%).
- Against the market: long side 1.32% a year (Sharpe 0.37), short side 0.29% (Sharpe 0.16; positive = its names lagged the market); long share 82%. Raw: long 9.06%, short -7.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 1.23% | 0.60 | 0.36 |
| mid | 16% | 0.25% | 0.13 | 0.32 |
| high | 7% | 0.11% | 0.07 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRC@2014-12-01 | CRC | -0.218% | -13.8% | 918 |
| CDE@2004-01-02 | CDE | 0.128% | 8.1% | 1866 |
| SGMO@2004-01-02 | SGMO | 0.126% | 8.0% | 1865 |
| KNDI@2008-03-18 | KNDI | 0.125% | 7.9% | 1007 |
| MU@2004-01-02 | MU | 0.123% | 7.8% | 2415 |
| OII@2004-01-02 | OII | -0.122% | -7.7% | 1973 |
| SCST@2004-01-02 | SAIA | 0.121% | 7.6% | 2415 |
| CDNA@2014-07-17 | CDNA | 0.118% | 7.4% | 808 |
| FSLR@2006-11-17 | FSLR | 0.117% | 7.4% | 2415 |
| GME@2004-01-02 | GME | -0.116% | -7.3% | 2194 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.01217 | 62.9% | 0.7661% | 4.8% |  |
| 2014-10-24 | DRIV@2004-01-02 | DRIV | 0.01599 | 47.6% | 0.7607% | 4.8% |  |
| 2020-02-05 | PBYI@2012-10-19 | PBYI | 0.01873 | 37.7% | 0.7053% | 4.5% |  |
| 2014-02-19 | ZLC@2004-01-02 | ZLC | 0.01721 | 40.3% | 0.6939% | 4.4% |  |
| 2020-08-31 | AKCA@2017-07-14 | AKCA | 0.01138 | 60.6% | 0.6901% | 4.4% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00922 | 68.7% | 0.6330% | 4.0% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00973 | 64.9% | 0.6312% | 4.0% |  |
| 2020-03-09 | WPXw@2011-12-12 | WPX | 0.01318 | -45.8% | -0.6042% | -3.8% |  |
| 2020-02-04 | PBYI@2012-10-19 | PBYI | 0.01876 | 31.6% | 0.5927% | 3.7% |  |
| 2020-03-27 | CRC@2014-12-01 | CRC | 0.01181 | -46.6% | -0.5498% | -3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.56 | 0.41 | 0.44 |

## Trials

Trials in this window, every evaluation counted: **91,541**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
