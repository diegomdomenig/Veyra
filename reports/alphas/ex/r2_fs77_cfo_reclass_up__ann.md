# r2_fs77_cfo_reclass_up__ann

As the main score, annual periods only (10-K prior years).

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.06** |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.01 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | -0.03 / -0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -292% / 51% / -375% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 0.61 |
| IC t-stat (Newey-West, 10 lags) | 1.97 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0026 / 0.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.25 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -0.75% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.10% / -0.11% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.06 | -0.03 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.08 | -0.05 |
| residual Sharpe after momentum and reversal | -0.01 | -0.05 |
| Sharpe, gross, returns clipped at ±30% | -0.03 | -0.00 |
| rank IC x 100 | 0.31 | 0.52 |
| IC t-stat | 1.97 | 2.99 |
| P&L t-stat, gross, unsmoothed | -0.25 | -0.16 |
| Sharpe, gross, best-net half-life | -0.06 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.16 |
| best-net half-life | 5 | 5 |
| style R² | 0.03 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.06 | **-0.01** | -0.08 | -0.01 | 0.01 |
| unsmoothed (h0) | -0.08 | -0.03 | -0.08 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.01 | 0.04 | -0.00 | -0.01 | -0.01 | -0.09 | 0.02 | -0.06 | 0.01 | 0.10 | 0.07 | 0.08 | 0.02 | -0.06 | 0.03 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | -0.08 | -0.90% | 0.41% | 3.3% |
| 2 | -0.26 | -0.09 | -0.85% | 0.35% | 2.8% |
| 5 | -0.23 | -0.06 | -0.75% | 0.33% | 2.7% |
| 10 | -0.24 | -0.07 | -0.78% | 0.32% | 2.6% |
| 20 | -0.25 | -0.09 | -0.82% | 0.31% | 2.5% |
| 40 | -0.26 | -0.09 | -0.82% | 0.30% | 2.4% |
| 60 | -0.31 | -0.14 | -0.95% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.32 | 0.33 | 0.33 | 0.31 | 0.32 | 0.33 | 0.38 | 0.38 | 0.39 | 0.36 | 0.39 | 0.37 | 0.40 | 0.39 | 0.33 | 0.31 | 0.33 | 0.34 | 0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | -1.06 | -1.27 | -1.17 | -1.41 | -1.06 | -1.27 |
| 2013 | -0.08 | 2.12 | 1.90 | 1.77 | 1.51 | 2.12 | 1.90 |
| 2014 | 0.34 | 1.71 | 1.49 | 1.96 | 1.70 | 1.71 | 1.49 |
| 2015 | 0.62 | -1.23 | -1.45 | -1.12 | -1.37 | -1.23 | -1.45 |
| 2016 | 0.55 | -0.55 | -0.71 | -0.50 | -0.68 | -0.55 | -0.71 |
| 2017 | 1.13 | -1.82 | -2.12 | -1.77 | -2.12 | -1.82 | -2.12 |
| 2018 | 0.72 | -1.28 | -1.53 | -1.20 | -1.47 | -1.28 | -1.53 |
| 2019 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2020 | -0.36 | 1.07 | 0.95 | 1.02 | 0.89 | 1.07 | 0.95 |
| 2021 | 0.03 | -0.71 | -0.85 | -0.83 | -0.99 | -0.71 | -0.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.06

