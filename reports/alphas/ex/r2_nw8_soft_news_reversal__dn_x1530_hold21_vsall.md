# r2_nw8_soft_news_reversal__dn_x1530_hold21_vsall

__dn_hold21_vsall scoring minus (z[k] + z1530[k+1]): soft drops keep falling on k+1 (event study), so the further fall to 15:30 of k+1 is bought too.

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.06** |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.11 / -0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.08 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1731% / 19% / 567% |
| rank IC (1 session ahead), mean | -0.0039 |
| IC information ratio, annualised | -0.71 |
| IC t-stat (Newey-West, 10 lags) | -2.47 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | -0.0017 / -0.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.09 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.63 |
| annual return, net of 5 bps | -0.54% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.05% / 0.07% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.56.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.06 | 0.02 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.03 | 0.01 |
| residual Sharpe after momentum and reversal | 0.11 | -0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.08 | 0.05 |
| rank IC x 100 | -0.39 | -0.04 |
| IC t-stat | -2.47 | -0.30 |
| P&L t-stat, gross, unsmoothed | 0.09 | 0.02 |
| Sharpe, gross, best-net half-life | 0.06 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | -0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.22 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.06 | **0.11** | -0.09 | 0.03 | 0.06 |
| unsmoothed (h0) | 0.03 | -0.17 | -0.03 | 0.17 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.12 | 0.16 | -0.19 | 0.19 | 0.23 | -0.21 | -0.04 | -0.05 | -0.23 | 0.08 | 0.08 | -0.11 | -0.01 | 0.05 | 0.22 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.77 | 0.03 | -1.85% | 1.67% | 13.3% |
| 2 | -0.73 | -0.11 | -1.65% | 1.14% | 9.1% |
| 5 | -0.72 | -0.16 | -1.52% | 0.94% | 7.4% |
| 10 | -0.63 | -0.12 | -1.23% | 0.75% | 6.0% |
| 20 | -0.46 | 0.00 | -0.82% | 0.57% | 4.6% |
| 40 | -0.35 | 0.06 | -0.59% | 0.44% | 3.5% |
| 60 | -0.32 | 0.06 | -0.54% | 0.40% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.39 | -0.39 | -0.39 | -0.38 | -0.37 | -0.35 | -0.32 | -0.28 | -0.26 | -0.23 | -0.22 | -0.25 | -0.27 | -0.28 | -0.22 | -0.25 | -0.25 | -0.24 | -0.22 | -0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.42 | -0.52 | -0.86 | -1.75 | -2.71 | -0.52 | -0.86 |
| 2013 | -0.04 | 2.10 | 1.61 | 1.52 | 0.63 | 2.10 | 1.61 |
| 2014 | -0.92 | 0.24 | -0.32 | -0.19 | -1.33 | 0.24 | -0.32 |
| 2015 | -0.49 | -1.48 | -1.92 | -1.11 | -2.00 | -1.48 | -1.92 |
| 2016 | 0.03 | -0.71 | -1.09 | -0.56 | -1.41 | -0.71 | -1.09 |
| 2017 | -0.66 | 0.80 | 0.37 | -0.63 | -1.65 | 0.80 | 0.37 |
| 2018 | -0.31 | -0.44 | -0.83 | 0.04 | -0.76 | -0.44 | -0.83 |
| 2019 | -0.34 | -0.52 | -0.90 | -1.29 | -2.07 | -0.52 | -0.90 |
| 2020 | -0.64 | 1.84 | 1.52 | 2.28 | 1.74 | 1.84 | 1.52 |
| 2021 | -0.08 | -0.72 | -1.04 | 0.42 | -0.28 | -0.72 | -1.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.06

