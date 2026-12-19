# r2_fc82_early_reporter_nowcast__eps_mkt

__eps (eps_sue nowcast, FC82 b); neutralised to market + style.

Family FU-C, catalogue idea FC82; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.39 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.43 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 90% / 38% / 15% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.98 |
| IC t-stat (Newey-West, 10 lags) | 2.30 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0037 / 1.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.69 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.01 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -1.68 |
| annual return, net of 5 bps | -0.06% |
| daily turnover | 19.2% |
| cost-model cost a year | 11.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.97% / -0.43% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 66% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.91.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.42 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.48 | 0.42 |
| residual Sharpe after momentum and reversal | 0.39 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.32 |
| rank IC x 100 | 0.18 | 0.21 |
| IC t-stat | 2.30 | 2.47 |
| P&L t-stat, gross, unsmoothed | 1.69 | 1.40 |
| Sharpe, gross, best-net half-life | 0.51 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | -0.19 |
| best-net half-life | 2 | 2 |
| style R² | 0.07 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.51 | **0.39** | 0.05 | 0.16 | 0.02 |
| unsmoothed (h0) | 0.48 | 0.36 | 0.03 | 0.22 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.02 | -0.01 | -0.08 | 0.09 | 0.01 | 0.03 | -0.19 | -0.05 | 0.01 | 0.00 | 0.04 | 0.08 | 0.03 | 0.01 | 0.07 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.48 | -1.02% | 3.77% | 29.9% |
| 2 | -0.01 | 0.51 | -0.06% | 2.42% | 19.2% |
| 5 | -0.20 | 0.35 | -0.74% | 1.81% | 14.4% |
| 10 | -0.36 | 0.18 | -1.09% | 1.39% | 11.0% |
| 20 | -0.17 | 0.18 | -0.42% | 0.61% | 4.9% |
| 40 | -0.18 | 0.12 | -0.43% | 0.46% | 3.7% |
| 60 | -0.24 | 0.04 | -0.55% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.16 | 0.14 | 0.09 | 0.08 | 0.03 | -0.04 | 0.02 | -0.01 | -0.04 | 0.02 | -0.05 | 0.01 | 0.02 | 0.05 | 0.09 | 0.11 | 0.10 | 0.06 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 0.71 | 0.05 | 0.61 | -0.27 | 0.71 | 0.05 |
| 2013 | 0.24 | 2.85 | 2.08 | 1.91 | 0.87 | 2.85 | 2.08 |
| 2014 | -0.17 | 1.12 | 0.43 | 0.25 | -0.73 | 1.12 | 0.43 |
| 2015 | 0.22 | -1.04 | -1.63 | -0.91 | -1.66 | -1.04 | -1.63 |
| 2016 | -0.05 | -0.33 | -0.86 | 0.33 | -0.36 | -0.33 | -0.86 |
| 2017 | 0.76 | 0.67 | 0.14 | 1.04 | 0.34 | 0.67 | 0.14 |
| 2018 | -0.18 | -0.31 | -0.92 | -0.62 | -1.37 | -0.31 | -0.92 |
| 2019 | 0.30 | 1.05 | 0.46 | 0.39 | -0.36 | 1.05 | 0.46 |
| 2020 | 0.46 | 0.83 | 0.51 | 0.71 | 0.33 | 0.83 | 0.51 |
| 2021 | 0.19 | 0.26 | -0.15 | 1.16 | 0.66 | 0.26 | -0.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.51

