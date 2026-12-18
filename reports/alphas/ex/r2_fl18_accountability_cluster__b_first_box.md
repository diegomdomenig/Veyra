# r2_fl18_accountability_cluster__b_first_box

FL18 accountability cluster: minus the decayed sum of clusters, each an officer change (non-annual-meeting 8-K item 5.02) and an accounting warning (4.02 non-reliance, NT 10-K/10-Q, 10-Q/A, 4.01 auditor change) known within 63 sessions of each other, dated at the later one and weighted by the number of distinct warning kinds in the 126 sessions to it; only pairs where the 5.02 came strictly before the warning; held flat for 126 sessions.

Family FL, catalogue idea FL18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.80 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.71 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -112% / 40% / 13% |
| rank IC (1 session ahead), mean | -0.0042 |
| IC information ratio, annualised | -0.66 |
| IC t-stat (Newey-West, 10 lags) | -2.15 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0085 / -2.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.48 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.56 |
| Sharpe, net, traded one session later | 0.56 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 1.78% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.09% / 2.52% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.57 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 0.73 | 0.52 |
| residual Sharpe after momentum and reversal | 0.80 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.55 |
| rank IC x 100 | -0.42 | 0.07 |
| IC t-stat | -2.15 | 0.56 |
| P&L t-stat, gross, unsmoothed | 2.48 | 1.68 |
| Sharpe, gross, best-net half-life | 0.78 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 | 0.42 |
| best-net half-life | 5 | 5 |
| style R² | 0.06 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.78 | **0.80** | 0.07 | -0.06 | 0.02 |
| unsmoothed (h0) | 0.73 | 0.76 | 0.07 | -0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.12 | -0.13 | 0.07 | -0.03 | -0.10 | 0.07 | 0.08 | -0.02 | 0.17 | -0.02 | -0.02 | 0.02 | 0.06 | 0.02 | 0.06 | 0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.47 | 0.73 | 1.56% | 0.60% | 4.7% |
| 2 | 0.56 | 0.78 | 1.80% | 0.48% | 3.8% |
| 5 | 0.56 | 0.78 | 1.78% | 0.43% | 3.5% |
| 10 | 0.55 | 0.77 | 1.73% | 0.41% | 3.2% |
| 20 | 0.52 | 0.73 | 1.55% | 0.38% | 3.0% |
| 40 | 0.40 | 0.62 | 1.12% | 0.35% | 2.8% |
| 60 | 0.34 | 0.57 | 0.88% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.42 | -0.40 | -0.42 | -0.44 | -0.43 | -0.43 | -0.41 | -0.40 | -0.40 | -0.39 | -0.40 | -0.42 | -0.44 | -0.43 | -0.45 | -0.46 | -0.44 | -0.43 | -0.43 | -0.42 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.38 | -1.16 | -1.47 | -1.30 | -1.66 | -1.07 | -1.37 |
| 2013 | -0.44 | 0.84 | 0.56 | 0.95 | 0.62 | 0.73 | 0.46 |
| 2014 | -0.56 | 1.59 | 1.28 | 1.47 | 1.11 | 1.53 | 1.23 |
| 2015 | -0.53 | 1.76 | 1.51 | 1.61 | 1.32 | 1.71 | 1.48 |
| 2016 | 0.01 | 0.69 | 0.46 | 0.53 | 0.26 | 0.77 | 0.54 |
| 2017 | -0.23 | -0.44 | -0.67 | -0.30 | -0.57 | -0.51 | -0.73 |
| 2018 | 0.62 | 1.14 | 0.92 | 1.18 | 0.93 | 1.15 | 0.94 |
| 2019 | -0.19 | 0.55 | 0.31 | 0.64 | 0.36 | 0.42 | 0.19 |
| 2020 | -0.69 | 1.49 | 1.30 | 1.36 | 1.16 | 1.56 | 1.39 |
| 2021 | -1.78 | 0.90 | 0.73 | 0.80 | 0.60 | 0.93 | 0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.78

