# r2_nw78_same_article_laggard

Two-company articles (exactly two tickers, two universe companies; not LIST, analyst or m&a) in the close-to-close window of k: where |z_A - z_B| >= 1.5 and max |z| >= 1.5 (z: industry-adjusted move over sigma63), the laggard (smaller |z|) scores (z_lead - z_lag) / 2, the leader nothing; decayed over rows k+1 .. k+3; every other universe name 0 (variant a).

Family NW, catalogue idea NW78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.23** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.21 / 0.16 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.27 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 125% / 50% / -18% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.04 |
| IC t-stat (Newey-West, 10 lags) | -0.13 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0211 / -0.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.59 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.72 |
| Sharpe, net, traded one session later | -0.48 |
| Sharpe, net of the cost model ($100M) | -0.72 |
| annual return, net of 5 bps | -0.89% |
| daily turnover | 5.1% |
| cost-model cost a year | 1.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.63% / -0.63% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | 0.19 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.21 | 0.13 |
| residual Sharpe after momentum and reversal | 0.21 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.24 |
| rank IC x 100 | -0.03 | -0.05 |
| IC t-stat | -0.13 | -0.30 |
| P&L t-stat, gross, unsmoothed | 0.59 | 0.36 |
| Sharpe, gross, best-net half-life | 0.00 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 | -0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.23 | **0.21** | -0.03 | 0.05 | 0.00 |
| unsmoothed (h0) | 0.21 | 0.16 | -0.00 | 0.13 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.00 | 0.06 | -0.08 | 0.11 | 0.00 | -0.01 | 0.02 | 0.02 | -0.07 | -0.05 | 0.01 | -0.05 | -0.01 | 0.02 | 0.03 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.14 | 0.21 | -8.42% | 9.71% | 77.1% |
| 2 | -0.72 | 0.23 | -3.88% | 4.87% | 38.6% |
| 5 | -0.63 | 0.09 | -2.70% | 2.85% | 22.6% |
| 10 | -0.56 | 0.00 | -2.03% | 1.79% | 14.2% |
| 20 | -0.49 | -0.05 | -1.53% | 1.13% | 9.0% |
| 40 | -0.40 | -0.03 | -1.10% | 0.76% | 6.1% |
| 60 | -0.34 | 0.00 | -0.89% | 0.64% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.03 | -0.19 | -0.35 | -0.50 | -0.39 | -0.33 | -0.25 | 0.06 | 0.12 | -0.13 | -0.05 | 0.03 | -0.02 | -0.15 | -0.23 | -0.13 | -0.05 | 0.34 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.56 | -0.08 | -1.12 | -0.52 | -2.13 | 0.75 | 0.30 |
| 2013 | -0.82 | -0.24 | -1.80 | 0.08 | -2.15 | 1.11 | 0.59 |
| 2014 | -0.32 | 0.17 | -1.15 | 0.31 | -1.18 | -0.50 | -1.03 |
| 2015 | -0.33 | -0.41 | -1.57 | -0.85 | -2.67 | -1.34 | -1.77 |
| 2016 | -0.53 | 0.01 | -1.23 | -1.25 | -2.49 | 0.59 | 0.18 |
| 2017 | 0.70 | 0.88 | -0.28 | 1.00 | -0.63 | -0.12 | -0.50 |
| 2018 | -0.36 | 1.24 | 0.25 | 1.63 | 0.28 | -0.08 | -0.43 |
| 2019 | -0.25 | -0.95 | -1.82 | -1.76 | -3.25 | -1.56 | -1.90 |
| 2020 | 0.10 | 0.41 | -0.16 | 1.20 | 0.35 | 0.49 | 0.25 |
| 2021 | 0.96 | 0.89 | 0.13 | 1.25 | 0.07 | 0.31 | 0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.23

