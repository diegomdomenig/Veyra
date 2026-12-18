# r2_nw19_news_day_momentum__ctrl_cov

Control: z of the share of news days in rows t-252 .. t-22 within size half (news coverage, long the covered names).

Family NW, catalogue idea NW19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.42 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.27 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 389% / 17% / 116% |
| rank IC (1 session ahead), mean | -0.0032 |
| IC information ratio, annualised | -1.03 |
| IC t-stat (Newey-West, 10 lags) | -3.20 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0032 / -3.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.78 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.09 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 0.20% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.73% / 0.06% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.63.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.19 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.28 | 0.15 |
| residual Sharpe after momentum and reversal | 0.42 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.17 |
| rank IC x 100 | -0.32 | -0.24 |
| IC t-stat | -3.20 | -2.52 |
| P&L t-stat, gross, unsmoothed | 0.78 | 0.46 |
| Sharpe, gross, best-net half-life | 0.33 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | 0.00 |
| best-net half-life | 60 | 60 |
| style R² | 0.36 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.33 | **0.42** | -0.08 | -0.01 | 0.03 |
| unsmoothed (h0) | 0.28 | 0.34 | -0.11 | 0.02 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.01 | 0.17 | -0.26 | 0.30 | 0.32 | -0.15 | 0.04 | -0.13 | -0.23 | -0.01 | 0.00 | -0.18 | -0.08 | 0.05 | 0.36 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.28 | -0.33% | 0.78% | 6.2% |
| 2 | -0.07 | 0.23 | -0.18% | 0.52% | 4.1% |
| 5 | -0.02 | 0.25 | -0.04% | 0.43% | 3.4% |
| 10 | -0.05 | 0.20 | -0.14% | 0.38% | 3.0% |
| 20 | -0.05 | 0.19 | -0.12% | 0.35% | 2.8% |
| 40 | 0.02 | 0.26 | 0.05% | 0.33% | 2.6% |
| 60 | 0.09 | 0.33 | 0.20% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.32 | -0.31 | -0.32 | -0.31 | -0.32 | -0.32 | -0.34 | -0.34 | -0.34 | -0.34 | -0.35 | -0.37 | -0.38 | -0.38 | -0.38 | -0.39 | -0.38 | -0.37 | -0.37 | -0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.45 | -0.08 | -0.33 | -0.10 | -0.54 | -0.08 | -0.33 |
| 2013 | 0.67 | 3.48 | 3.17 | 3.53 | 2.93 | 3.48 | 3.17 |
| 2014 | -0.11 | -1.07 | -1.44 | -0.60 | -1.24 | -1.07 | -1.44 |
| 2015 | 0.12 | 0.35 | 0.05 | 0.04 | -0.40 | 0.35 | 0.05 |
| 2016 | -0.44 | -1.27 | -1.51 | -1.32 | -1.72 | -1.27 | -1.51 |
| 2017 | -0.88 | -0.59 | -0.86 | -1.26 | -1.71 | -0.59 | -0.86 |
| 2018 | -0.36 | 1.45 | 1.17 | 0.79 | 0.31 | 1.45 | 1.17 |
| 2019 | -0.65 | -0.05 | -0.30 | -0.49 | -0.91 | -0.05 | -0.30 |
| 2020 | -0.51 | 1.47 | 1.24 | 2.25 | 1.88 | 1.47 | 1.24 |
| 2021 | -0.54 | -0.15 | -0.31 | 0.02 | -0.25 | -0.15 | -0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.33

- Top 1% of name-days: 389% of the gross P&L (17% of the absolute contributions); top 10 names: 116%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.62% against 0.77%).
- Against the market: long side 0.73% a year (Sharpe 0.30), short side 0.06% (Sharpe 0.03; positive = its names lagged the market); long share 93%. Raw: long 8.58%, short -7.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 0.49% | 0.45 | 0.16 |
| mid | -25% | -0.19% | -0.16 | 0.31 |
| high | 61% | 0.47% | 0.26 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.152% | 19.8% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.128% | 16.6% | 2517 |
| AVII@2004-01-02 | SRPT | 0.113% | 14.7% | 2328 |
| MSFT@2004-01-02 | MSFT | 0.112% | 14.6% | 2517 |
| AAPL@2004-01-02 | AAPL | 0.107% | 13.9% | 2517 |
| MNK@2013-07-01 | MNK | -0.104% | -13.5% | 1302 |
| AMZN@2004-01-02 | AMZN | 0.096% | 12.5% | 2517 |
| TASR@2004-01-02 | AXON | 0.095% | 12.4% | 2266 |
| FB@2012-05-18 | FB | 0.095% | 12.4% | 2162 |
| AMD@2004-01-02 | AMD | 0.094% | 12.3% | 1532 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00181 | 295.4% | -0.5354% | -7.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00388 | 112.4% | 0.4358% | 5.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00343 | 120.1% | 0.4114% | 5.4% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00426 | -81.4% | -0.3470% | -4.5% | yes |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | 0.00480 | -71.0% | -0.3406% | -4.4% |  |
| 2020-03-26 | TLRY@2018-07-19 | TLRY | 0.00570 | 56.7% | 0.3233% | 4.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00188 | 168.1% | 0.3166% | 4.1% |  |
| 2020-03-19 | TLRY@2018-07-19 | TLRY | 0.00563 | 55.9% | 0.3146% | 4.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00194 | 145.0% | -0.2807% | -3.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00121 | 230.9% | 0.2803% | 3.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.28

- Top 1% of name-days: 444% of the gross P&L (17% of the absolute contributions); top 10 names: 129%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.70% against 0.70%).
- Against the market: long side 0.73% a year (Sharpe 0.27), short side -0.01% (Sharpe -0.01; positive = its names lagged the market); long share 101%. Raw: long 8.58%, short -7.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 0.31% | 0.29 | 0.13 |
| mid | -12% | -0.08% | -0.07 | 0.30 |
| high | 67% | 0.47% | 0.26 | 0.57 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.158% | 22.5% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.133% | 18.9% | 2517 |
| AVII@2004-01-02 | SRPT | 0.128% | 18.3% | 2328 |
| MNK@2013-07-01 | MNK | -0.120% | -17.0% | 1302 |
| MSFT@2004-01-02 | MSFT | 0.115% | 16.4% | 2517 |
| AAPL@2004-01-02 | AAPL | 0.112% | 16.0% | 2517 |
| FB@2012-05-18 | FB | 0.100% | 14.1% | 2162 |
| AMZN@2004-01-02 | AMZN | 0.099% | 14.0% | 2517 |
| AMD@2004-01-02 | AMD | 0.093% | 13.2% | 1532 |
| NVAX@2004-01-02 | NVAX | 0.092% | 13.0% | 985 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00156 | 295.4% | -0.4617% | -6.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00367 | 112.4% | 0.4122% | 5.9% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | 0.00557 | -71.0% | -0.3953% | -5.6% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00441 | -81.4% | -0.3588% | -5.1% | yes |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00483 | 73.9% | 0.3565% | 5.1% |  |
| 2020-03-26 | TLRY@2018-07-19 | TLRY | 0.00575 | 56.7% | 0.3262% | 4.6% |  |
| 2020-03-19 | TLRY@2018-07-19 | TLRY | 0.00582 | 55.9% | 0.3251% | 4.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00151 | 193.5% | -0.2916% | -4.1% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00426 | -64.0% | -0.2724% | -3.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00256 | 103.9% | -0.2665% | -3.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | -0.28 | -0.28 |

## Trials

Trials in this window, every evaluation counted: **70,478**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
