# r2_an79_sr_confirmed_move

Large moves that analysts confirm continue, those they ignore revert (Benzinga analyst items): shock day d with |z[d]| = |ar[d]| / sigma[d] >= 2.5, s = sign(z[d]); conf = distinct brokers with a signed item (rating change, else target direction) equal to s minus those with -s, items known in d .. d+2; x = s min(conf, 5) / 2 if conf >= 2, x = -0.5 s if NB[d-1] >= 4 brokers and no item at all in d .. d+2; DECAY(x, d+3, 21) on the shocked line; gated z.

Family AN, catalogue idea AN79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.34 / -0.19 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.60 / 0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -46% / 17% / -7% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.85 |
| IC t-stat (Newey-West, 10 lags) | 2.69 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0041 / 3.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.49 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.15 |
| annual return, net of 5 bps | 0.27% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.97% / 0.08% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.59 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.15 | 0.07 |
| residual Sharpe after momentum and reversal | 0.34 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.65 |
| rank IC x 100 | 0.15 | 0.18 |
| IC t-stat | 2.69 | 2.76 |
| P&L t-stat, gross, unsmoothed | 0.49 | 0.24 |
| Sharpe, gross, best-net half-life | 0.55 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.29 |
| best-net half-life | 40 | 60 |
| style R² | 0.17 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.55 | **0.34** | 0.14 | 0.07 | 0.13 |
| unsmoothed (h0) | 0.15 | -0.19 | 0.18 | 0.23 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.06 | 0.11 | -0.05 | 0.00 | 0.05 | 0.33 | -0.15 | 0.21 | 0.00 | -0.16 | -0.10 | -0.04 | -0.07 | 0.20 | 0.17 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.95 | 0.15 | -2.91% | 3.12% | 24.7% |
| 2 | -0.67 | 0.11 | -1.91% | 1.97% | 15.7% |
| 5 | -0.42 | 0.24 | -1.08% | 1.43% | 11.4% |
| 10 | -0.17 | 0.40 | -0.39% | 1.04% | 8.3% |
| 20 | 0.06 | 0.55 | 0.12% | 0.73% | 5.8% |
| 40 | 0.14 | 0.55 | 0.27% | 0.54% | 4.3% |
| 60 | 0.12 | 0.50 | 0.23% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.13 | 0.14 | 0.13 | 0.10 | 0.10 | 0.10 | 0.09 | 0.11 | 0.13 | 0.13 | 0.15 | 0.12 | 0.16 | 0.16 | 0.13 | 0.10 | 0.08 | 0.09 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 0.98 | 0.56 | -0.12 | -1.39 | 0.98 | 0.56 |
| 2013 | 0.07 | 1.64 | 1.04 | -0.20 | -1.70 | 1.64 | 1.04 |
| 2014 | 0.12 | 0.49 | 0.05 | -0.40 | -1.70 | 0.49 | 0.05 |
| 2015 | -0.16 | 0.49 | 0.06 | -0.71 | -1.95 | 0.49 | 0.06 |
| 2016 | 0.29 | -0.28 | -0.70 | 0.77 | -0.22 | -0.28 | -0.70 |
| 2017 | 0.07 | 0.50 | 0.02 | 0.56 | -0.77 | 0.50 | 0.02 |
| 2018 | 0.13 | 1.99 | 1.53 | -0.65 | -2.02 | 1.99 | 1.53 |
| 2019 | 0.25 | -1.15 | -1.55 | 0.12 | -1.12 | -1.15 | -1.55 |
| 2020 | 0.04 | 0.49 | 0.11 | -0.38 | -1.09 | 0.49 | 0.11 |
| 2021 | 0.65 | 0.89 | 0.58 | 2.15 | 1.17 | 0.89 | 0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.55

