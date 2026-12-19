# r2_nw71_busy_day_distraction__ern_ctrl

Post-hoc control for __ern: z[k] alone on the same earnings events.

Family NW, catalogue idea NW71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.44** |
| Sharpe, gross, unsmoothed | -0.57 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.30 / -0.42 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.47 / -0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -126% / 14% / 24% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.54 |
| IC t-stat (Newey-West, 10 lags) | 1.49 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | 0.11% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.11% / -0.25% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.51 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.57 | -0.53 |
| residual Sharpe after momentum and reversal | 0.30 | 0.70 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.54 |
| rank IC x 100 | 0.08 | 0.10 |
| IC t-stat | 1.49 | 1.64 |
| P&L t-stat, gross, unsmoothed | -1.73 | -1.57 |
| Sharpe, gross, best-net half-life | 0.44 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.58 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.44 | **0.30** | 0.33 | -0.02 | 0.59 |
| unsmoothed (h0) | -0.57 | -0.42 | 0.15 | -0.36 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.15 | 0.12 | 0.03 | -0.03 | -0.08 | 0.71 | 0.02 | 0.25 | 0.23 | -0.30 | -0.29 | -0.20 | -0.22 | 0.22 | 0.58 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.96 | -0.57 | -9.34% | 6.38% | 50.6% |
| 2 | -1.55 | -0.48 | -5.25% | 3.37% | 26.7% |
| 5 | -1.12 | -0.17 | -2.52% | 1.89% | 15.0% |
| 10 | -0.68 | 0.09 | -1.22% | 1.14% | 9.0% |
| 20 | -0.35 | 0.24 | -0.60% | 0.76% | 6.0% |
| 40 | -0.06 | 0.38 | -0.11% | 0.56% | 4.5% |
| 60 | 0.06 | 0.44 | 0.11% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.10 | 0.12 | 0.13 | 0.15 | 0.18 | 0.17 | 0.14 | 0.13 | 0.18 | 0.13 | 0.07 | 0.09 | 0.05 | 0.03 | 0.04 | 0.08 | 0.07 | 0.06 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.41 | 0.01 | -0.46 | -2.33 | -3.95 | 0.01 | -0.46 |
| 2013 | 0.07 | 1.70 | 1.16 | 1.03 | -0.85 | 1.70 | 1.16 |
| 2014 | 0.19 | 1.47 | 0.96 | 1.02 | -0.56 | 1.47 | 0.96 |
| 2015 | 0.26 | 0.91 | 0.47 | 1.09 | -0.64 | 0.91 | 0.47 |
| 2016 | 0.09 | -0.10 | -0.56 | 0.67 | -0.85 | -0.10 | -0.56 |
| 2017 | -0.08 | 0.78 | 0.35 | -2.07 | -3.69 | 0.78 | 0.35 |
| 2018 | 0.01 | 0.78 | 0.36 | -0.62 | -2.29 | 0.78 | 0.36 |
| 2019 | 0.21 | -0.61 | -0.99 | -1.57 | -3.16 | -0.61 | -0.99 |
| 2020 | 0.15 | -0.49 | -0.74 | -1.41 | -2.19 | -0.49 | -0.74 |
| 2021 | 0.35 | 1.39 | 1.04 | -0.64 | -1.87 | 1.39 | 1.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.44

