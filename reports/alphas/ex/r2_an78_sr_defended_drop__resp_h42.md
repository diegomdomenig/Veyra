# r2_an78_sr_defended_drop__resp_h42

As ctrl_resp, DECAY over 42 sessions.

Family AN, catalogue idea AN78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.75 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.86 / 0.79 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.81 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 276% / 22% / 18% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.43 |
| IC t-stat (Newey-West, 10 lags) | 1.41 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | -0.0015 / -0.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.35 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.21 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | 0.48% |
| daily turnover | 5.7% |
| cost-model cost a year | 1.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.23% / 0.22% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.55 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 0.75 | 0.53 |
| residual Sharpe after momentum and reversal | 0.86 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.53 |
| rank IC x 100 | 0.20 | -0.21 |
| IC t-stat | 1.41 | -1.69 |
| P&L t-stat, gross, unsmoothed | 2.35 | 1.74 |
| Sharpe, gross, best-net half-life | 0.74 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.15 |
| best-net half-life | 5 | 5 |
| style R² | 0.20 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.76 | **0.86** | -0.14 | 0.05 | 0.11 |
| unsmoothed (h0) | 0.75 | 0.79 | -0.13 | 0.08 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.04 | -0.24 | 0.05 | -0.02 | 0.06 | -0.37 | -0.02 | -0.06 | 0.02 | 0.15 | 0.15 | 0.20 | 0.15 | -0.10 | 0.20 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.08 | 0.75 | 0.17% | 1.10% | 8.8% |
| 2 | 0.21 | 0.76 | 0.41% | 0.84% | 6.7% |
| 5 | 0.24 | 0.74 | 0.48% | 0.72% | 5.7% |
| 10 | 0.24 | 0.69 | 0.46% | 0.61% | 4.8% |
| 20 | 0.15 | 0.55 | 0.27% | 0.50% | 3.9% |
| 40 | 0.02 | 0.37 | 0.03% | 0.41% | 3.2% |
| 60 | 0.00 | 0.34 | 0.01% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.19 | 0.16 | 0.14 | 0.13 | 0.10 | 0.10 | 0.09 | 0.12 | 0.17 | 0.15 | 0.15 | 0.14 | 0.13 | 0.13 | 0.15 | 0.19 | 0.17 | 0.17 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.27 | 1.35 | 0.72 | 1.29 | 0.50 | 1.05 | 0.48 |
| 2013 | 0.35 | -0.84 | -1.53 | -0.90 | -1.72 | -0.60 | -1.23 |
| 2014 | 0.51 | 0.93 | 0.41 | 1.37 | 0.67 | 0.68 | 0.23 |
| 2015 | 0.22 | 0.03 | -0.59 | -0.20 | -0.96 | 0.36 | -0.18 |
| 2016 | 0.28 | 1.70 | 1.05 | 1.78 | 0.97 | 1.74 | 1.16 |
| 2017 | -0.52 | -1.65 | -2.31 | -1.83 | -2.63 | -1.41 | -2.00 |
| 2018 | -0.75 | 2.09 | 1.42 | 2.57 | 1.75 | 1.68 | 1.08 |
| 2019 | -0.30 | 0.16 | -0.48 | 0.06 | -0.70 | 0.26 | -0.32 |
| 2020 | 0.25 | 1.16 | 0.76 | 1.08 | 0.61 | 1.21 | 0.83 |
| 2021 | 0.69 | 1.77 | 1.35 | 1.65 | 1.15 | 1.61 | 1.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.76

