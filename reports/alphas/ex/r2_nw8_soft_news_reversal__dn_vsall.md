# r2_nw8_soft_news_reversal__dn_vsall

Down leg only: minus z[k] of SOFTONLY moves with z[k] <= -1, decayed over 5, against every other name at 0 (a long of the soft-news drops).

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.14 / 0.00 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.42 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 438% / 35% / 38% |
| rank IC (1 session ahead), mean | -0.0053 |
| IC information ratio, annualised | -0.82 |
| IC t-stat (Newey-West, 10 lags) | -1.28 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0031 / 0.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.84 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.36 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | 0.04% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / 0.07% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 22% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.55.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.37 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.27 | 0.23 |
| residual Sharpe after momentum and reversal | 0.14 | 0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.38 |
| rank IC x 100 | -0.53 | -0.00 |
| IC t-stat | -1.28 | -0.00 |
| P&L t-stat, gross, unsmoothed | 0.84 | 0.79 |
| Sharpe, gross, best-net half-life | 0.36 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | 0.09 |
| best-net half-life | 40 | 60 |
| style R² | 0.19 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.40 | **0.14** | 0.00 | 0.15 | 0.12 |
| unsmoothed (h0) | 0.27 | 0.00 | 0.01 | 0.14 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.15 | 0.18 | -0.23 | 0.18 | 0.23 | -0.11 | -0.22 | -0.01 | -0.19 | 0.00 | 0.06 | -0.03 | -0.05 | 0.06 | 0.19 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.84 | 0.27 | -1.33% | 1.71% | 13.6% |
| 2 | -0.36 | 0.40 | -0.58% | 1.15% | 9.1% |
| 5 | -0.43 | 0.12 | -0.76% | 0.85% | 6.8% |
| 10 | -0.09 | 0.36 | -0.16% | 0.67% | 5.3% |
| 20 | 0.01 | 0.39 | 0.03% | 0.50% | 4.0% |
| 40 | 0.02 | 0.36 | 0.04% | 0.41% | 3.2% |
| 60 | -0.08 | 0.26 | -0.14% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.53 | -0.87 | -0.72 | -0.38 | -0.27 | -0.24 | -0.05 | 0.09 | 0.27 | 0.03 | 0.03 | 0.09 | -0.33 | 0.02 | -0.12 | -0.25 | -0.29 | -0.88 | -0.56 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -2.19 | -1.49 | -1.74 | -2.02 | -2.47 | -0.78 | -1.02 |
| 2013 | 0.96 | 0.49 | -0.28 | 0.95 | -0.43 | 2.03 | 1.61 |
| 2014 | -1.04 | -0.88 | -2.35 | -0.57 | -2.69 | 1.53 | 0.72 |
| 2015 | -0.36 | -1.17 | -2.26 | -0.73 | -2.38 | -1.04 | -1.45 |
| 2016 | 3.79 | -0.06 | -0.95 | 0.16 | -1.16 | -0.91 | -1.34 |
| 2017 | -2.24 | 0.75 | -0.61 | -0.30 | -2.00 | 0.08 | -0.41 |
| 2018 | -0.85 | -0.39 | -1.55 | 0.47 | -1.12 | 0.66 | 0.21 |
| 2019 | -0.60 | 1.32 | 1.01 | 2.00 | 1.72 | 0.39 | 0.15 |
| 2020 | -0.78 | 3.26 | 2.71 | 2.55 | 1.78 | 2.01 | 1.76 |
| 2021 | -0.16 | -0.05 | -0.90 | -0.57 | -1.87 | -0.23 | -0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.40