- Top 1% of name-days: -126% of the gross P&L (14% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 0.90% against 0.86%).
- Against the market: long side 1.11% a year (Sharpe 0.84), short side -0.25% (Sharpe -0.23; positive = its names lagged the market); long share 129%. Raw: long 8.98%, short -8.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 0.41% | 0.44 | 0.33 |
| mid | 17% | 0.15% | 0.15 | 0.34 |
| high | 35% | 0.30% | 0.32 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGPI@2004-01-02 | MGPI | 0.042% | 4.9% | 1298 |
| APHA@2018-11-02 |  | 0.038% | 4.4% | 95 |
| ENPH@2012-03-30 | ENPH | 0.038% | 4.4% | 962 |
| CD@2004-01-02 | CAR | -0.035% | -4.1% | 2517 |
| NVDA@2004-01-02 | NVDA | 0.034% | 4.0% | 2517 |
| CLF@2004-01-02 | CLF | -0.032% | -3.7% | 2223 |
| UBNT@2011-10-14 | UI | 0.032% | 3.7% | 2300 |
| SODA@2010-11-03 |  | 0.031% | 3.6% | 1761 |
| ZS@2018-03-16 | ZS | 0.030% | 3.6% | 715 |
| HZNP@2011-07-28 | HZNP | 0.030% | 3.5% | 1965 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-16 | SGRY@2015-10-01 | SGRY | -0.00844 | -26.8% | 0.2260% | 2.6% |  |
| 2021-03-11 | VUZI@2015-01-28 | VUZI | 0.01029 | 20.5% | 0.2111% | 2.5% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00224 | -91.8% | -0.2060% | -2.4% | yes |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00136 | 146.0% | 0.1991% | 2.3% |  |
| 2019-08-05 | TENB@2018-07-26 | TENB | -0.02073 | -9.6% | 0.1988% | 2.3% |  |
| 2021-03-04 | VUZI@2015-01-28 | VUZI | 0.00867 | -22.9% | -0.1985% | -2.3% |  |
| 2013-06-04 | ET@2012-03-22 | ET | -0.00359 | 52.4% | -0.1881% | -2.2% |  |
| 2021-03-12 | AMRS@2010-09-28 | AMRS | 0.01274 | 14.6% | 0.1859% | 2.2% |  |
| 2021-02-11 | APHA@2018-11-02 | APHA | 0.00486 | -35.8% | -0.1741% | -2.0% |  |
| 2020-03-12 | SGRY@2015-10-01 | SGRY | -0.00799 | -20.9% | 0.1669% | 1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.57

- Top 1% of name-days: 91% of the gross P&L (25% of the absolute contributions); top 10 names: 66%.
- Returns clipped at ±30%: gross Sharpe -0.55 (return a year -2.50% against -2.72%).
- Against the market: long side -0.95% a year (Sharpe -0.24), short side -1.77% (Sharpe -0.42; positive = its names lagged the market); long share 35%. Raw: long 7.28%, short -10.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 89% | -2.43% | -0.80 | 0.29 |
| mid | 76% | -2.07% | -0.60 | 0.30 |
| high | -66% | 1.78% | 0.61 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SCS@2004-01-02 | SCS | -0.355% | 13.1% | 268 |
| SCVL@2004-01-02 | SCVL | -0.317% | 11.7% | 108 |
| RECN@2004-01-02 | RGP | -0.306% | 11.3% | 287 |
| GIII@2004-01-02 | GIII | -0.296% | 10.9% | 346 |
| ARCT@2017-11-16 | ARCT | -0.279% | 10.3% | 60 |
| LE@2014-04-07 | LE | 0.265% | -9.8% | 286 |
| PLCE@2004-01-02 | PLCE | -0.250% | 9.2% | 388 |
| AMBA@2012-10-10 | AMBA | 0.248% | -9.1% | 331 |
| REVG@2017-01-27 | REVG | -0.248% | 9.1% | 99 |
| FINL@2004-01-02 | FINL | -0.244% | 9.0% | 164 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-07 | ARCT@2017-11-16 | ARCT | -0.06876 | 35.6% | -2.4512% | 9.0% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.02844 | 85.2% | -2.4223% | 8.9% |  |
| 2021-01-13 | GME@2004-01-02 | GME | 0.02977 | 57.4% | 1.7087% | -6.3% |  |
| 2020-04-06 | VRNT@2004-01-02 | VRNT | -0.14412 | 11.2% | -1.6130% | 5.9% |  |
| 2020-06-24 | ABM@2004-01-02 | ABM | 0.22254 | -6.4% | -1.4286% | 5.3% |  |
| 2020-04-01 | SCVL@2004-01-02 | SCVL | 0.06959 | -20.3% | -1.4106% | 5.2% |  |
| 2013-03-20 | OMPI@2006-12-14 | OMPI | 0.04811 | 28.2% | 1.3566% | -5.0% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | 0.02483 | 51.2% | 1.2726% | -4.7% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | -0.05001 | 24.8% | -1.2408% | 4.6% |  |
| 2020-03-24 | DSW@2005-06-29 | DBI | -0.03284 | 33.5% | -1.1012% | 4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | 0.10 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **81,811**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
