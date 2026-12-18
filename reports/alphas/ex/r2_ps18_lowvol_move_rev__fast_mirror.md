# r2_ps18_lowvol_move_rev__fast_mirror

Mirror, k = 3, fast third of slow.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.37 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.91 / 0.75 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 94% / 17% / -2% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.29 |
| IC t-stat (Newey-West, 10 lags) | 0.81 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 0.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.76 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.33 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -1.61 |
| annual return, net of 5 bps | 0.14% |
| daily turnover | 23.5% |
| cost-model cost a year | 11.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.06% / 1.28% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.82 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.69 | 0.70 |
| residual Sharpe after momentum and reversal | 0.37 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.87 |
| rank IC x 100 | 0.08 | 0.15 |
| IC t-stat | 0.81 | 1.27 |
| P&L t-stat, gross, unsmoothed | 1.76 | 1.94 |
| Sharpe, gross, best-net half-life | 0.65 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | 0.09 |
| best-net half-life | 10 | 10 |
| style R² | 0.52 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.84 | **0.37** | -0.07 | 1.22 | 0.80 |
| unsmoothed (h0) | 0.69 | 0.12 | -0.02 | 1.03 | 0.66 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.34 | 0.03 | -0.06 | 0.04 | 0.20 | -0.23 | -0.62 | -0.01 | -0.27 | 0.13 | 0.24 | 0.13 | 0.15 | -0.01 | 0.52 | -0.89 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.36 | 0.69 | -6.48% | 9.52% | 75.6% |
| 2 | -0.33 | 0.84 | -1.69% | 5.74% | 45.6% |
| 5 | -0.06 | 0.77 | -0.28% | 4.00% | 31.8% |
| 10 | 0.03 | 0.65 | 0.14% | 2.96% | 23.5% |
| 20 | -0.08 | 0.39 | -0.42% | 2.18% | 17.3% |
| 40 | -0.27 | 0.09 | -1.44% | 1.66% | 13.2% |
| 60 | -0.37 | -0.05 | -1.99% | 1.46% | 11.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.07 | -0.04 | -0.06 | -0.03 | 0.02 | -0.05 | -0.15 | -0.07 | -0.00 | 0.10 | 0.05 | 0.01 | -0.04 | -0.09 | -0.09 | 0.03 | -0.01 | -0.06 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.45 | 2.73 | 0.58 | 3.07 | -0.72 | 2.50 | 1.59 |
| 2013 | 0.46 | 1.56 | -0.74 | 1.17 | -2.87 | -0.28 | -1.36 |
| 2014 | -0.17 | 0.29 | -1.20 | -0.32 | -3.05 | -0.70 | -1.41 |
| 2015 | 0.06 | 0.16 | -1.23 | 0.32 | -2.33 | -0.25 | -0.92 |
| 2016 | -0.29 | -0.42 | -1.96 | -0.33 | -3.10 | 0.65 | -0.15 |
| 2017 | 0.14 | 1.40 | -0.53 | 0.62 | -2.78 | 1.39 | 0.40 |
| 2018 | 0.32 | 1.85 | -0.12 | 2.49 | -0.73 | 0.39 | -0.66 |
| 2019 | -0.63 | -0.55 | -2.27 | -1.20 | -4.22 | 0.61 | -0.29 |
| 2020 | 0.53 | 1.76 | 1.19 | 2.02 | 1.04 | 1.35 | 1.03 |
| 2021 | -0.08 | 0.58 | -0.28 | -0.43 | -1.97 | 0.79 | 0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.84

- Top 1% of name-days: 94% of the gross P&L (17% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 4.38% against 4.31%).
- Against the market: long side 2.46% a year (Sharpe 0.47), short side 1.84% (Sharpe 0.46; positive = its names lagged the market); long share 57%. Raw: long 10.33%, short -6.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 1.26% | 0.65 | 0.25 |
| mid | 40% | 1.71% | 0.73 | 0.40 |
| high | 31% | 1.34% | 0.56 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.114% | -2.7% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.095% | -2.2% | 2014 |
| SGMS@2004-01-02 | SGMS | -0.087% | -2.0% | 2517 |
| UNFI@2004-01-02 | UNFI | -0.086% | -2.0% | 1850 |
| INSM@2004-01-02 | INSM | 0.078% | 1.8% | 2055 |
| MGNX@2013-10-10 | MGNX | 0.077% | 1.8% | 1742 |
| UAUA@2006-02-02 | UAL | 0.071% | 1.7% | 2338 |
| INHX@2004-06-04 |  | 0.067% | 1.6% | 40 |
| GTHX@2017-05-17 | GTHX | -0.067% | -1.5% | 861 |
| CHRS@2014-11-06 | CHRS | 0.066% | 1.5% | 1491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00315 | 281.1% | -0.8863% | -2.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00482 | 134.8% | -0.6504% | -1.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00455 | 140.1% | 0.6382% | 1.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00471 | 112.4% | -0.5292% | -1.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00253 | 199.7% | -0.5044% | -1.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00294 | 170.8% | 0.5019% | 1.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00489 | 95.2% | -0.4660% | -1.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00359 | 119.6% | 0.4293% | 1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00291 | 145.0% | 0.4215% | 1.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00442 | 92.7% | -0.4097% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.69

- Top 1% of name-days: 71% of the gross P&L (11% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 3.29% against 3.29%).
- Against the market: long side 1.71% a year (Sharpe 0.33), short side 1.58% (Sharpe 0.39; positive = its names lagged the market); long share 52%. Raw: long 9.59%, short -6.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 1.27% | 0.68 | 0.25 |
| mid | 35% | 1.14% | 0.50 | 0.40 |
| high | 27% | 0.88% | 0.41 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.150% | -4.5% | 2284 |
| AVII@2004-01-02 | SRPT | -0.117% | -3.5% | 2197 |
| ICPT@2012-10-11 | ICPT | -0.106% | -3.2% | 1984 |
| PBYI@2012-10-19 | PBYI | 0.094% | 2.9% | 1906 |
| SGMS@2004-01-02 | SGMS | -0.078% | -2.4% | 2078 |
| UNFI@2004-01-02 | UNFI | -0.073% | -2.2% | 1566 |
| CAKE@2004-01-02 | CAKE | 0.070% | 2.1% | 896 |
| RAD@2004-01-02 | RAD | -0.069% | -2.1% | 1376 |
| XONE@2013-02-07 |  | -0.069% | -2.1% | 1184 |
| INSM@2004-01-02 | INSM | 0.069% | 2.1% | 1548 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00278 | 281.1% | -0.7803% | -2.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00262 | 295.4% | 0.7734% | 2.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00266 | 193.5% | 0.5149% | 1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00206 | 230.9% | -0.4755% | -1.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00262 | 172.2% | 0.4516% | 1.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00334 | 134.8% | -0.4498% | -1.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00306 | 140.1% | 0.4293% | 1.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00350 | 121.7% | 0.4260% | 1.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00447 | 95.2% | -0.4259% | -1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00284 | 145.0% | 0.4112% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.02 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **20,344**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
