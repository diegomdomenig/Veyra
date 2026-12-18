# r2_ow1_skill_trade_follow__late

13F trades of active filers (10-500 positions) weighted by point-in-time trade skill (SKT: buys minus sells, sector-relative return over the quarter after disclosure); skip the first 5 sessions after disclosure (copycat test).

Family OW, catalogue idea OW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.55 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.42 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 30% / 18% / 13% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 2.18 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 2.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.47 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.59 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -1.10 |
| annual return, net of 5 bps | -0.41% |
| daily turnover | 5.1% |
| cost-model cost a year | 1.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.18% / 0.27% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.26 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.47 | 0.26 |
| residual Sharpe after momentum and reversal | 0.55 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.19 |
| rank IC x 100 | 0.11 | 0.06 |
| IC t-stat | 2.18 | 1.15 |
| P&L t-stat, gross, unsmoothed | 1.47 | 0.82 |
| Sharpe, gross, best-net half-life | 0.32 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | -0.43 |
| best-net half-life | 5 | 5 |
| style R² | 0.03 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.47 | **0.55** | -0.02 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.47 | 0.55 | -0.02 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.03 | -0.08 | 0.04 | -0.00 | -0.01 | -0.05 | 0.10 | -0.05 | 0.01 | 0.04 | 0.02 | 0.06 | 0.03 | -0.08 | 0.03 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.59 | 0.47 | -0.89% | 1.35% | 10.7% |
| 2 | -0.32 | 0.42 | -0.47% | 0.85% | 6.7% |
| 5 | -0.27 | 0.32 | -0.41% | 0.65% | 5.1% |
| 10 | -0.35 | 0.18 | -0.52% | 0.54% | 4.3% |
| 20 | -0.46 | 0.02 | -0.69% | 0.47% | 3.7% |
| 40 | -0.51 | -0.07 | -0.77% | 0.41% | 3.3% |
| 60 | -0.51 | -0.09 | -0.78% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.11 | 0.11 | 0.12 | 0.11 | 0.12 | 0.11 | 0.12 | 0.11 | 0.10 | 0.07 | 0.08 | 0.09 | 0.11 | 0.09 | 0.10 | 0.08 | 0.07 | 0.06 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.29 | -0.16 | -1.48 | -0.16 | -1.48 | -0.02 | -0.71 |
| 2013 | 0.17 | 2.04 | 0.86 | 2.04 | 0.86 | 1.89 | 1.24 |
| 2014 | 0.38 | 1.60 | 0.44 | 1.60 | 0.44 | 1.67 | 0.98 |
| 2015 | 0.21 | -0.80 | -1.87 | -0.80 | -1.87 | -1.05 | -1.67 |
| 2016 | -0.03 | -1.05 | -2.15 | -1.05 | -2.15 | -0.86 | -1.50 |
| 2017 | -0.21 | -1.55 | -2.64 | -1.55 | -2.64 | -1.22 | -1.87 |
| 2018 | 0.16 | 1.21 | 0.03 | 1.21 | 0.03 | 1.40 | 0.74 |
| 2019 | 0.08 | 0.11 | -0.97 | 0.11 | -0.97 | -0.48 | -1.07 |
| 2020 | 0.23 | 1.28 | 0.40 | 1.28 | 0.40 | 0.76 | 0.26 |
| 2021 | 0.36 | 1.62 | 0.74 | 1.62 | 0.74 | 1.08 | 0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.47

- Top 1% of name-days: 30% of the gross P&L (18% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.60% against 0.71%).
- Against the market: long side 0.36% a year (Sharpe 0.24), short side 0.32% (Sharpe 0.20; positive = its names lagged the market); long share 53%. Raw: long 8.21%, short -7.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -42% | -0.30% | -0.30 | 0.34 |
| mid | 94% | 0.67% | 0.68 | 0.37 |
| high | 47% | 0.34% | 0.43 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.062% | 8.6% | 985 |
| GPAC@2015-10-29 | PRPL | -0.058% | -8.2% | 442 |
| GME@2004-01-02 | GME | 0.057% | 7.9% | 2285 |
| CSIQ@2006-11-09 | CSIQ | -0.053% | -7.4% | 2142 |
| IRTC@2016-10-20 | IRTC | -0.046% | -6.5% | 1048 |
| INGN@2014-02-14 | INGN | 0.046% | 6.5% | 1616 |
| ALLK@2018-07-19 | ALLK | 0.044% | 6.2% | 610 |
| INSM@2004-01-02 | INSM | 0.043% | 6.1% | 2055 |
| SSRI@2004-01-02 | SSRM | 0.041% | 5.8% | 2372 |
| LJPC@2004-01-02 | LJPC | -0.041% | -5.7% | 652 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00252 | 110.5% | 0.2790% | 3.9% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00230 | 103.9% | 0.2384% | 3.3% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00241 | 95.9% | 0.2313% | 3.2% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00246 | 92.5% | -0.2276% | -3.2% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00260 | 87.3% | 0.2266% | 3.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00173 | 130.4% | -0.2261% | -3.2% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00241 | 85.3% | 0.2059% | 2.9% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00220 | 92.8% | 0.2039% | 2.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00195 | 103.9% | 0.2023% | 2.8% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.00254 | -75.5% | -0.1920% | -2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.20 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **16,410**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
