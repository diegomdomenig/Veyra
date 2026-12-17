# r2_ps11_voltime_rev__dif

PS11 main only where the clocks differ (|av_5| > 0.5), neutral elsewhere: the sharp test.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.61 / -0.13 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.86 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 128% / 26% / -5% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.38 |
| IC t-stat (Newey-West, 10 lags) | -1.16 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0023 / -1.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.09 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.21 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -1.97 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 17.0% |
| cost-model cost a year | 7.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.54% / 1.69% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.71 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.39 | 0.28 |
| residual Sharpe after momentum and reversal | 0.61 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 0.68 |
| rank IC x 100 | -0.07 | -0.05 |
| IC t-stat | -1.16 | -0.76 |
| P&L t-stat, gross, unsmoothed | 1.09 | 0.85 |
| Sharpe, gross, best-net half-life | 0.77 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | 0.04 |
| best-net half-life | 10 | 10 |
| style R² | 0.42 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.88 | **0.61** | -0.12 | 0.59 | 0.47 |
| unsmoothed (h0) | 0.39 | -0.13 | -0.03 | 0.86 | 0.44 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.33 | 0.13 | -0.12 | 0.04 | 0.20 | -0.24 | -0.50 | -0.04 | -0.34 | 0.12 | 0.19 | 0.09 | 0.05 | -0.04 | 0.42 | -0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.33 | 0.39 | -11.36% | 13.03% | 103.4% |
| 2 | -0.77 | 0.76 | -3.11% | 5.94% | 47.2% |
| 5 | -0.21 | 0.88 | -0.70% | 3.39% | 26.9% |
| 10 | -0.05 | 0.77 | -0.15% | 2.14% | 17.0% |
| 20 | -0.15 | 0.46 | -0.40% | 1.41% | 11.2% |
| 40 | -0.30 | 0.17 | -0.82% | 1.04% | 8.2% |
| 60 | -0.36 | 0.05 | -1.03% | 0.92% | 7.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.12 | -0.05 | -0.07 | -0.05 | -0.00 | -0.00 | -0.05 | -0.13 | -0.08 | -0.03 | 0.03 | 0.01 | -0.03 | 0.04 | 0.06 | 0.03 | 0.04 | 0.03 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 1.65 | -0.01 | 1.81 | -2.25 | 1.26 | 0.10 |
| 2013 | -0.08 | -0.88 | -2.87 | -1.04 | -5.89 | -1.28 | -2.72 |
| 2014 | -0.11 | 1.29 | -0.26 | -0.76 | -4.67 | 1.02 | -0.16 |
| 2015 | -0.22 | -0.55 | -1.88 | -0.61 | -4.17 | -0.67 | -1.63 |
| 2016 | -0.26 | -0.62 | -1.96 | -0.81 | -4.31 | -0.38 | -1.37 |
| 2017 | -0.21 | 1.02 | -0.64 | -1.35 | -5.29 | 1.52 | 0.32 |
| 2018 | 0.23 | 1.46 | -0.15 | 1.96 | -1.79 | 1.00 | -0.16 |
| 2019 | -0.06 | 1.02 | -0.30 | 0.96 | -2.31 | 1.02 | 0.00 |
| 2020 | 0.25 | 1.84 | 1.28 | 1.55 | 0.18 | 1.71 | 1.27 |
| 2021 | -0.22 | 1.52 | 0.71 | 0.37 | -1.66 | 1.36 | 0.74 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.88

- Top 1% of name-days: 128% of the gross P&L (26% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 2.72% against 2.94%).
- Against the market: long side 0.89% a year (Sharpe 0.35), short side 2.04% (Sharpe 0.81; positive = its names lagged the market); long share 30%. Raw: long 8.73%, short -5.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.50% | 0.27 | 0.37 |
| mid | 38% | 1.12% | 0.70 | 0.36 |
| high | 45% | 1.31% | 0.88 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DFNS@2020-03-23 | IRNT | -0.077% | -2.6% | 42 |
| RETA@2016-05-26 | RETA | -0.075% | -2.6% | 838 |
| GME@2004-01-02 | GME | 0.074% | 2.5% | 2265 |
| DNJR@2018-03-20 | BTBT | 0.069% | 2.4% | 190 |
| NNBR@2004-02-06 | NNBR | -0.068% | -2.3% | 1145 |
| MOXC@2016-11-15 | MOXC | 0.066% | 2.2% | 85 |
| SGMS@2004-01-02 | SGMS | -0.064% | -2.2% | 2517 |
| MVIS@2004-01-02 | MVIS | -0.062% | -2.1% | 232 |
| RAD@2004-01-02 | RAD | 0.059% | 2.0% | 1455 |
| AXSM@2015-11-19 | AXSM | -0.058% | -2.0% | 695 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00620 | 109.7% | 0.6801% | 2.3% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00854 | 78.6% | -0.6714% | -2.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00450 | 112.4% | -0.5057% | -1.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00408 | 121.7% | 0.4967% | 1.7% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00519 | 92.5% | 0.4802% | 1.6% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00478 | 97.6% | 0.4670% | 1.6% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00527 | 83.0% | 0.4374% | 1.5% |  |
| 2021-08-04 | MOXC@2016-11-15 | MOXC | -0.01210 | -35.6% | 0.4313% | 1.5% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00557 | -75.9% | 0.4227% | 1.4% |  |
| 2021-12-16 | DFNS@2020-03-23 | IRNT | 0.01303 | -31.5% | -0.4102% | -1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.39

- Top 1% of name-days: 108% of the gross P&L (13% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 1.65% against 1.92%).
- Against the market: long side 0.80% a year (Sharpe 0.22), short side 1.14% (Sharpe 0.30; positive = its names lagged the market); long share 41%. Raw: long 8.65%, short -6.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -17% | -0.33% | -0.12 | 0.38 |
| mid | 55% | 1.05% | 0.40 | 0.36 |
| high | 62% | 1.20% | 0.55 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LXFT@2013-06-26 |  | 0.174% | 9.1% | 236 |
| OSTK@2004-01-02 | OSTK | -0.129% | -6.7% | 779 |
| OMI@2004-01-02 | OMI | -0.117% | -6.1% | 274 |
| ITCI@2014-01-31 | ITCI | 0.115% | 6.0% | 359 |
| SGMS@2004-01-02 | SGMS | -0.104% | -5.4% | 545 |
| BCEI@2011-12-15 |  | 0.093% | 4.8% | 184 |
| BETR@2015-08-05 | BETR | -0.089% | -4.6% | 84 |
| MDP@2004-01-02 |  | 0.088% | 4.6% | 386 |
| KRYS@2017-09-20 | KRYS | 0.088% | 4.6% | 92 |
| TWOU@2014-03-28 | TWOU | -0.087% | -4.5% | 260 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.01805 | 82.0% | 1.4792% | 7.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00595 | 193.5% | 1.1513% | 6.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00781 | 112.4% | -0.8779% | -4.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00592 | 146.0% | 0.8642% | 4.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00690 | 121.7% | 0.8395% | 4.4% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00987 | -84.5% | 0.8345% | 4.4% | yes |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00798 | 99.8% | 0.7962% | 4.2% |  |
| 2019-01-07 | LJPC@2004-01-02 | LJPC | 0.01385 | -50.2% | -0.6951% | -3.6% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.00970 | 71.6% | -0.6944% | -3.6% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00709 | 96.0% | -0.6807% | -3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | 0.04 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **3,852**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