- Top 1% of name-days: 438% of the gross P&L (35% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.65% against 0.65%).
- Against the market: long side 0.78% a year (Sharpe 0.38), short side -0.13% (Sharpe -0.12; positive = its names lagged the market); long share 119%. Raw: long 4.87%, short -4.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 0.30% | 0.34 | 0.06 |
| mid | 12% | 0.08% | 0.08 | 0.08 |
| high | 41% | 0.27% | 0.19 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | -0.091% | -14.1% | 144 |
| VIA.B@2004-01-02 | VIAC | -0.089% | -13.6% | 817 |
| CCXI@2012-02-08 | CCXI | 0.086% | 13.3% | 287 |
| SGMO@2004-01-02 | SGMO | 0.075% | 11.6% | 692 |
| ERI@2014-09-22 | CZR | 0.075% | 11.5% | 410 |
| BAS@2005-12-09 | BAS | 0.066% | 10.2% | 434 |
| SNAP@2017-03-02 | SNAP | 0.066% | 10.1% | 324 |
| NAK@2004-11-04 | NAK | -0.065% | -9.9% | 14 |
| UAUA@2006-02-02 | UAL | 0.064% | 9.9% | 817 |
| CCL@2004-01-02 | CCL | 0.061% | 9.4% | 817 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00864 | 96.0% | 0.8289% | 12.8% |  |
| 2020-12-10 | SGMO@2004-01-02 | SGMO | 0.01515 | 53.0% | 0.8024% | 12.4% |  |
| 2014-08-04 | ESI@2004-01-02 | ESI | 0.01491 | -46.1% | -0.6867% | -10.6% |  |
| 2012-05-22 | NAK@2004-11-04 | NAK | 0.01731 | -33.0% | -0.5710% | -8.8% |  |
| 2020-03-19 | WEN@2004-01-02 | WEN | 0.01021 | 42.7% | 0.4361% | 6.7% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | 0.00763 | -55.0% | -0.4198% | -6.5% |  |
| 2021-05-19 | LBIO@2015-02-26 | IOVA | 0.01063 | -39.5% | -0.4195% | -6.5% |  |
| 2020-03-19 | WPXw@2011-12-12 | WPX | 0.01032 | 37.4% | 0.3865% | 6.0% |  |
| 2020-12-10 | TGTX@2013-05-30 | TGTX | 0.00938 | 40.9% | 0.3833% | 5.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00350 | 103.9% | -0.3643% | -5.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: 497% of the gross P&L (39% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.43% against 0.43%).
- Against the market: long side 0.55% a year (Sharpe 0.27), short side -0.12% (Sharpe -0.12; positive = its names lagged the market); long share 127%. Raw: long 3.50%, short -3.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 0.24% | 0.28 | 0.04 |
| mid | -14% | -0.06% | -0.06 | 0.06 |
| high | 58% | 0.25% | 0.19 | 0.12 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | -0.135% | -31.4% | 118 |
| CCXI@2012-02-08 | CCXI | 0.099% | 23.0% | 188 |
| TPNL@2018-08-10 | PAYS | 0.085% | 19.7% | 49 |
| SGMO@2004-01-02 | SGMO | 0.084% | 19.6% | 476 |
| ESI@2004-01-02 | ESI | -0.071% | -16.4% | 117 |
| PS@2018-05-17 | PS | 0.066% | 15.4% | 94 |
| ERI@2014-09-22 | CZR | 0.066% | 15.3% | 257 |
| VIA.B@2004-01-02 | VIAC | -0.064% | -14.9% | 543 |
| GME@2004-01-02 | GME | -0.064% | -14.8% | 494 |
| BAS@2005-12-09 | BAS | 0.063% | 14.5% | 302 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.01054 | 96.0% | 1.0112% | 23.5% |  |
| 2020-12-10 | SGMO@2004-01-02 | SGMO | 0.01515 | 53.0% | 0.8024% | 18.7% |  |
| 2014-08-04 | ESI@2004-01-02 | ESI | 0.01491 | -46.1% | -0.6867% | -16.0% |  |
| 2021-05-19 | LBIO@2015-02-26 | IOVA | 0.01440 | -39.5% | -0.5680% | -13.2% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | 0.01025 | -51.9% | -0.5316% | -12.4% |  |
| 2014-11-07 | ICPT@2012-10-11 | ICPT | 0.01511 | -30.1% | -0.4552% | -10.6% |  |
| 2014-11-07 | KMRT@2004-01-02 | SHLD | 0.01466 | 31.0% | 0.4549% | 10.6% |  |
| 2014-10-10 | SOLR@2008-07-24 | GTAT | 0.01167 | -37.2% | -0.4343% | -10.1% |  |
| 2014-12-19 | IMGN@2004-01-02 | IMGN | 0.00969 | -43.7% | -0.4233% | -9.8% |  |
| 2021-11-01 | CMTL@2004-01-02 | CMTL | 0.01587 | 26.1% | 0.4141% | 9.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.39 | -0.57 | -0.19 |

## Trials

Trials in this window, every evaluation counted: **64,283**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
