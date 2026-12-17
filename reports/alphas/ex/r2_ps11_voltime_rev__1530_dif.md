# r2_ps11_voltime_rev__1530_dif

__1530 only where the clocks differ (|av_5| > 0.5), neutral elsewhere.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.39 / -0.37 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.74 / 0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 135% / 25% / -2% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.28 |
| IC t-stat (Newey-West, 10 lags) | 0.84 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.41 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -1.84 |
| annual return, net of 5 bps | -0.17% |
| daily turnover | 16.6% |
| cost-model cost a year | 7.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.61% / 1.56% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.56 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.13 | -0.04 |
| residual Sharpe after momentum and reversal | 0.39 | 0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.53 |
| rank IC x 100 | 0.05 | 0.05 |
| IC t-stat | 0.84 | 0.75 |
| P&L t-stat, gross, unsmoothed | 0.41 | -0.14 |
| Sharpe, gross, best-net half-life | 0.74 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.02 |
| best-net half-life | 10 | 10 |
| style R² | 0.51 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.76 | **0.39** | -0.11 | 0.67 | 0.55 |
| unsmoothed (h0) | 0.13 | -0.37 | 0.01 | 0.78 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.35 | 0.12 | -0.11 | 0.04 | 0.21 | -0.22 | -0.61 | -0.03 | -0.32 | 0.11 | 0.19 | 0.08 | 0.04 | -0.04 | 0.51 | -0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.45 | 0.13 | -12.52% | 12.94% | 102.7% |
| 2 | -0.86 | 0.58 | -3.64% | 5.83% | 46.3% |
| 5 | -0.28 | 0.76 | -0.97% | 3.32% | 26.4% |
| 10 | -0.06 | 0.74 | -0.17% | 2.10% | 16.6% |
| 20 | -0.07 | 0.53 | -0.19% | 1.37% | 10.9% |
| 40 | -0.16 | 0.30 | -0.43% | 1.00% | 8.0% |
| 60 | -0.22 | 0.18 | -0.62% | 0.89% | 7.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | -0.08 | -0.08 | -0.06 | -0.06 | -0.04 | -0.06 | -0.04 | -0.11 | -0.12 | -0.12 | -0.03 | 0.03 | -0.04 | -0.01 | 0.02 | 0.08 | 0.04 | 0.06 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.23 | 1.01 | -0.57 | -0.36 | -4.41 | 0.79 | -0.33 |
| 2013 | -0.15 | -1.67 | -3.67 | -2.58 | -6.85 | -1.71 | -3.17 |
| 2014 | 0.18 | 1.05 | -0.47 | 0.12 | -3.58 | 1.01 | -0.15 |
| 2015 | -0.06 | -0.87 | -2.20 | -1.45 | -4.84 | -0.91 | -1.88 |
| 2016 | -0.02 | -0.11 | -1.45 | 1.13 | -1.92 | -0.03 | -1.01 |
| 2017 | -0.14 | 0.66 | -1.09 | -0.89 | -4.88 | 1.31 | 0.08 |
| 2018 | 0.46 | 1.71 | 0.17 | 1.68 | -1.87 | 1.19 | 0.06 |
| 2019 | 0.02 | 0.85 | -0.51 | -0.27 | -3.38 | 1.06 | 0.03 |
| 2020 | 0.40 | 1.82 | 1.32 | 1.04 | -0.29 | 1.84 | 1.43 |
| 2021 | 0.08 | 1.32 | 0.55 | 0.50 | -1.34 | 1.23 | 0.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.76

- Top 1% of name-days: 135% of the gross P&L (25% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 2.44% against 2.61%).
- Against the market: long side 0.83% a year (Sharpe 0.34), short side 1.77% (Sharpe 0.71; positive = its names lagged the market); long share 32%. Raw: long 8.67%, short -6.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.40% | 0.21 | 0.38 |
| mid | 40% | 1.05% | 0.65 | 0.35 |
| high | 45% | 1.16% | 0.80 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | -0.095% | -3.6% | 838 |
| DNJR@2018-03-20 | BTBT | 0.071% | 2.7% | 190 |
| DFNS@2020-03-23 | IRNT | -0.070% | -2.7% | 42 |
| SGMS@2004-01-02 | SGMS | -0.066% | -2.5% | 2517 |
| LJPC@2004-01-02 | LJPC | 0.064% | 2.5% | 652 |
| NNBR@2004-02-06 | NNBR | -0.062% | -2.4% | 1146 |
| LEAP@2005-06-29 |  | -0.057% | -2.2% | 564 |
| GME@2004-01-02 | GME | 0.057% | 2.2% | 2234 |
| DPII@2004-01-02 | INFI | 0.055% | 2.1% | 962 |
| HGSI@2004-01-02 |  | 0.055% | 2.1% | 170 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00492 | 121.7% | 0.5983% | 2.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00492 | 112.4% | -0.5536% | -2.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00560 | 97.6% | 0.5471% | 2.1% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00581 | 92.5% | 0.5374% | 2.1% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00489 | 109.7% | 0.5361% | 2.1% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00670 | 78.6% | -0.5269% | -2.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00444 | 96.0% | -0.4257% | -1.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00430 | 95.2% | -0.4095% | -1.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00387 | 99.8% | 0.3867% | 1.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00442 | -84.5% | 0.3736% | 1.4% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.13

- Top 1% of name-days: -57% of the gross P&L (13% of the absolute contributions); top 10 names: -41%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.58% against 0.67%).
- Against the market: long side -0.49% a year (Sharpe -0.13), short side 1.17% (Sharpe 0.30; positive = its names lagged the market); long share -72%. Raw: long 7.36%, short -6.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -70% | -0.48% | -0.17 | 0.39 |
| mid | 131% | 0.88% | 0.33 | 0.36 |
| high | 39% | 0.27% | 0.12 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLUE@2013-06-19 | BLUE | -0.142% | -21.1% | 404 |
| CWEI@2004-01-02 |  | -0.121% | -17.9% | 382 |
| RETA@2016-05-26 | RETA | -0.118% | -17.5% | 197 |
| GBX@2004-01-02 | GBX | -0.116% | -17.1% | 428 |
| PTCT@2013-06-20 | PTCT | 0.114% | 16.9% | 400 |
| ITCI@2014-01-31 | ITCI | 0.113% | 16.7% | 364 |
| ASPS@2009-08-10 | ASPS | -0.109% | -16.2% | 598 |
| NVTL@2004-01-02 | INSG | -0.106% | -15.7% | 142 |
| AXK@2004-01-02 | AXDX | 0.105% | 15.6% | 298 |
| LXFT@2013-06-26 |  | 0.104% | 15.4% | 253 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00571 | 193.5% | 1.1047% | 16.4% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.01299 | 82.0% | 1.0643% | 15.8% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.01421 | 73.9% | 1.0491% | 15.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00788 | 112.4% | -0.8853% | -13.1% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | 0.01558 | -55.0% | -0.8569% | -12.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00694 | 121.7% | 0.8447% | 12.5% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00830 | 97.6% | 0.8105% | 12.0% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | -0.01085 | 72.4% | -0.7857% | -11.7% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00765 | 92.8% | 0.7096% | 10.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00730 | 96.0% | -0.7002% | -10.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | 0.13 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **3,936**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
