# r2_ow1_skill_trade_follow__aum

13F trades of active filers (10-500 positions) weighted by point-in-time trade skill (SKT: buys minus sells, sector-relative return over the quarter after disclosure); trades as a share of the filer's book (conviction).

Family OW, catalogue idea OW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.23** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.35 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.30 / 0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 37% / 17% / 4% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.12 |
| IC t-stat (Newey-West, 10 lags) | -0.37 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.52 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.41 |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | -0.49% |
| daily turnover | 4.1% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.11% / 0.15% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.45.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | -0.31 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | 0.16 | -0.34 |
| residual Sharpe after momentum and reversal | 0.35 | -0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.30 | -0.23 |
| rank IC x 100 | -0.03 | -0.05 |
| IC t-stat | -0.37 | -0.88 |
| P&L t-stat, gross, unsmoothed | 0.52 | -1.04 |
| Sharpe, gross, best-net half-life | 0.23 | -0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 | -0.62 |
| best-net half-life | 10 | 40 |
| style R² | 0.05 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.23 | **0.35** | -0.03 | -0.03 | 0.02 |
| unsmoothed (h0) | 0.16 | 0.24 | -0.04 | -0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.02 | -0.07 | -0.02 | 0.06 | -0.09 | -0.11 | 0.11 | -0.14 | -0.02 | 0.05 | 0.05 | 0.06 | 0.07 | -0.09 | 0.05 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.89 | 0.16 | -1.09% | 1.05% | 8.3% |
| 2 | -0.61 | 0.18 | -0.75% | 0.71% | 5.7% |
| 5 | -0.49 | 0.21 | -0.59% | 0.59% | 4.7% |
| 10 | -0.41 | 0.23 | -0.49% | 0.52% | 4.1% |
| 20 | -0.42 | 0.16 | -0.51% | 0.45% | 3.6% |
| 40 | -0.51 | 0.01 | -0.63% | 0.39% | 3.1% |
| 60 | -0.53 | -0.04 | -0.65% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.03 | -0.02 | -0.01 | -0.00 | 0.02 | 0.00 | -0.03 | -0.01 | 0.01 | 0.04 | 0.03 | 0.02 | 0.02 | 0.01 | 0.05 | 0.03 | 0.01 | 0.01 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | 0.65 | -0.01 | 0.65 | -0.59 | 0.65 | -0.01 |
| 2013 | -0.10 | -0.15 | -0.91 | 0.15 | -1.24 | -0.15 | -0.91 |
| 2014 | 0.40 | 0.35 | -0.40 | 0.07 | -1.12 | 0.35 | -0.40 |
| 2015 | -0.09 | -1.16 | -1.90 | -1.01 | -2.26 | -1.16 | -1.90 |
| 2016 | -0.17 | -0.40 | -1.05 | -0.98 | -2.04 | -0.40 | -1.05 |
| 2017 | -0.36 | -0.54 | -1.28 | -0.77 | -2.02 | -0.54 | -1.28 |
| 2018 | -0.18 | -0.24 | -0.90 | -0.48 | -1.55 | -0.24 | -0.90 |
| 2019 | -0.41 | 1.93 | 1.33 | 1.94 | 0.98 | 1.93 | 1.33 |
| 2020 | -0.09 | 0.15 | -0.39 | 0.04 | -0.81 | 0.15 | -0.39 |
| 2021 | 0.83 | 1.10 | 0.56 | 1.30 | 0.46 | 1.10 | 0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.23