- Top 1% of name-days: 276% of the gross P&L (22% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 1.52% against 1.50%).
- Against the market: long side 1.21% a year (Sharpe 0.58), short side 0.30% (Sharpe 0.23; positive = its names lagged the market); long share 80%. Raw: long 9.07%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.23% | 0.19 | 0.26 |
| mid | 26% | 0.39% | 0.31 | 0.33 |
| high | 59% | 0.88% | 0.67 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EVH@2015-06-05 | EVH | 0.114% | 7.6% | 1300 |
| GME@2004-01-02 | GME | -0.109% | -7.3% | 2285 |
| KBH@2004-01-02 | KBH | 0.094% | 6.3% | 2517 |
| SOLR@2008-07-24 |  | -0.092% | -6.1% | 506 |
| PBYI@2012-10-19 | PBYI | 0.092% | 6.1% | 1951 |
| VRX@2004-01-02 | BHC | -0.066% | -4.4% | 2517 |
| CREE@2004-01-02 | WOLF | 0.061% | 4.0% | 2517 |
| VSTO@2015-02-10 | VSTO | 0.061% | 4.0% | 1491 |
| MWK@2019-06-12 | ATER | 0.059% | 3.9% | 169 |
| P@2011-06-15 |  | 0.057% | 3.8% | 1635 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00413 | 295.4% | 1.2191% | 8.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00540 | -92.8% | -0.5012% | -3.3% | yes |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00462 | 78.6% | 0.3632% | 2.4% |  |
| 2020-06-29 | ICPT@2012-10-11 | ICPT | 0.00913 | -39.7% | -0.3627% | -2.4% |  |
| 2020-07-17 | EVH@2015-06-05 | EVH | 0.01671 | 19.6% | 0.3270% | 2.2% |  |
| 2020-09-02 | CORT@2004-04-14 | CORT | 0.00526 | 58.5% | 0.3077% | 2.0% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | 0.00588 | 52.1% | 0.3067% | 2.0% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00398 | 74.6% | 0.2968% | 2.0% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | 0.00553 | 51.2% | 0.2834% | 1.9% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | 0.00530 | -51.9% | -0.2751% | -1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.75

- Top 1% of name-days: 273% of the gross P&L (22% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 1.56% against 1.52%).
- Against the market: long side 1.12% a year (Sharpe 0.51), short side 0.41% (Sharpe 0.31; positive = its names lagged the market); long share 73%. Raw: long 8.98%, short -7.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.26% | 0.21 | 0.26 |
| mid | 21% | 0.32% | 0.26 | 0.33 |
| high | 62% | 0.94% | 0.69 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EVH@2015-06-05 | EVH | 0.112% | 7.3% | 1300 |
| GME@2004-01-02 | GME | -0.095% | -6.3% | 2285 |
| SOLR@2008-07-24 |  | -0.094% | -6.2% | 506 |
| KBH@2004-01-02 | KBH | 0.091% | 6.0% | 2517 |
| VRX@2004-01-02 | BHC | -0.069% | -4.6% | 2517 |
| P@2011-06-15 |  | 0.065% | 4.3% | 1635 |
| VSTO@2015-02-10 | VSTO | 0.065% | 4.3% | 1491 |
| CREE@2004-01-02 | WOLF | 0.060% | 3.9% | 2517 |
| MWK@2019-06-12 | ATER | 0.057% | 3.8% | 169 |
| PBYI@2012-10-19 | PBYI | 0.056% | 3.7% | 1951 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00292 | 295.4% | 0.8632% | 5.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00567 | -92.8% | -0.5255% | -3.5% | yes |
| 2020-06-29 | ICPT@2012-10-11 | ICPT | 0.00948 | -39.7% | -0.3768% | -2.5% |  |
| 2020-07-17 | EVH@2015-06-05 | EVH | 0.01704 | 19.6% | 0.3336% | 2.2% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00446 | 74.6% | 0.3329% | 2.2% |  |
| 2020-09-02 | CORT@2004-04-14 | CORT | 0.00520 | 58.5% | 0.3042% | 2.0% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | 0.00566 | 51.2% | 0.2899% | 1.9% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00368 | 78.6% | 0.2891% | 1.9% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.00550 | -50.7% | -0.2788% | -1.8% |  |
| 2020-01-16 | SIG@2004-11-16 | SIG | 0.00693 | 40.2% | 0.2784% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.46 | 0.24 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **94,271**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
