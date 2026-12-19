# r2_an33_pt_rev_net_of_price__slope

As main with e = the residual of dT on gapP from a pooled OLS refitted each month end on the items of the trailing 504 sessions (estimated, not unit, pass-through of the price).

Family AN, catalogue idea AN33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.66 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.73 / 0.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 32% / 22% / 14% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 1.06 |
| IC t-stat (Newey-West, 10 lags) | 3.39 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0055 / 3.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.20 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.47 |
| Sharpe, net of the cost model ($100M) | 0.16 |
| annual return, net of 5 bps | 1.37% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.03% / 1.08% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.77 |
| best-gross half-life | 0 | 20 |
| Sharpe, gross, unsmoothed | 0.72 | 0.59 |
| residual Sharpe after momentum and reversal | 0.66 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.85 |
| rank IC x 100 | 0.17 | 0.20 |
| IC t-stat | 3.39 | 3.47 |
| P&L t-stat, gross, unsmoothed | 2.20 | 1.90 |
| Sharpe, gross, best-net half-life | 0.71 | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | 0.56 |
| best-net half-life | 40 | 20 |
| style R² | 0.29 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.72 | **0.66** | 0.27 | -0.03 | 0.09 |
| unsmoothed (h0) | 0.72 | 0.66 | 0.27 | -0.03 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.06 | 0.11 | 0.03 | -0.01 | -0.04 | 0.52 | -0.03 | 0.22 | 0.05 | -0.24 | -0.18 | -0.13 | -0.12 | 0.17 | 0.29 | 0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.25 | 0.72 | 1.00% | 1.66% | 13.2% |
| 2 | 0.22 | 0.57 | 0.88% | 1.15% | 9.1% |
| 5 | 0.29 | 0.60 | 1.10% | 0.93% | 7.4% |
| 10 | 0.33 | 0.61 | 1.18% | 0.77% | 6.1% |
| 20 | 0.45 | 0.71 | 1.51% | 0.62% | 4.9% |
| 40 | 0.46 | 0.71 | 1.37% | 0.49% | 3.9% |
| 60 | 0.43 | 0.67 | 1.22% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.18 | 0.18 | 0.16 | 0.15 | 0.14 | 0.15 | 0.15 | 0.14 | 0.13 | 0.14 | 0.13 | 0.13 | 0.13 | 0.14 | 0.16 | 0.17 | 0.17 | 0.15 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 0.99 | 0.51 | 0.99 | 0.51 | 0.12 | -0.12 |
| 2013 | 0.42 | 1.15 | 0.43 | 1.15 | 0.43 | 1.17 | 0.84 |
| 2014 | 0.23 | 2.17 | 1.67 | 2.17 | 1.67 | 1.45 | 1.16 |
| 2015 | 0.51 | 1.87 | 1.43 | 1.87 | 1.43 | 1.03 | 0.80 |
| 2016 | -0.25 | -1.16 | -1.58 | -1.16 | -1.58 | -1.49 | -1.73 |
| 2017 | 0.02 | 0.34 | 0.03 | 0.34 | 0.03 | 1.72 | 1.51 |
| 2018 | 0.16 | -0.05 | -0.56 | -0.05 | -0.56 | 2.40 | 2.16 |
| 2019 | 0.12 | 0.14 | -0.47 | 0.14 | -0.47 | -0.54 | -0.81 |
| 2020 | 0.21 | 1.51 | 0.95 | 1.51 | 0.95 | -0.20 | -0.44 |
| 2021 | 0.23 | 1.33 | 0.68 | 1.33 | 0.68 | 1.87 | 1.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.72

- Top 1% of name-days: 32% of the gross P&L (22% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 2.86% against 2.90%).
- Against the market: long side 1.77% a year (Sharpe 0.54), short side 1.13% (Sharpe 0.31; positive = its names lagged the market); long share 61%. Raw: long 9.44%, short -6.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3% | -0.08% | -0.04 | 0.15 |
| mid | 13% | 0.38% | 0.14 | 0.30 |
| high | 90% | 2.60% | 0.96 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ATW@2004-01-02 | ATW | -0.361% | -12.4% | 402 |
| NKTR@2004-01-02 | NKTR | 0.359% | 12.4% | 687 |
| OMER@2009-10-08 | OMER | -0.305% | -10.5% | 222 |
| NCMI@2007-02-08 | NCMI | 0.276% | 9.5% | 305 |
| CLVS@2011-11-16 | CLVS | 0.264% | 9.1% | 349 |
| SOLR@2008-07-24 |  | 0.234% | 8.1% | 155 |
| AERI@2013-10-25 | AERI | -0.221% | -7.6% | 425 |
| ACOR@2006-02-10 | ACOR | -0.201% | -6.9% | 151 |
| ZONA@2004-01-02 | RPRX | 0.176% | 6.1% | 104 |
| CHK@2004-01-02 | CHK | 0.172% | 5.9% | 493 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-02 | BKHM@2004-09-20 | OCLR | 0.09443 | -25.7% | -2.4256% | -8.4% |  |
| 2017-05-05 | NCMI@2007-02-08 | NCMI | -0.06917 | -26.1% | 1.8029% | 6.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01676 | -92.8% | 1.5543% | 5.4% | yes |
| 2017-06-13 | OMER@2009-10-08 | OMER | -0.10007 | 14.5% | -1.4514% | -5.0% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | -0.02350 | 55.4% | -1.3011% | -4.5% |  |
| 2017-06-27 | OMER@2009-10-08 | OMER | -0.13798 | -9.4% | 1.2913% | 4.5% |  |
| 2017-06-14 | OMER@2009-10-08 | OMER | -0.10225 | 12.2% | -1.2481% | -4.3% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.01416 | 87.0% | 1.2319% | 4.2% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.02304 | 50.0% | -1.1530% | -4.0% |  |
| 2017-06-12 | OMER@2009-10-08 | OMER | -0.09576 | 11.8% | -1.1336% | -3.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.23 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **91,765**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