- Top 1% of name-days: 37% of the gross P&L (17% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.35% against 0.28%).
- Against the market: long side 0.11% a year (Sharpe 0.08), short side 0.15% (Sharpe 0.10; positive = its names lagged the market); long share 42%. Raw: long 7.97%, short -7.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 203% | 0.56% | 0.48 | 0.17 |
| mid | -79% | -0.22% | -0.26 | 0.27 |
| high | -24% | -0.07% | -0.06 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MSFT@2004-01-02 | MSFT | 0.047% | 17.1% | 2517 |
| FCEL@2004-01-02 | FCEL | 0.039% | 14.2% | 273 |
| SPWRA@2008-09-30 | SPWR | -0.038% | -13.8% | 2331 |
| HAL@2004-01-02 | HAL | 0.038% | 13.8% | 2517 |
| MELI@2007-08-10 | MELI | -0.037% | -13.3% | 2517 |
| PINS@2019-04-18 | PINS | -0.036% | -13.0% | 442 |
| VLO@2004-01-02 | VLO | -0.034% | -12.3% | 2517 |
| APC@2004-01-02 |  | 0.033% | 12.1% | 1929 |
| RCPT@2013-05-09 |  | -0.033% | -12.0% | 337 |
| IPOA@2017-09-29 | SPCE | 0.032% | 11.8% | 545 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-07 | LXFT@2013-06-26 | LXFT | -0.00275 | 82.0% | -0.2257% | -8.2% |  |
| 2020-03-26 | TLRY@2018-07-19 | TLRY | 0.00362 | 56.7% | 0.2056% | 7.5% |  |
| 2020-03-19 | TLRY@2018-07-19 | TLRY | 0.00352 | 55.9% | 0.1969% | 7.2% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.00294 | -61.3% | 0.1800% | 6.6% |  |
| 2018-10-22 | ARII@2006-01-20 | ARII | -0.00342 | 51.2% | -0.1751% | -6.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00196 | 87.0% | 0.1708% | 6.2% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00199 | -85.4% | -0.1698% | -6.2% | yes |
| 2016-05-16 | ANAC@2010-11-24 | ANAC | 0.00281 | 57.2% | 0.1607% | 5.8% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00203 | 74.6% | -0.1517% | -5.5% |  |
| 2020-03-09 | PETD@2004-01-02 | PDCE | -0.00305 | -48.2% | 0.1469% | 5.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.16

- Top 1% of name-days: 69% of the gross P&L (17% of the absolute contributions); top 10 names: 99%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.26% against 0.20%).
- Against the market: long side 0.02% a year (Sharpe 0.01), short side 0.18% (Sharpe 0.12; positive = its names lagged the market); long share 8%. Raw: long 7.87%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 236% | 0.47% | 0.41 | 0.17 |
| mid | -142% | -0.29% | -0.35 | 0.26 |
| high | 6% | 0.01% | 0.01 | 0.57 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FCEL@2004-01-02 | FCEL | 0.054% | 26.6% | 273 |
| FCX@2004-01-02 | FCX | 0.052% | 25.7% | 2497 |
| MSFT@2004-01-02 | MSFT | 0.046% | 22.7% | 2517 |
| IPOA@2017-09-29 | SPCE | 0.045% | 22.5% | 545 |
| APC@2004-01-02 |  | 0.040% | 19.9% | 1929 |
| SHOP@2015-05-21 | SHOP | -0.037% | -18.3% | 1407 |
| HAL@2004-01-02 | HAL | 0.036% | 17.9% | 2517 |
| IP@2004-01-02 | IP | -0.035% | -17.6% | 2517 |
| PCG@2004-01-02 | PCG | -0.034% | -16.8% | 2517 |
| AMGN@2004-01-02 | AMGN | 0.034% | 16.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-07 | LXFT@2013-06-26 | LXFT | -0.00276 | 82.0% | -0.2259% | -11.2% |  |
| 2020-03-26 | TLRY@2018-07-19 | TLRY | 0.00379 | 56.7% | 0.2151% | 10.7% |  |
| 2020-03-19 | TLRY@2018-07-19 | TLRY | 0.00384 | 55.9% | 0.2144% | 10.7% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00260 | 74.6% | -0.1940% | -9.6% |  |
| 2018-10-22 | ARII@2006-01-20 | ARII | -0.00333 | 51.2% | -0.1703% | -8.5% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.00263 | -61.3% | 0.1614% | 8.0% |  |
| 2016-05-16 | ANAC@2010-11-24 | ANAC | 0.00280 | 57.2% | 0.1599% | 7.9% |  |
| 2021-03-09 | FCEL@2004-01-02 | FCEL | -0.00759 | 20.7% | -0.1569% | -7.8% |  |
| 2020-03-09 | PETD@2004-01-02 | PDCE | -0.00271 | -48.2% | 0.1308% | 6.5% |  |
| 2018-02-06 | LTRPA@2014-08-28 | LTRPA | 0.00649 | 20.0% | 0.1298% | 6.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | 0.06 | 0.00 |

## Trials

Trials in this window, every evaluation counted: **15,962**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