- Top 1% of name-days: -46% of the gross P&L (17% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.12% against 1.05%).
- Against the market: long side 0.97% a year (Sharpe 0.54), short side 0.08% (Sharpe 0.06; positive = its names lagged the market); long share 92%. Raw: long 8.83%, short -7.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.03% | 0.04 | 0.15 |
| mid | 30% | 0.31% | 0.29 | 0.33 |
| high | 67% | 0.71% | 0.53 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.092% | 8.7% | 2517 |
| AVII@2004-01-02 | SRPT | -0.085% | -8.1% | 2323 |
| SOLR@2008-07-24 |  | 0.082% | 7.8% | 438 |
| CWEI@2004-01-02 |  | -0.063% | -6.0% | 1194 |
| BE@2018-07-25 | BE | -0.053% | -5.0% | 536 |
| ICPT@2012-10-11 | ICPT | 0.052% | 5.0% | 2006 |
| ESPR@2013-06-26 | ESPR | -0.049% | -4.6% | 1650 |
| URBN@2004-01-02 | URBN | -0.048% | -4.6% | 2517 |
| SFIX@2017-11-17 | SFIX | -0.048% | -4.5% | 767 |
| FB@2012-05-18 | FB | 0.046% | 4.4% | 2122 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00393 | -92.8% | 0.3645% | 3.5% | yes |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00459 | 74.1% | -0.3401% | -3.2% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00443 | -55.0% | 0.2437% | 2.3% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00411 | -51.9% | 0.2129% | 2.0% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.00405 | 51.2% | -0.2075% | -2.0% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.00414 | 50.0% | -0.2070% | -2.0% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.00459 | -44.4% | 0.2042% | 1.9% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00294 | 69.2% | 0.2034% | 1.9% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00265 | 74.6% | -0.1976% | -1.9% |  |
| 2012-11-12 | AVII@2004-01-02 | SRPT | 0.00983 | 19.3% | 0.1892% | 1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.15

- Top 1% of name-days: -371% of the gross P&L (14% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.59% against 0.45%).
- Against the market: long side 0.72% a year (Sharpe 0.25), short side -0.24% (Sharpe -0.09; positive = its names lagged the market); long share 151%. Raw: long 8.57%, short -8.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.04% | 0.03 | 0.14 |
| mid | 2% | 0.01% | 0.00 | 0.33 |
| high | 90% | 0.41% | 0.19 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.235% | -51.9% | 713 |
| SOLR@2008-07-24 |  | 0.122% | 26.9% | 160 |
| SPLK@2012-04-19 | SPLK | -0.114% | -25.3% | 640 |
| FTCH@2018-09-21 | FTCH | 0.114% | 25.2% | 126 |
| TSLA@2010-06-29 | TSLA | 0.113% | 24.9% | 425 |
| FD@2004-01-02 | M | -0.108% | -23.9% | 662 |
| SPWRA@2008-09-30 | SPWR | 0.105% | 23.1% | 982 |
| BCEI@2011-12-15 | BCEI | 0.095% | 21.0% | 410 |
| P@2011-06-15 |  | -0.091% | -20.2% | 437 |
| FTNT@2009-11-18 | FTNT | 0.081% | 17.9% | 857 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00920 | -92.8% | 0.8532% | 18.9% | yes |
| 2016-05-02 | AVII@2004-01-02 | SRPT | -0.02998 | 26.3% | -0.7882% | -17.4% |  |
| 2018-07-25 | NVRO@2014-11-06 | NVRO | -0.01830 | 35.7% | -0.6535% | -14.4% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00760 | 74.6% | -0.5667% | -12.5% |  |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | -0.01179 | 45.6% | -0.5380% | -11.9% |  |
| 2021-06-30 | HAQ.U@2005-07-29 | ALT | 0.01366 | -38.1% | -0.5199% | -11.5% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.01267 | -40.7% | 0.5153% | 11.4% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00594 | -86.4% | -0.5126% | -11.3% | yes |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.00993 | -51.5% | 0.5109% | 11.3% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00808 | -62.2% | -0.5020% | -11.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.18 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **94,313**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
