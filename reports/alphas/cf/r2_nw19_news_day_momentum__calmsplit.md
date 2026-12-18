# r2_nw19_news_day_momentum__calmsplit

News label within calm days: z(sum of ar over no-news days with |z| < 1.5) - z(sum over news days with |z| < 1.5), main's names.

Family NW, catalogue idea NW19; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.16** |
| Sharpe, gross, unsmoothed | 1.08 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.14 / 1.07 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.13 / 1.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -37% / 14% / 47% |
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 2.01 |
| IC t-stat (Newey-West, 10 lags) | 2.88 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0047 / 2.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.44 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.16 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.77 |
| Sharpe, net, traded one session later | 0.83 |
| Sharpe, net of the cost model ($100M) | 0.32 |
| annual return, net of 5 bps | 1.63% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.23% / 2.66% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 66% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.16 | 0.88 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 1.08 | 0.83 |
| residual Sharpe after momentum and reversal | 1.14 | 1.33 |
| Sharpe, gross, returns clipped at ±30% | 1.13 | 0.84 |
| rank IC x 100 | 0.47 | 0.73 |
| IC t-stat | 2.88 | 2.93 |
| P&L t-stat, gross, unsmoothed | 1.44 | 1.28 |
| Sharpe, gross, best-net half-life | 1.16 | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.77 | 0.64 |
| best-net half-life | 5 | 2 |
| style R² | 0.28 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.16 | **1.14** | 0.15 | 0.02 | 0.14 |
| unsmoothed (h0) | 1.08 | 1.07 | 0.16 | 0.03 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.21 | -0.22 | -0.00 | -0.09 | -0.22 | 0.36 | -0.01 | 0.08 | 0.24 | 0.10 | 0.24 | 0.31 | 0.30 | -0.01 | 0.28 | 0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.36 | 1.08 | 0.76% | 1.29% | 10.2% |
| 2 | 0.70 | 1.15 | 1.47% | 0.70% | 5.5% |
| 5 | 0.77 | 1.16 | 1.63% | 0.55% | 4.4% |
| 10 | 0.75 | 1.10 | 1.57% | 0.48% | 3.8% |
| 20 | 0.72 | 1.05 | 1.47% | 0.43% | 3.4% |
| 40 | 0.63 | 0.95 | 1.27% | 0.40% | 3.2% |
| 60 | 0.77 | 1.09 | 1.53% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.47 | 0.50 | 0.48 | 0.55 | 0.55 | 0.57 | 0.55 | 0.55 | 0.55 | 0.53 | 0.53 | 0.52 | 0.52 | 0.48 | 0.47 | 0.50 | 0.49 | 0.47 | 0.47 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.31 | 0.98 | 0.62 | 0.95 | 0.28 | 0.98 | 0.62 |
| 2023 | 0.63 | 1.40 | 0.99 | 1.27 | 0.46 | 1.40 | 0.99 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.16

