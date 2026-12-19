# r2_fc31_cfo_resid_10q__small

The main in the smaller half by market cap (previous session); other names neutral.

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.69 / 0.69 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.72 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -0% / 24% / 4% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 1.60 |
| IC t-stat (Newey-West, 10 lags) | 4.68 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0088 / 4.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.26 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | -0.36% |
| daily turnover | 4.0% |
| cost-model cost a year | 2.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / -0.08% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.17 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.69 | 0.14 |
| residual Sharpe after momentum and reversal | 0.69 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.21 |
| rank IC x 100 | 0.23 | 0.20 |
| IC t-stat | 4.68 | 3.91 |
| P&L t-stat, gross, unsmoothed | 2.18 | 0.46 |
| Sharpe, gross, best-net half-life | 0.16 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.69 | **0.69** | 0.08 | -0.05 | 0.01 |
| unsmoothed (h0) | 0.69 | 0.69 | 0.08 | -0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.04 | 0.02 | 0.01 | -0.04 | -0.03 | 0.23 | 0.04 | 0.05 | 0.01 | -0.08 | -0.08 | -0.02 | -0.06 | 0.15 | 0.08 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.26 | 0.69 | -1.12% | 3.82% | 30.3% |
| 2 | -0.43 | 0.24 | -1.59% | 2.24% | 17.8% |
| 5 | -0.55 | 0.08 | -1.38% | 1.35% | 10.7% |
| 10 | -0.48 | 0.05 | -1.01% | 0.87% | 6.9% |
| 20 | -0.34 | 0.04 | -0.79% | 0.63% | 5.0% |
| 40 | -0.18 | 0.15 | -0.43% | 0.53% | 4.2% |
| 60 | -0.15 | 0.16 | -0.36% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.13 | 0.13 | 0.12 | 0.09 | 0.08 | 0.11 | 0.11 | 0.10 | 0.12 | 0.07 | 0.08 | 0.08 | 0.08 | 0.09 | 0.11 | 0.11 | 0.07 | 0.06 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | -0.17 | -0.81 | -0.17 | -0.81 | 0.02 | -0.16 |
| 2013 | 0.27 | 0.13 | -1.15 | 0.13 | -1.15 | 1.61 | 1.19 |
| 2014 | 0.25 | 0.18 | -0.97 | 0.18 | -0.97 | -0.55 | -0.95 |
| 2015 | 0.39 | 1.19 | 0.15 | 1.19 | 0.15 | 1.51 | 1.08 |
| 2016 | 0.28 | 0.51 | -0.41 | 0.51 | -0.41 | 0.24 | -0.12 |
| 2017 | 0.41 | 1.66 | 0.64 | 1.66 | 0.64 | 0.11 | -0.28 |
| 2018 | 0.13 | 0.37 | -0.75 | 0.37 | -0.75 | 1.72 | 1.34 |
| 2019 | 0.29 | 2.16 | 1.28 | 2.16 | 1.28 | -0.10 | -0.47 |
| 2020 | 0.01 | -0.27 | -1.02 | -0.27 | -1.02 | -2.52 | -2.84 |
| 2021 | 0.20 | 1.09 | 0.09 | 1.09 | 0.09 | 1.21 | 0.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.69

- Top 1% of name-days: -0% of the gross P&L (24% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 2.98% against 2.93%).
- Against the market: long side 2.35% a year (Sharpe 0.55), short side 0.58% (Sharpe 0.13; positive = its names lagged the market); long share 80%. Raw: long 9.48%, short -6.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 111% | 3.26% | 0.94 | 0.56 |
| mid | -18% | -0.52% | -0.19 | 0.31 |
| high | 6% | 0.19% | 0.13 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RAD@2004-01-02 | RAD | 0.357% | 12.2% | 132 |
| SHLM@2004-01-02 | SHLM | -0.316% | -10.8% | 377 |
| AIR@2004-01-02 | AIR | 0.275% | 9.4% | 628 |
| RECN@2004-01-02 | RGP | 0.246% | 8.4% | 574 |
| EXPR@2010-05-13 | EXPR | -0.225% | -7.7% | 463 |
| SCHN@2004-01-02 | SCHN | -0.214% | -7.3% | 465 |
| CTRN@2005-05-18 | CTRN | 0.212% | 7.2% | 578 |
| AMBA@2012-10-10 | AMBA | -0.206% | -7.0% | 516 |
| FRAN@2011-07-22 | FRAN | -0.193% | -6.6% | 421 |
| ATU@2004-01-02 | EPAC | 0.189% | 6.4% | 645 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.02807 | 81.1% | -2.2756% | -7.8% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | 0.07098 | 24.8% | 1.7611% | 6.0% |  |
| 2020-04-17 | LE@2014-04-07 | LE | 0.07649 | 18.8% | 1.4414% | 4.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00829 | 151.2% | 1.2535% | 4.3% |  |
| 2015-10-15 | TCS@2013-11-01 | TCS | -0.11485 | 9.0% | -1.0358% | -3.5% |  |
| 2020-04-17 | GCO@2004-01-02 | GCO | -0.04934 | 20.2% | -0.9978% | -3.4% |  |
| 2020-06-30 | CTRN@2005-05-18 | CTRN | 0.03664 | 27.1% | 0.9925% | 3.4% |  |
| 2018-01-05 | FRAN@2011-07-22 | FRAN | -0.04798 | -20.7% | 0.9916% | 3.4% |  |
| 2015-10-28 | CAB@2004-06-25 | CAB | 0.05596 | 17.5% | 0.9778% | 3.3% |  |
| 2015-10-12 | TCS@2013-11-01 | TCS | -0.13936 | 7.0% | -0.9720% | -3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.45 | 0.06 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **74,097**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
