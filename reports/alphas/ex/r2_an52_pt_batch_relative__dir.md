# r2_an52_pt_batch_relative__dir

Direction only, in a mixed batch (at least one raise and one cut): +1/m on the m raised, -1/n on the n cut companies (pt_dir, else the sign of dT), DECAY 42.

Family AN, catalogue idea AN52; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.61** |
| Sharpe, gross, unsmoothed | -0.10 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.47 / -0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.72 / -0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 59% / 20% / 27% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.77 |
| IC t-stat (Newey-West, 10 lags) | 1.91 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0061 / 1.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.31 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.45 |
| Sharpe, net, traded one session later | 0.45 |
| Sharpe, net of the cost model ($100M) | 0.31 |
| annual return, net of 5 bps | 1.40% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.55% / 0.37% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 61% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.40 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.10 | -0.13 |
| residual Sharpe after momentum and reversal | 0.47 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.57 |
| rank IC x 100 | 0.14 | 0.22 |
| IC t-stat | 1.91 | 2.43 |
| P&L t-stat, gross, unsmoothed | -0.31 | -0.40 |
| Sharpe, gross, best-net half-life | 0.61 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 | 0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.61 | **0.47** | 0.33 | 0.02 | 0.23 |
| unsmoothed (h0) | -0.10 | -0.17 | 0.28 | -0.09 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.05 | 0.11 | 0.02 | -0.03 | -0.04 | 0.45 | -0.05 | 0.21 | 0.10 | -0.24 | -0.19 | -0.18 | -0.15 | 0.17 | 0.24 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | -0.10 | -1.68% | 1.09% | 8.7% |
| 2 | -0.32 | -0.10 | -1.39% | 0.81% | 6.4% |
| 5 | -0.27 | -0.09 | -1.22% | 0.67% | 5.3% |
| 10 | -0.13 | 0.04 | -0.56% | 0.55% | 4.3% |
| 20 | 0.12 | 0.28 | 0.46% | 0.42% | 3.3% |
| 40 | 0.32 | 0.48 | 1.02% | 0.34% | 2.7% |
| 60 | 0.45 | 0.61 | 1.40% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.15 | 0.13 | 0.12 | 0.09 | 0.09 | 0.11 | 0.11 | 0.09 | 0.07 | 0.07 | 0.07 | 0.08 | 0.06 | 0.07 | 0.11 | 0.10 | 0.06 | 0.07 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | 1.24 | 1.03 | -0.73 | -1.18 | 1.24 | 1.03 |
| 2013 | 0.05 | -0.59 | -0.77 | -1.44 | -1.81 | -0.59 | -0.77 |
| 2014 | 0.46 | 1.74 | 1.53 | 3.30 | 3.09 | 1.74 | 1.53 |
| 2015 | 0.23 | 0.58 | 0.44 | 0.88 | 0.78 | 0.58 | 0.44 |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | 0.33 | 2.34 | 2.16 | -0.16 | -0.49 | 2.34 | 2.16 |
| 2019 | 0.02 | -0.21 | -0.41 | -0.16 | -0.53 | -0.21 | -0.41 |
| 2020 | 0.15 | -0.34 | -0.52 | -0.86 | -1.20 | -0.34 | -0.52 |
| 2021 | 0.17 | 0.84 | 0.65 | -0.78 | -1.20 | 0.84 | 0.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.61

