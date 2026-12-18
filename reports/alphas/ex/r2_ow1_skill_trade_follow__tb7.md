# r2_ow1_skill_trade_follow__tb7

13F trades of active filers (10-500 positions) weighted by point-in-time trade skill (SKT: buys minus sells, sector-relative return over the quarter after disclosure); skilled minus unskilled, terciles-ish: sk >= 0.7 vs <= 0.3.

Family OW, catalogue idea OW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.35 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.26 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 56% / 17% / -37% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.79 |
| IC t-stat (Newey-West, 10 lags) | 2.50 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 2.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.01 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.46 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -1.02 |
| annual return, net of 5 bps | -0.42% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.24% / 0.13% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.05 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.32 | 0.05 |
| residual Sharpe after momentum and reversal | 0.35 | 0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.26 | -0.02 |
| rank IC x 100 | 0.12 | 0.07 |
| IC t-stat | 2.50 | 1.39 |
| P&L t-stat, gross, unsmoothed | 1.01 | 0.16 |
| Sharpe, gross, best-net half-life | 0.27 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 | -0.48 |
| best-net half-life | 5 | 5 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.32 | **0.35** | -0.00 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.32 | 0.35 | -0.00 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.03 | -0.05 | 0.06 | -0.00 | 0.01 | -0.01 | 0.05 | -0.00 | 0.01 | -0.01 | -0.01 | 0.01 | -0.00 | -0.04 | 0.02 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.46 | 0.32 | -0.69% | 0.90% | 7.2% |
| 2 | -0.31 | 0.31 | -0.46% | 0.67% | 5.3% |
| 5 | -0.28 | 0.27 | -0.42% | 0.57% | 4.5% |
| 10 | -0.31 | 0.20 | -0.46% | 0.51% | 4.0% |
| 20 | -0.36 | 0.11 | -0.53% | 0.45% | 3.6% |
| 40 | -0.39 | 0.05 | -0.57% | 0.40% | 3.2% |
| 60 | -0.38 | 0.03 | -0.58% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.13 | 0.13 | 0.14 | 0.14 | 0.14 | 0.14 | 0.14 | 0.13 | 0.14 | 0.13 | 0.12 | 0.14 | 0.13 | 0.12 | 0.12 | 0.10 | 0.09 | 0.11 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.27 | -0.45 | -1.42 | -0.45 | -1.42 | -0.16 | -0.82 |
| 2013 | 0.20 | 2.45 | 1.55 | 2.45 | 1.55 | 2.54 | 1.92 |
| 2014 | 0.41 | 1.28 | 0.39 | 1.28 | 0.39 | 1.57 | 0.92 |
| 2015 | 0.07 | -1.49 | -2.33 | -1.49 | -2.33 | -1.46 | -2.05 |
| 2016 | 0.04 | -0.90 | -1.70 | -0.90 | -1.70 | -0.73 | -1.31 |
| 2017 | -0.19 | -1.33 | -2.14 | -1.33 | -2.14 | -1.18 | -1.77 |
| 2018 | 0.17 | 1.40 | 0.53 | 1.40 | 0.53 | 1.52 | 0.90 |
| 2019 | 0.17 | 0.38 | -0.34 | 0.38 | -0.34 | -0.18 | -0.70 |
| 2020 | 0.17 | 0.79 | 0.18 | 0.79 | 0.18 | 0.57 | 0.13 |
| 2021 | 0.42 | 0.95 | 0.28 | 0.95 | 0.28 | 0.46 | -0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.32

- Top 1% of name-days: 56% of the gross P&L (17% of the absolute contributions); top 10 names: -37%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.37% against 0.47%).
- Against the market: long side 0.32% a year (Sharpe 0.21), short side 0.13% (Sharpe 0.09; positive = its names lagged the market); long share 71%. Raw: long 8.17%, short -7.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -47% | -0.22% | -0.23 | 0.34 |
| mid | 71% | 0.33% | 0.34 | 0.37 |
| high | 76% | 0.35% | 0.46 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | 0.060% | 12.9% | 2517 |
| CSIQ@2006-11-09 | CSIQ | -0.058% | -12.4% | 2142 |
| NVAX@2004-01-02 | NVAX | 0.056% | 12.0% | 985 |
| GPAC@2015-10-29 | PRPL | -0.053% | -11.3% | 442 |
| PRTA@2012-12-21 | PRTA | -0.050% | -10.6% | 1911 |
| LJPC@2004-01-02 | LJPC | -0.048% | -10.2% | 652 |
| INSM@2004-01-02 | INSM | 0.046% | 9.8% | 2055 |
| PLAY@2014-10-10 | PLAY | -0.043% | -9.2% | 1574 |
| MWK@2019-06-12 | ATER | -0.043% | -9.1% | 169 |
| DEPO@2004-01-02 | ASRT | -0.042% | -9.0% | 1116 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00126 | 230.9% | 0.2917% | 6.2% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00243 | 103.9% | 0.2527% | 5.4% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00250 | 92.5% | -0.2313% | -5.0% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00235 | 95.9% | 0.2254% | 4.8% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00246 | 87.3% | 0.2149% | 4.6% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00238 | 85.3% | 0.2027% | 4.3% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00220 | -87.3% | 0.1925% | 4.1% | yes |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00173 | 110.5% | 0.1914% | 4.1% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00257 | -74.4% | -0.1908% | -4.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00180 | 103.9% | 0.1867% | 4.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.12 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **17,334**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
