# r2_fc8_profit_trend__lvl_tr

Mean of the centred ranks of the gross-profitability level (__ctrl_gpa) and the main slope: profitable and improving.

Family FU-C, catalogue idea FC8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.90 / 0.82 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.91 / 0.83 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -10% / 12% / 12% |
| rank IC (1 session ahead), mean | 0.0060 |
| IC information ratio, annualised | 1.68 |
| IC t-stat (Newey-West, 10 lags) | 5.16 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0060 / 5.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.49 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.65 |
| Sharpe, net, traded one session later | 0.66 |
| Sharpe, net of the cost model ($100M) | 0.42 |
| annual return, net of 5 bps | 1.32% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.77% / 0.07% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 54% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.39 |
| best-gross half-life | 60 | 10 |
| Sharpe, gross, unsmoothed | 0.83 | 0.38 |
| residual Sharpe after momentum and reversal | 0.90 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.39 |
| rank IC x 100 | 0.60 | 0.60 |
| IC t-stat | 5.16 | 4.44 |
| P&L t-stat, gross, unsmoothed | 2.49 | 1.15 |
| Sharpe, gross, best-net half-life | 0.91 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.65 | 0.20 |
| best-net half-life | 60 | 10 |
| style R² | 0.41 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.91 | **0.90** | 0.24 | -0.04 | 0.28 |
| unsmoothed (h0) | 0.83 | 0.82 | 0.28 | -0.04 | 0.37 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.20 | 0.02 | 0.02 | 0.06 | -0.06 | 0.46 | 0.07 | 0.37 | 0.07 | -0.26 | -0.41 | -0.15 | -0.32 | 0.32 | 0.41 | 0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.52 | 0.83 | 1.09% | 0.38% | 3.0% |
| 2 | 0.56 | 0.83 | 1.16% | 0.32% | 2.6% |
| 5 | 0.59 | 0.85 | 1.22% | 0.30% | 2.4% |
| 10 | 0.61 | 0.87 | 1.25% | 0.29% | 2.3% |
| 20 | 0.62 | 0.88 | 1.28% | 0.28% | 2.3% |
| 40 | 0.63 | 0.89 | 1.27% | 0.28% | 2.2% |
| 60 | 0.65 | 0.91 | 1.32% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.60 | 0.60 | 0.60 | 0.60 | 0.59 | 0.58 | 0.59 | 0.58 | 0.58 | 0.57 | 0.57 | 0.56 | 0.57 | 0.56 | 0.56 | 0.56 | 0.57 | 0.58 | 0.57 | 0.57 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.59 | -0.61 | -0.93 | 0.02 | -0.36 | -0.61 | -0.93 |
| 2013 | -0.14 | -0.26 | -0.62 | -0.14 | -0.56 | -0.26 | -0.62 |
| 2014 | 1.02 | 2.95 | 2.64 | 2.89 | 2.50 | 2.95 | 2.64 |
| 2015 | 1.12 | 1.77 | 1.51 | 1.38 | 1.08 | 1.77 | 1.51 |
| 2016 | -0.06 | -1.04 | -1.25 | -0.94 | -1.19 | -1.04 | -1.25 |
| 2017 | 1.17 | 1.00 | 0.74 | 1.33 | 1.03 | 1.00 | 0.74 |
| 2018 | 1.05 | 2.48 | 2.23 | 2.27 | 1.97 | 2.48 | 2.23 |
| 2019 | 0.00 | -0.38 | -0.67 | -0.80 | -1.15 | -0.38 | -0.67 |
| 2020 | 0.16 | 1.02 | 0.79 | 0.21 | -0.04 | 1.02 | 0.79 |
| 2021 | 1.09 | 2.22 | 1.99 | 2.64 | 2.35 | 2.22 | 1.99 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.91