- Top 1% of name-days: 59% of the gross P&L (20% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 2.14% against 1.91%).
- Against the market: long side 1.55% a year (Sharpe 0.57), short side 0.37% (Sharpe 0.14; positive = its names lagged the market); long share 81%. Raw: long 7.84%, short -5.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.01% | 0.01 | 0.08 |
| mid | 38% | 0.73% | 0.38 | 0.19 |
| high | 62% | 1.18% | 0.49 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLVS@2011-11-16 | CLVS | 0.312% | 16.3% | 633 |
| LEAP@2005-06-29 |  | -0.235% | -12.3% | 219 |
| AOL@2009-12-10 | AOL | 0.212% | 11.1% | 686 |
| ILMN@2004-01-02 | ILMN | 0.195% | 10.2% | 1485 |
| SLXP@2004-01-02 |  | 0.158% | 8.3% | 737 |
| DD@2004-01-02 | DD | -0.135% | -7.1% | 757 |
| ARO@2004-01-02 | ARO | 0.125% | 6.6% | 585 |
| FFIV@2004-01-02 | FFIV | 0.122% | 6.4% | 913 |
| SNAP@2017-03-02 | SNAP | -0.119% | -6.2% | 753 |
| CRM@2004-06-23 | CRM | -0.118% | -6.2% | 1439 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-12 | TKMR@2010-11-15 | TKMR | -0.03844 | 57.2% | -2.1988% | -11.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.01687 | 112.4% | -1.8967% | -9.9% |  |
| 2012-04-09 | AOL@2009-12-10 | AOL | 0.02988 | 43.3% | 1.2945% | 6.8% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.01258 | 81.6% | -1.0258% | -5.4% |  |
| 2013-02-28 | GRPN@2011-11-04 | GRPN | 0.03400 | -24.3% | -0.8254% | -4.3% |  |
| 2014-11-28 | SYRG@2011-07-27 | SYRG | 0.04156 | -18.5% | -0.7698% | -4.0% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00784 | 95.9% | 0.7525% | 3.9% |  |
| 2018-07-31 | ILMN@2004-01-02 | ILMN | 0.05751 | 12.1% | 0.6983% | 3.7% |  |
| 2014-12-09 | SYRG@2011-07-27 | SYRG | 0.04359 | 14.7% | 0.6408% | 3.4% |  |
| 2019-08-08 | CLVS@2011-11-16 | CLVS | -0.01818 | -35.0% | 0.6365% | 3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.10

- Top 1% of name-days: 96% of the gross P&L (18% of the absolute contributions); top 10 names: 45%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.12% against -0.43%).
- Against the market: long side -0.30% a year (Sharpe -0.08), short side -0.14% (Sharpe -0.04; positive = its names lagged the market); long share 68%. Raw: long 5.68%, short -6.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | -0.22% | -0.12 | 0.06 |
| mid | -58% | 0.25% | 0.10 | 0.15 |
| high | 107% | -0.47% | -0.14 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LEAP@2005-06-29 | LEAP | -0.515% | 118.4% | 50 |
| CLVS@2011-11-16 | CLVS | 0.308% | -70.9% | 153 |
| PVA@2004-01-02 | PVA | 0.291% | -67.0% | 155 |
| ATHN@2007-09-20 | ATHN | -0.291% | 66.9% | 110 |
| SNAP@2017-03-02 | SNAP | -0.271% | 62.4% | 300 |
| ARO@2004-01-02 | ARO | 0.253% | -58.3% | 60 |
| WLT@2004-01-02 | WLT | 0.242% | -55.7% | 126 |
| AVXS@2016-02-11 | AVXS | -0.219% | 50.3% | 42 |
| ILMN@2004-01-02 | ILMN | 0.218% | -50.0% | 249 |
| WETF@2011-07-26 | WETF | -0.211% | 48.6% | 78 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.02477 | 112.4% | -2.7842% | 64.1% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.02749 | 81.6% | -2.2421% | 51.6% |  |
| 2018-05-07 | ATHN@2007-09-20 | ATHN | -0.11785 | 16.4% | -1.9321% | 44.5% |  |
| 2019-06-24 | CLVS@2011-11-16 | CLVS | -0.16511 | -11.3% | 1.8663% | -43.0% |  |
| 2015-02-12 | PNRA@2004-01-02 | PNRA | -0.14762 | -10.9% | 1.6019% | -36.9% |  |
| 2019-06-17 | CLVS@2011-11-16 | CLVS | -0.13961 | 9.0% | -1.2506% | 28.8% |  |
| 2019-04-25 | MMM@2004-01-02 | MMM | -0.08108 | -12.9% | 1.0496% | -24.2% |  |
| 2018-07-26 | FB@2012-05-18 | FB | 0.05519 | -19.0% | -1.0465% | 24.1% |  |
| 2018-04-26 | ILMN@2004-01-02 | ILMN | 0.19647 | 4.9% | 0.9722% | -22.4% |  |
| 2019-02-06 | SNAP@2017-03-02 | SNAP | -0.04387 | 22.0% | -0.9659% | 22.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.22 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **92,983**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