- Top 1% of name-days: -112% of the gross P&L (40% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 2.22% against 2.53%).
- Against the market: long side -0.16% a year (Sharpe -0.08), short side 2.64% (Sharpe 0.66; positive = its names lagged the market); long share -6%. Raw: long 7.71%, short -5.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 1.43% | 0.63 | 0.40 |
| mid | 32% | 0.80% | 0.38 | 0.33 |
| high | 12% | 0.30% | 0.16 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APPY@2007-08-28 | RIOT | 0.317% | 12.5% | 439 |
| MARA@2014-07-28 | MARA | -0.253% | -10.0% | 251 |
| FLR@2004-01-02 | FLR | -0.221% | -8.7% | 2517 |
| PUMP@2017-03-17 | PUMP | 0.219% | 8.7% | 525 |
| PTC@2004-01-02 | PAR | -0.213% | -8.4% | 442 |
| NTN@2004-01-02 | BTX | 0.170% | 6.7% | 127 |
| TSE@2014-06-12 | TSE | 0.159% | 6.3% | 1471 |
| VRA@2010-10-21 | VRA | 0.158% | 6.3% | 2075 |
| ANF@2004-01-02 | ANF | -0.157% | -6.2% | 2517 |
| BBBY@2004-01-02 | BBBY | 0.156% | 6.2% | 2496 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.01585 | 64.9% | -1.0285% | -4.1% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.01337 | 76.2% | -1.0182% | -4.0% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00986 | -85.4% | 0.8414% | 3.3% | yes |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.01056 | -75.9% | 0.8014% | 3.2% |  |
| 2018-02-16 | APPY@2007-08-28 | RIOT | -0.02371 | -33.4% | 0.7912% | 3.1% |  |
| 2018-04-19 | ACET@2004-01-02 | ACET | -0.01221 | -64.1% | 0.7821% | 3.1% |  |
| 2020-03-09 | PUMP@2017-03-17 | PUMP | -0.01867 | -41.8% | 0.7799% | 3.1% |  |
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.01696 | 45.2% | -0.7668% | -3.0% |  |
| 2018-11-07 | MDXG@2013-04-25 | MDXG | -0.01789 | -41.2% | 0.7364% | 2.9% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00852 | 85.8% | -0.7310% | -2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.73

- Top 1% of name-days: -125% of the gross P&L (41% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 2.12% against 2.41%).
- Against the market: long side -0.24% a year (Sharpe -0.12), short side 2.61% (Sharpe 0.65; positive = its names lagged the market); long share -10%. Raw: long 7.63%, short -5.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | 1.49% | 0.64 | 0.40 |
| mid | 31% | 0.75% | 0.35 | 0.33 |
| high | 7% | 0.17% | 0.09 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APPY@2007-08-28 | RIOT | 0.311% | 12.9% | 439 |
| MARA@2014-07-28 | MARA | -0.254% | -10.6% | 251 |
| PTC@2004-01-02 | PAR | -0.214% | -8.9% | 442 |
| PUMP@2017-03-17 | PUMP | 0.211% | 8.8% | 525 |
| FLR@2004-01-02 | FLR | -0.202% | -8.4% | 2517 |
| TSE@2014-06-12 | TSE | 0.178% | 7.4% | 1471 |
| NTN@2004-01-02 | BTX | 0.171% | 7.1% | 127 |
| TDSC@2004-01-02 | DDD | -0.166% | -6.9% | 2434 |
| ANF@2004-01-02 | ANF | -0.165% | -6.8% | 2517 |
| VRA@2010-10-21 | VRA | 0.157% | 6.5% | 2075 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.01405 | -75.9% | 1.0660% | 4.4% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.01376 | 76.2% | -1.0482% | -4.4% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.01586 | 64.9% | -1.0288% | -4.3% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00963 | -85.4% | 0.8220% | 3.4% | yes |
| 2018-02-16 | APPY@2007-08-28 | RIOT | -0.02347 | -33.4% | 0.7834% | 3.3% |  |
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.01704 | 45.2% | -0.7706% | -3.2% |  |
| 2018-04-19 | ACET@2004-01-02 | ACET | -0.01184 | -64.1% | 0.7583% | 3.2% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00855 | 85.8% | -0.7339% | -3.1% |  |
| 2018-11-07 | MDXG@2013-04-25 | MDXG | -0.01747 | -41.2% | 0.7189% | 3.0% |  |
| 2020-03-09 | PUMP@2017-03-17 | PUMP | -0.01708 | -41.8% | 0.7133% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.27 | -0.33 | -0.37 |

## Trials

Trials in this window, every evaluation counted: **13,638**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