- Top 1% of name-days: -10% of the gross P&L (12% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 1.82% against 1.84%).
- Against the market: long side 1.77% a year (Sharpe 0.93), short side 0.07% (Sharpe 0.05; positive = its names lagged the market); long share 96%. Raw: long 9.64%, short -7.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.77% | 0.74 | 0.30 |
| mid | 46% | 0.84% | 0.83 | 0.32 |
| high | 13% | 0.23% | 0.23 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLGT@2016-09-29 | FLGT | 0.062% | 3.4% | 442 |
| MED@2004-01-02 | MED | 0.058% | 3.1% | 2113 |
| CROX@2006-02-08 | CROX | 0.057% | 3.1% | 2121 |
| STRP@2013-08-01 |  | -0.055% | -3.0% | 565 |
| CSC@2004-01-02 |  | -0.053% | -2.9% | 1146 |
| MU@2004-01-02 | MU | -0.053% | -2.9% | 2308 |
| DDS@2004-01-02 | DDS | 0.052% | 2.8% | 2460 |
| RUBI@2014-04-02 | MGNI | 0.052% | 2.8% | 795 |
| MNK@2013-07-01 | MNK | 0.048% | 2.6% | 1026 |
| ETSY@2015-04-16 | ETSY | 0.048% | 2.6% | 1219 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00220 | 151.2% | -0.3329% | -1.8% |  |
| 2012-04-18 | UNA@2004-01-02 | IN | 0.00838 | -27.6% | -0.2308% | -1.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00129 | 172.2% | -0.2223% | -1.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00190 | 112.4% | 0.2135% | 1.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00226 | -92.8% | 0.2095% | 1.1% | yes |
| 2012-02-08 | CSC@2004-01-02 | CSC | -0.01101 | 18.5% | -0.2041% | -1.1% |  |
| 2012-07-26 | QSII@2004-01-02 | QSII | 0.00562 | -32.5% | -0.1828% | -1.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00198 | 91.1% | 0.1807% | 1.0% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00251 | 68.6% | -0.1720% | -0.9% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | 0.00323 | 51.7% | 0.1669% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.83

- Top 1% of name-days: -23% of the gross P&L (12% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 1.71% against 1.72%).
- Against the market: long side 1.69% a year (Sharpe 0.88), short side 0.03% (Sharpe 0.02; positive = its names lagged the market); long share 98%. Raw: long 9.56%, short -7.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.73% | 0.71 | 0.30 |
| mid | 40% | 0.68% | 0.66 | 0.32 |
| high | 18% | 0.32% | 0.30 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLGT@2016-09-29 | FLGT | 0.059% | 3.4% | 442 |
| LE@2014-04-07 | LE | 0.057% | 3.3% | 1653 |
| MED@2004-01-02 | MED | 0.055% | 3.2% | 2113 |
| STRP@2013-08-01 |  | -0.050% | -2.9% | 565 |
| ETSY@2015-04-16 | ETSY | 0.049% | 2.9% | 1219 |
| RUBI@2014-04-02 | MGNI | 0.047% | 2.7% | 795 |
| INTU@2004-01-02 | INTU | 0.047% | 2.7% | 2505 |
| LOGI@2004-01-02 | LOGI | 0.046% | 2.7% | 2413 |
| NVDA@2004-01-02 | NVDA | 0.046% | 2.6% | 2517 |
| AMD@2004-01-02 | AMD | 0.045% | 2.6% | 1385 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00210 | 151.2% | -0.3169% | -1.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00248 | -92.8% | 0.2302% | 1.3% | yes |
| 2012-04-18 | UNA@2004-01-02 | IN | 0.00762 | -27.6% | -0.2098% | -1.2% |  |
| 2012-02-08 | CSC@2004-01-02 | CSC | -0.01111 | 18.5% | -0.2059% | -1.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00179 | 112.4% | 0.2011% | 1.2% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00196 | 91.1% | 0.1785% | 1.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00102 | 172.2% | -0.1763% | -1.0% |  |
| 2012-07-26 | QSII@2004-01-02 | QSII | 0.00539 | -32.5% | -0.1752% | -1.0% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | 0.00336 | 51.7% | 0.1739% | 1.0% |  |
| 2021-07-09 | STMP@2004-01-02 | STMP | 0.00242 | 64.0% | 0.1550% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.76 | 0.53 |

## Trials

Trials in this window, every evaluation counted: **39,902**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