- Top 1% of name-days: 1731% of the gross P&L (19% of the absolute contributions); top 10 names: 567%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.13% against 0.11%).
- Against the market: long side 0.05% a year (Sharpe 0.03), short side 0.07% (Sharpe 0.06; positive = its names lagged the market); long share 43%. Raw: long 7.91%, short -7.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 748% | 0.81% | 0.63 | 0.20 |
| mid | -783% | -0.85% | -0.67 | 0.29 |
| high | 135% | 0.15% | 0.12 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.161% | 149.0% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.146% | 135.1% | 985 |
| FB@2012-05-18 | FB | 0.130% | 119.7% | 2162 |
| BVSN@2004-01-02 | BVSN | -0.074% | -68.4% | 231 |
| MSFT@2004-01-02 | MSFT | 0.069% | 63.9% | 2517 |
| P@2011-06-15 |  | 0.066% | 61.1% | 1635 |
| BODY@2010-10-15 | BODY | -0.066% | -60.9% | 399 |
| TWTR@2013-11-07 | TWTR | 0.062% | 57.5% | 1803 |
| LYFT@2019-03-29 | LYFT | 0.061% | 56.5% | 442 |
| BA@2004-01-02 | BA | 0.058% | 53.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00644 | -81.2% | -0.5224% | -48.3% | yes |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00691 | 72.7% | 0.5021% | 46.4% |  |
| 2018-10-31 | MAXR@2017-10-10 | MAXR | 0.01052 | -44.9% | -0.4724% | -43.7% |  |
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.00922 | -48.6% | -0.4478% | -41.4% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | 0.01122 | 37.5% | 0.4204% | 38.9% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.00456 | 81.1% | 0.3697% | 34.2% |  |
| 2012-06-18 | BODY@2010-10-15 | BODY | 0.00735 | -48.6% | -0.3571% | -33.0% |  |
| 2018-08-31 | SWB@2004-01-02 | AOBC | 0.00633 | 43.6% | 0.2759% | 25.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00167 | 151.2% | 0.2529% | 23.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00264 | -92.8% | -0.2449% | -22.6% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.03

- Top 1% of name-days: 5236% of the gross P&L (32% of the absolute contributions); top 10 names: 389%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.24% against 0.07%).
- Against the market: long side 0.08% a year (Sharpe 0.03), short side -0.00% (Sharpe -0.00; positive = its names lagged the market); long share 104%. Raw: long 7.94%, short -7.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -47% | -0.03% | -0.03 | 0.19 |
| mid | -832% | -0.58% | -0.38 | 0.27 |
| high | 979% | 0.68% | 0.38 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.203% | 290.8% | 2517 |
| PCG@2004-01-02 | PCG | -0.140% | -201.4% | 2517 |
| UAUA@2006-02-02 | UAL | 0.104% | 149.7% | 2517 |
| GEB@2004-01-02 | INO | 0.103% | 147.1% | 1305 |
| AMC@2013-12-18 | AMC | 0.092% | 131.8% | 1491 |
| HA@2004-01-02 | HA | -0.091% | -130.4% | 2370 |
| ERI@2014-09-22 | CZR | 0.088% | 126.5% | 1177 |
| CLN@2004-01-02 | CLSN | -0.087% | -124.8% | 21 |
| WYNN@2004-01-02 | WYNN | -0.086% | -123.6% | 2517 |
| SINA@2004-01-02 |  | 0.086% | 123.5% | 2327 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.01062 | -81.2% | -0.8622% | -123.8% | yes |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00828 | 92.6% | 0.7666% | 110.1% |  |
| 2018-07-26 | SVU@2004-01-02 | SVU | 0.00994 | 65.4% | 0.6499% | 93.4% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00842 | 72.9% | 0.6134% | 88.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00295 | 171.6% | -0.5061% | -72.7% |  |
| 2012-09-24 | QSC@2004-01-02 | QCOR | 0.01287 | -36.7% | -0.4719% | -67.8% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00807 | -58.4% | -0.4715% | -67.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00489 | -92.8% | -0.4538% | -65.2% | yes |
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.00923 | -48.6% | -0.4483% | -64.4% |  |
| 2019-12-30 | WVE@2015-11-11 | WVE | 0.00902 | -49.5% | -0.4461% | -64.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | -0.24 | -0.28 |

## Trials

Trials in this window, every evaluation counted: **65,382**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