- Top 1% of name-days: 125% of the gross P&L (50% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 1.34% against 1.24%).
- Against the market: long side 0.79% a year (Sharpe 0.19), short side 0.67% (Sharpe 0.15; positive = its names lagged the market); long share 54%. Raw: long 8.51%, short -7.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -38% | -0.48% | -0.22 | 0.19 |
| mid | 63% | 0.78% | 0.26 | 0.21 |
| high | 76% | 0.94% | 0.21 | 0.59 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BA@2004-01-02 | BA | -0.406% | -32.8% | 2512 |
| ZM@2019-04-18 | ZM | -0.359% | -29.0% | 440 |
| TCB@2004-01-02 |  | -0.315% | -25.4% | 2385 |
| PCG@2004-01-02 | PCG | 0.298% | 24.1% | 2512 |
| NVAX@2004-01-02 | NVAX | 0.296% | 23.9% | 983 |
| KSS@2004-01-02 | KSS | 0.259% | 20.9% | 2512 |
| SGMS@2004-01-02 | SGMS | 0.249% | 20.1% | 2512 |
| UAUA@2006-02-02 | UAL | -0.248% | -20.0% | 2512 |
| LCC@2005-09-27 | AAL | 0.240% | 19.3% | 2511 |
| TSLA@2010-06-29 | TSLA | -0.232% | -18.7% | 2512 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-01 | ZM@2019-04-18 | ZM | -0.09077 | 40.8% | -3.7022% | -29.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.05079 | 68.6% | 3.4849% | 28.1% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.03680 | 92.6% | -3.4081% | -27.5% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | 0.06430 | 37.5% | 2.4100% | 19.5% |  |
| 2020-03-24 | LCC@2005-09-27 | AAL | 0.06301 | 35.8% | 2.2561% | 18.2% |  |
| 2020-12-18 | FEYE@2013-09-20 | FEYE | -0.06563 | 33.7% | -2.2135% | -17.9% |  |
| 2012-05-03 | GMCR@2004-01-02 | GMCR | -0.04452 | -47.8% | 2.1263% | 17.2% |  |
| 2020-04-17 | SSP@2004-01-02 | SSP | -0.07958 | 24.0% | -1.9104% | -15.4% |  |
| 2020-03-18 | DALw@2007-04-26 | DAL | -0.06848 | -26.0% | 1.7799% | 14.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.01641 | 103.9% | -1.7058% | -13.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.21

- Top 1% of name-days: 94% of the gross P&L (50% of the absolute contributions); top 10 names: 76%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 1.32% against 1.53%).
- Against the market: long side 3.33% a year (Sharpe 0.62), short side -1.77% (Sharpe -0.29; positive = its names lagged the market); long share 213%. Raw: long 11.19%, short -9.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -20% | -0.31% | -0.11 | 0.21 |
| mid | 27% | 0.41% | 0.10 | 0.21 |
| high | 93% | 1.42% | 0.23 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TWTR@2013-11-07 | TWTR | -0.923% | -60.4% | 1709 |
| TSLA@2010-06-29 | TSLA | -0.578% | -37.8% | 2384 |
| BA@2004-01-02 | BA | -0.549% | -36.0% | 2384 |
| APO@2011-03-30 | APO | 0.510% | 33.4% | 533 |
| KOSS@2004-01-02 | KOSS | 0.503% | 32.9% | 164 |
| GME@2004-01-02 | GME | 0.483% | 31.7% | 2169 |
| AMZN@2004-01-02 | AMZN | 0.482% | 31.6% | 2384 |
| VRX@2004-01-02 | BHC | 0.437% | 28.6% | 2384 |
| ONCE@2015-01-30 |  | 0.405% | 26.5% | 939 |
| TACX@2004-01-27 | HMNY | 0.388% | 25.4% | 79 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-23 | TWTR@2013-11-07 | TWTR | -0.27782 | 21.4% | -5.9500% | -39.0% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.06916 | 68.6% | 4.7453% | 31.1% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | 0.11423 | 37.5% | 4.2817% | 28.1% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.04304 | 92.6% | -3.9858% | -26.1% |  |
| 2020-09-01 | ZM@2019-04-18 | ZM | -0.08920 | 40.8% | -3.6379% | -23.9% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.06399 | -55.0% | 3.5195% | 23.1% |  |
| 2020-12-18 | FEYE@2013-09-20 | FEYE | -0.10381 | 33.7% | -3.5013% | -23.0% |  |
| 2017-12-11 | ONCE@2015-01-30 | ONCE | -0.09358 | -35.0% | 3.2725% | 21.5% |  |
| 2012-05-03 | GMCR@2004-01-02 | GMCR | -0.06251 | -47.8% | 2.9856% | 19.6% |  |
| 2020-03-24 | LCC@2005-09-27 | AAL | 0.06626 | 35.8% | 2.3724% | 15.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | -0.06 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **86,158**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
