# r2_in32_plan_stop__nxt

IN32: a 10b5-1 plan seller stops although the price is still good. Plan runner at month m: an officer or director (person) with 10b5-1 flagged sales (code S) in at least NEED of the SPAN months before m, as known at D = the 8th session of month m + 1; event at D if (i) no sale by the owner with a trade date in m is known by D, (ii) the owner is on the roster and holds at least 25% of the common stake held 6 months earlier, (iii) the close of D - 1 (log total return) is at or above the lowest close on the plan's sale dates of the 6 months before m; x = +1 per owner, 2 for CEO, CFO, COO, president or chair; score DEC(x, 60); 4 of 5 months; also no sale with a trade date in month m + 1 known by D (not resumed).

Family IN, catalogue idea IN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.31 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.53 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 173% / 22% / 98% |
| rank IC (1 session ahead), mean | -0.0025 |
| IC information ratio, annualised | -0.41 |
| IC t-stat (Newey-West, 10 lags) | -1.42 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0047 / -1.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 0.74% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.95% / -0.62% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.32 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.36 | 0.16 |
| residual Sharpe after momentum and reversal | 0.31 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.33 |
| rank IC x 100 | -0.25 | -0.26 |
| IC t-stat | -1.42 | -1.79 |
| P&L t-stat, gross, unsmoothed | 1.10 | 0.51 |
| Sharpe, gross, best-net half-life | 0.48 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.50 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.48 | **0.31** | 0.33 | 0.02 | 0.30 |
| unsmoothed (h0) | 0.36 | 0.19 | 0.34 | -0.01 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.09 | 0.21 | 0.05 | -0.02 | 0.06 | 0.49 | -0.04 | 0.48 | 0.00 | -0.39 | -0.38 | -0.37 | -0.36 | 0.38 | 0.50 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.03 | 0.36 | 0.07% | 0.70% | 5.5% |
| 2 | 0.09 | 0.37 | 0.26% | 0.53% | 4.2% |
| 5 | 0.11 | 0.36 | 0.31% | 0.45% | 3.5% |
| 10 | 0.10 | 0.34 | 0.29% | 0.40% | 3.2% |
| 20 | 0.13 | 0.36 | 0.36% | 0.36% | 2.9% |
| 40 | 0.22 | 0.44 | 0.61% | 0.33% | 2.6% |
| 60 | 0.27 | 0.48 | 0.74% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.25 | -0.27 | -0.27 | -0.28 | -0.30 | -0.30 | -0.30 | -0.29 | -0.28 | -0.29 | -0.29 | -0.28 | -0.29 | -0.29 | -0.29 | -0.29 | -0.29 | -0.28 | -0.28 | -0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 0.20 | -0.09 | -0.58 | -1.00 | 0.20 | -0.09 |
| 2013 | -0.29 | 0.77 | 0.43 | 1.20 | 0.68 | 0.77 | 0.43 |
| 2014 | -0.00 | 1.42 | 1.20 | 1.62 | 1.27 | 1.42 | 1.20 |
| 2015 | -0.70 | 0.38 | 0.12 | 0.35 | -0.06 | 0.38 | 0.12 |
| 2016 | 0.55 | -2.14 | -2.37 | -1.16 | -1.51 | -2.14 | -2.37 |
| 2017 | -0.43 | 1.41 | 1.14 | 0.82 | 0.46 | 1.41 | 1.14 |
| 2018 | -0.82 | 1.81 | 1.60 | 0.91 | 0.56 | 1.81 | 1.60 |
| 2019 | -0.90 | 0.08 | -0.13 | -0.21 | -0.54 | 0.08 | -0.13 |
| 2020 | -0.69 | 2.06 | 1.90 | 2.07 | 1.83 | 2.06 | 1.90 |
| 2021 | 0.70 | -1.28 | -1.45 | -1.46 | -1.73 | -1.28 | -1.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.48

