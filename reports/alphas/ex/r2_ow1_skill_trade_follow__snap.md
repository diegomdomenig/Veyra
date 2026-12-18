# r2_ow1_skill_trade_follow__snap

13F trades of active filers (10-500 positions) weighted by point-in-time trade skill (SKT: buys minus sells, sector-relative return over the quarter after disclosure); SNAP clock: quarter frozen at S(q) until S(q+1) (variant b).

Family OW, catalogue idea OW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.48 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.37 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 33% / 18% / 2% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.75 |
| IC t-stat (Newey-West, 10 lags) | 2.31 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 2.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.29 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.18 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.93 |
| annual return, net of 5 bps | -0.23% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.16% / 0.38% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.14 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.41 | 0.14 |
| residual Sharpe after momentum and reversal | 0.48 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.09 |
| rank IC x 100 | 0.11 | 0.05 |
| IC t-stat | 2.31 | 0.99 |
| P&L t-stat, gross, unsmoothed | 1.29 | 0.46 |
| Sharpe, gross, best-net half-life | 0.38 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.37 |
| best-net half-life | 2 | 2 |
| style R² | 0.03 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.41 | **0.48** | -0.02 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.41 | 0.48 | -0.02 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.03 | -0.08 | 0.04 | -0.01 | -0.02 | -0.05 | 0.09 | -0.05 | 0.01 | 0.04 | 0.01 | 0.05 | 0.04 | -0.07 | 0.03 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.18 | 0.41 | -0.27% | 0.63% | 5.0% |
| 2 | -0.15 | 0.38 | -0.23% | 0.55% | 4.3% |
| 5 | -0.23 | 0.27 | -0.35% | 0.51% | 4.1% |
| 10 | -0.33 | 0.16 | -0.49% | 0.48% | 3.8% |
| 20 | -0.43 | 0.03 | -0.64% | 0.44% | 3.5% |
| 40 | -0.48 | -0.05 | -0.72% | 0.40% | 3.1% |
| 60 | -0.48 | -0.08 | -0.74% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.11 | 0.11 | 0.11 | 0.12 | 0.10 | 0.10 | 0.09 | 0.10 | 0.08 | 0.08 | 0.07 | 0.08 | 0.08 | 0.08 | 0.07 | 0.06 | 0.08 | 0.09 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.26 | -0.22 | -0.91 | -0.22 | -0.91 | 0.01 | -0.62 |
| 2013 | 0.15 | 2.02 | 1.39 | 2.02 | 1.39 | 1.96 | 1.40 |
| 2014 | 0.35 | 1.46 | 0.79 | 1.46 | 0.79 | 1.53 | 0.93 |
| 2015 | 0.20 | -0.95 | -1.55 | -0.95 | -1.55 | -1.09 | -1.64 |
| 2016 | 0.01 | -0.73 | -1.36 | -0.73 | -1.36 | -0.73 | -1.30 |
| 2017 | -0.25 | -1.59 | -2.16 | -1.59 | -2.16 | -1.44 | -1.99 |
| 2018 | 0.24 | 1.37 | 0.73 | 1.37 | 0.73 | 1.45 | 0.87 |
| 2019 | 0.03 | -0.08 | -0.67 | -0.08 | -0.67 | -0.11 | -0.63 |
| 2020 | 0.22 | 1.26 | 0.74 | 1.26 | 0.74 | 1.06 | 0.59 |
| 2021 | 0.42 | 1.20 | 0.72 | 1.20 | 0.72 | 1.00 | 0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.41

- Top 1% of name-days: 33% of the gross P&L (18% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.52% against 0.61%).
- Against the market: long side 0.18% a year (Sharpe 0.12), short side 0.41% (Sharpe 0.25; positive = its names lagged the market); long share 30%. Raw: long 8.03%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -39% | -0.24% | -0.24 | 0.34 |
| mid | 96% | 0.59% | 0.60 | 0.37 |
| high | 43% | 0.27% | 0.34 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.069% | 11.3% | 985 |
| CSIQ@2006-11-09 | CSIQ | -0.059% | -9.7% | 2142 |
| GPAC@2015-10-29 | PRPL | -0.058% | -9.4% | 442 |
| CD@2004-01-02 | CAR | 0.053% | 8.6% | 2517 |
| GME@2004-01-02 | GME | 0.050% | 8.2% | 2285 |
| IRTC@2016-10-20 | IRTC | -0.049% | -8.0% | 1048 |
| INSM@2004-01-02 | INSM | 0.048% | 7.8% | 2055 |
| ALLK@2018-07-19 | ALLK | 0.045% | 7.4% | 610 |
| LJPC@2004-01-02 | LJPC | -0.043% | -6.9% | 652 |
| PRTA@2012-12-21 | PRTA | -0.041% | -6.8% | 1911 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00247 | 110.5% | 0.2730% | 4.5% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00234 | 103.9% | 0.2427% | 4.0% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00214 | 109.7% | -0.2345% | -3.8% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00244 | 95.9% | 0.2344% | 3.8% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00247 | 92.5% | -0.2280% | -3.7% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00260 | 87.3% | 0.2265% | 3.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00173 | 130.4% | -0.2257% | -3.7% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00242 | 85.3% | 0.2063% | 3.4% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00221 | 92.8% | 0.2051% | 3.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00191 | 103.9% | 0.1980% | 3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.17 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **15,808**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