- Top 1% of name-days: 90% of the gross P&L (38% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 2.01% against 2.54%).
- Against the market: long side 2.97% a year (Sharpe 0.65), short side -0.43% (Sharpe -0.11; positive = its names lagged the market); long share 117%. Raw: long 8.71%, short -6.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 1.37% | 0.43 | 0.23 |
| mid | 32% | 0.81% | 0.30 | 0.23 |
| high | 14% | 0.36% | 0.13 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SCVL@2004-01-02 | SCVL | 0.289% | 11.4% | 233 |
| CONN@2004-01-02 | CONN | 0.256% | 10.1% | 1000 |
| OXM@2004-01-02 | OXM | -0.253% | -10.0% | 1345 |
| NNBR@2004-02-06 | NNBR | -0.247% | -9.7% | 686 |
| FNSR@2004-01-02 | FNSR | -0.204% | -8.0% | 939 |
| AVGO@2009-08-06 | AVGO | 0.183% | 7.2% | 1458 |
| PAY@2005-04-29 |  | 0.180% | 7.1% | 946 |
| VRA@2010-10-21 | VRA | 0.179% | 7.1% | 1129 |
| CIEN@2004-01-02 | CIEN | 0.174% | 6.9% | 1495 |
| UNFI@2004-01-02 | UNFI | -0.172% | -6.8% | 1342 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.03019 | 76.6% | 2.3122% | 9.1% |  |
| 2020-03-24 | PLAY@2014-10-10 | PLAY | 0.03441 | 57.1% | 1.9659% | 7.7% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | 0.02648 | 69.1% | 1.8298% | 7.2% |  |
| 2020-03-24 | RH@2012-11-02 | RH | -0.04596 | 29.4% | -1.3502% | -5.3% |  |
| 2015-07-16 | UFPI@2004-01-02 | UFPI | -0.09292 | 14.1% | -1.3115% | -5.2% |  |
| 2017-04-18 | CUDA@2013-11-06 | CUDA | -0.07679 | -15.8% | 1.2137% | 4.8% |  |
| 2020-03-19 | HOME@2016-08-04 | HOME | 0.02988 | 37.8% | 1.1307% | 4.5% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.01799 | 62.1% | 1.1173% | 4.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00892 | 124.5% | 1.1108% | 4.4% |  |
| 2020-03-16 | PLAY@2014-10-10 | PLAY | 0.02428 | -45.7% | -1.1104% | -4.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: 67% of the gross P&L (24% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 2.18% against 2.92%).
- Against the market: long side 2.23% a year (Sharpe 0.42), short side 0.66% (Sharpe 0.15; positive = its names lagged the market); long share 77%. Raw: long 6.31%, short -3.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 1.98% | 0.51 | 0.21 |
| mid | 13% | 0.37% | 0.11 | 0.21 |
| high | 19% | 0.57% | 0.18 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RH@2012-11-02 | RH | 0.475% | 16.3% | 711 |
| HOME@2016-08-04 | HOME | -0.385% | -13.2% | 215 |
| NNBR@2004-02-06 | NNBR | -0.303% | -10.4% | 286 |
| FNSR@2004-01-02 | FNSR | -0.300% | -10.3% | 732 |
| VRA@2010-10-21 | VRA | 0.287% | 9.8% | 846 |
| CIEN@2004-01-02 | CIEN | 0.238% | 8.2% | 1107 |
| LE@2014-04-07 | LE | 0.221% | 7.6% | 337 |
| DOCU@2018-04-27 | DOCU | 0.207% | 7.1% | 252 |
| AVGO@2009-08-06 | AVGO | 0.205% | 7.0% | 1045 |
| WSM@2004-01-02 | WSM | 0.202% | 6.9% | 603 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.03945 | 76.6% | 3.0217% | 10.4% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | 0.03565 | 69.1% | 2.4638% | 8.5% |  |
| 2021-12-03 | DOCU@2018-04-27 | DOCU | -0.04315 | -42.2% | 1.8221% | 6.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.01324 | 124.5% | 1.6479% | 5.7% |  |
| 2020-03-19 | HOME@2016-08-04 | HOME | 0.04316 | 37.8% | 1.6329% | 5.6% |  |
| 2020-03-16 | PLAY@2014-10-10 | PLAY | 0.03533 | -45.7% | -1.6159% | -5.5% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.02420 | 62.1% | 1.5031% | 5.2% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | 0.02578 | -57.2% | -1.4738% | -5.1% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | 0.03082 | 43.1% | 1.3275% | 4.6% |  |
| 2020-03-19 | WSM@2004-01-02 | WSM | -0.05209 | 24.8% | -1.2913% | -4.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.05 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **90,141**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