- Top 1% of name-days: -37% of the gross P&L (14% of the absolute contributions); top 10 names: 47%.
- Returns clipped at ±30%: gross Sharpe 1.13 (return a year 2.28% against 2.43%).
- Against the market: long side -0.23% a year (Sharpe -0.07), short side 2.66% (Sharpe 0.67; positive = its names lagged the market); long share -9%. Raw: long 0.66%, short 1.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.15% | 0.11 | 0.19 |
| mid | 33% | 0.79% | 0.63 | 0.33 |
| high | 61% | 1.49% | 1.21 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APPY@2007-08-28 | RIOT | 0.273% | 11.2% | 421 |
| GDRX@2020-09-23 | GDRX | 0.234% | 9.6% | 232 |
| NVCR@2015-10-02 | NVCR | -0.222% | -9.1% | 501 |
| RNG@2013-09-27 | RNG | 0.199% | 8.2% | 501 |
| MCAC@2020-08-31 | PLBY | 0.177% | 7.3% | 168 |
| FUBO@2020-10-08 | FUBO | 0.176% | 7.2% | 83 |
| PLTR@2020-09-30 | PLTR | -0.173% | -7.1% | 501 |
| TWLO@2016-06-23 | TWLO | 0.172% | 7.1% | 501 |
| APP@2021-04-15 | APP | 0.168% | 6.9% | 438 |
| PBF@2012-12-13 | PBF | 0.150% | 6.2% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-09-26 | HSAC@2019-06-21 | IMVT | 0.00200 | 97.0% | 0.1939% | 4.0% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | 0.00269 | 68.4% | 0.1837% | 3.8% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00166 | 109.2% | 0.1814% | 3.8% |  |
| 2022-10-17 | NGM@2019-04-04 | NGM | -0.00256 | -70.5% | 0.1807% | 3.7% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | -0.00216 | 82.0% | -0.1772% | -3.7% |  |
| 2022-02-04 | SNAP@2017-03-02 | SNAP | 0.00287 | 58.8% | 0.1687% | 3.5% |  |
| 2022-08-23 | INDO@2019-12-19 | INDO | -0.00321 | 49.4% | -0.1586% | -3.3% |  |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | 0.00234 | 66.3% | 0.1551% | 3.2% |  |
| 2022-05-24 | SNAP@2017-03-02 | SNAP | 0.00305 | -43.1% | -0.1316% | -2.7% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00169 | 75.9% | -0.1279% | -2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.08

- Top 1% of name-days: -26% of the gross P&L (14% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 2.08% against 2.29%).
- Against the market: long side -0.55% a year (Sharpe -0.16), short side 2.83% (Sharpe 0.71; positive = its names lagged the market); long share -24%. Raw: long 0.35%, short 1.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.55% | 0.38 | 0.18 |
| mid | 27% | 0.61% | 0.48 | 0.33 |
| high | 49% | 1.13% | 0.88 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APPY@2007-08-28 | RIOT | 0.277% | 12.1% | 421 |
| GDRX@2020-09-23 | GDRX | 0.233% | 10.1% | 232 |
| NVCR@2015-10-02 | NVCR | -0.212% | -9.3% | 501 |
| RNG@2013-09-27 | RNG | 0.188% | 8.2% | 501 |
| MARA@2014-07-28 | MARA | -0.177% | -7.7% | 481 |
| MCAC@2020-08-31 | PLBY | 0.177% | 7.7% | 168 |
| TWLO@2016-06-23 | TWLO | 0.174% | 7.6% | 501 |
| FUBO@2020-10-08 | FUBO | 0.172% | 7.5% | 83 |
| PLTR@2020-09-30 | PLTR | -0.161% | -7.0% | 501 |
| CUTR@2004-03-31 | CUTR | 0.157% | 6.9% | 119 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-07-25 | SGAM@2020-12-10 | RDBX | -0.00262 | 82.0% | -0.2149% | -4.7% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00176 | 109.2% | 0.1926% | 4.2% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | 0.00262 | 68.4% | 0.1791% | 3.9% |  |
| 2022-02-04 | SNAP@2017-03-02 | SNAP | 0.00281 | 58.8% | 0.1655% | 3.6% |  |
| 2022-10-17 | NGM@2019-04-04 | NGM | -0.00231 | -70.5% | 0.1631% | 3.6% |  |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | 0.00235 | 66.3% | 0.1555% | 3.4% |  |
| 2022-08-23 | INDO@2019-12-19 | INDO | -0.00312 | 49.4% | -0.1542% | -3.4% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | 0.00153 | 97.0% | 0.1483% | 3.3% |  |
| 2022-05-24 | SNAP@2017-03-02 | SNAP | 0.00325 | -43.1% | -0.1398% | -3.1% |  |
| 2023-11-21 | SVFC@2021-03-09 | SYM | 0.00307 | 40.2% | 0.1231% | 2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.24 | 0.23 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **5,202**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