- Top 1% of name-days: 173% of the gross P&L (22% of the absolute contributions); top 10 names: 98%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 1.36% against 1.30%).
- Against the market: long side 1.95% a year (Sharpe 0.52), short side -0.62% (Sharpe -0.35; positive = its names lagged the market); long share 146%. Raw: long 9.78%, short -8.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.47% | 0.49 | 0.26 |
| mid | -7% | -0.09% | -0.07 | 0.32 |
| high | 70% | 0.91% | 0.51 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.248% | 19.1% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.208% | 16.0% | 2014 |
| FB@2012-05-18 | FB | 0.130% | 10.0% | 2162 |
| CIEN@2004-01-02 | CIEN | 0.107% | 8.2% | 2517 |
| AMD@2004-01-02 | AMD | 0.106% | 8.1% | 1532 |
| CRM@2004-06-23 | CRM | 0.103% | 7.9% | 2517 |
| TWST@2018-10-31 | TWST | 0.098% | 7.5% | 464 |
| ILMN@2004-01-02 | ILMN | 0.094% | 7.2% | 2517 |
| ANET@2014-06-06 | ANET | 0.093% | 7.2% | 1660 |
| RUN@2015-08-05 | RUN | 0.090% | 6.9% | 1300 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00628 | 281.1% | 1.7664% | 13.6% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00630 | 61.6% | 0.3882% | 3.0% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | 0.00723 | 52.6% | 0.3806% | 2.9% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00510 | 55.4% | 0.2824% | 2.2% |  |
| 2020-03-19 | PFGC@2015-10-01 | PFGC | 0.00443 | 59.1% | 0.2620% | 2.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00087 | 295.4% | -0.2569% | -2.0% |  |
| 2018-12-24 | MB@2015-06-19 | MB | 0.00392 | 65.0% | 0.2547% | 2.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00124 | 199.7% | -0.2482% | -1.9% |  |
| 2018-11-12 | APTI@2016-09-23 | APTI | 0.00482 | 51.5% | 0.2481% | 1.9% |  |
| 2016-02-05 | LNKD@2011-05-19 | LNKD | 0.00553 | -43.6% | -0.2413% | -1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.36

- Top 1% of name-days: 322% of the gross P&L (29% of the absolute contributions); top 10 names: 138%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.94% against 1.02%).
- Against the market: long side 1.37% a year (Sharpe 0.33), short side -0.32% (Sharpe -0.16; positive = its names lagged the market); long share 130%. Raw: long 9.20%, short -8.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 0.58% | 0.48 | 0.25 |
| mid | -55% | -0.56% | -0.37 | 0.31 |
| high | 98% | 1.00% | 0.51 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.220% | 21.6% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.199% | 19.5% | 2014 |
| VRTX@2004-01-02 | VRTX | 0.175% | 17.2% | 2517 |
| AMD@2004-01-02 | AMD | 0.168% | 16.5% | 1532 |
| CIEN@2004-01-02 | CIEN | 0.125% | 12.3% | 2517 |
| ANET@2014-06-06 | ANET | 0.118% | 11.5% | 1660 |
| FB@2012-05-18 | FB | 0.109% | 10.7% | 2162 |
| CRM@2004-06-23 | CRM | 0.104% | 10.2% | 2517 |
| HTWR@2009-02-25 |  | 0.099% | 9.7% | 1175 |
| Z@2011-07-20 | Z | 0.094% | 9.2% | 2391 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00620 | 281.1% | 1.7439% | 17.1% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00751 | 92.8% | 0.6966% | 6.8% |  |
| 2012-02-09 | IRBT@2005-11-09 | IRBT | 0.01448 | -34.3% | -0.4963% | -4.9% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00674 | 72.9% | 0.4910% | 4.8% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00466 | 92.4% | 0.4311% | 4.2% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00720 | 55.4% | 0.3985% | 3.9% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | 0.00744 | 52.6% | 0.3915% | 3.8% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00622 | 61.6% | 0.3835% | 3.8% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.00611 | 61.9% | 0.3779% | 3.7% |  |
| 2017-08-08 | FGEN@2014-11-14 | FGEN | 0.00715 | 48.2% | 0.3445% | 3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | -0.18 | -0.43 |

## Trials

Trials in this window, every evaluation counted: **70,086**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