- Top 1% of name-days: -292% of the gross P&L (51% of the absolute contributions); top 10 names: -375%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.10% against -0.20%).
- Against the market: long side -0.10% a year (Sharpe -0.03), short side -0.11% (Sharpe -0.04; positive = its names lagged the market); long share 47%. Raw: long 7.56%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -403% | 0.81% | 0.32 | 0.26 |
| mid | 553% | -1.11% | -0.53 | 0.27 |
| high | -51% | 0.10% | 0.04 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NPO@2004-01-02 | NPO | 0.398% | -197.6% | 2152 |
| ENSG@2007-11-09 | ENSG | -0.390% | 193.5% | 2158 |
| LC@2014-12-11 | LC | 0.332% | -164.9% | 673 |
| TSLA@2010-06-29 | TSLA | 0.321% | -159.3% | 2152 |
| DVN@2004-01-02 | DVN | 0.314% | -156.2% | 2191 |
| AZZ@2004-01-02 | AZZ | 0.293% | -145.6% | 2100 |
| TEX@2004-01-02 | TEX | -0.267% | 132.8% | 2191 |
| AAOI@2013-09-26 | AAOI | -0.253% | 125.8% | 1227 |
| GS@2004-01-02 | GS | 0.243% | -120.6% | 2191 |
| CJES@2011-07-29 | CJES | -0.235% | 116.8% | 818 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | MUR@2004-01-02 | MUR | 0.05033 | -42.5% | -2.1390% | 106.4% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | 0.05026 | -37.4% | -1.8798% | 93.5% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | -0.04210 | -39.7% | 1.6699% | -83.1% |  |
| 2020-03-19 | UHS@2004-01-02 | UHS | 0.05082 | 25.3% | 1.2876% | -64.0% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.01887 | -59.5% | -1.1230% | 55.9% |  |
| 2020-03-16 | UHS@2004-01-02 | UHS | 0.05012 | -22.3% | -1.1156% | 55.5% |  |
| 2020-04-01 | ENSG@2007-11-09 | ENSG | -0.04799 | -22.3% | 1.0706% | -53.2% |  |
| 2020-03-19 | ENSG@2007-11-09 | ENSG | -0.05087 | 20.8% | -1.0577% | 52.6% |  |
| 2020-04-29 | MUR@2004-01-02 | MUR | 0.04025 | 26.2% | 1.0534% | -52.4% |  |
| 2020-03-16 | ENSG@2007-11-09 | ENSG | -0.05022 | -20.4% | 1.0239% | -50.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.08

- Top 1% of name-days: -167% of the gross P&L (51% of the absolute contributions); top 10 names: -70%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.18% against -0.27%).
- Against the market: long side -0.25% a year (Sharpe -0.08), short side -0.02% (Sharpe -0.01; positive = its names lagged the market); long share 93%. Raw: long 7.16%, short -7.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -324% | 0.88% | 0.35 | 0.26 |
| mid | 416% | -1.13% | -0.54 | 0.27 |
| high | 8% | -0.02% | -0.01 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NPO@2004-01-02 | NPO | 0.413% | -151.9% | 2142 |
| ENSG@2007-11-09 | ENSG | -0.380% | 139.9% | 2148 |
| LC@2014-12-11 | LC | 0.327% | -120.2% | 673 |
| TSLA@2010-06-29 | TSLA | 0.323% | -119.0% | 2142 |
| X@2004-01-02 | X | -0.302% | 111.0% | 2181 |
| DVN@2004-01-02 | DVN | 0.285% | -105.0% | 2181 |
| TEX@2004-01-02 | TEX | -0.276% | 101.5% | 2181 |
| AZZ@2004-01-02 | AZZ | 0.265% | -97.7% | 2090 |
| CJES@2011-07-29 | CJES | -0.240% | 88.2% | 818 |
| AAOI@2013-09-26 | AAOI | -0.225% | 82.9% | 1217 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | MUR@2004-01-02 | MUR | 0.05038 | -42.5% | -2.1408% | 78.9% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | 0.05031 | -37.4% | -1.8815% | 69.3% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | -0.04084 | -39.7% | 1.6200% | -59.7% |  |
| 2020-03-19 | UHS@2004-01-02 | UHS | 0.04880 | 25.3% | 1.2363% | -45.5% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.01885 | -59.5% | -1.1218% | 41.3% |  |
| 2020-04-01 | ENSG@2007-11-09 | ENSG | -0.04752 | -22.3% | 1.0600% | -39.0% |  |
| 2020-04-29 | MUR@2004-01-02 | MUR | 0.04022 | 26.2% | 1.0525% | -38.8% |  |
| 2020-03-16 | UHS@2004-01-02 | UHS | 0.04638 | -22.3% | -1.0322% | 38.0% |  |
| 2020-03-19 | ENSG@2007-11-09 | ENSG | -0.04884 | 20.8% | -1.0154% | 37.4% |  |
| 2021-06-25 | IPOA@2017-09-29 | SPCE | 0.02545 | 38.9% | 0.9894% | -36.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.31 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **31,138**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
