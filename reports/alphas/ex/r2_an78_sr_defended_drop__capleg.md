# r2_an78_sr_defended_drop__capleg

Capitulated leg: shocks with def < 0 only, against every other universe name at 0 (ungated z), DECAY 21.

Family AN, catalogue idea AN78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.27** |
| Sharpe, gross, unsmoothed | -0.61 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.68 / -0.63 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.32 / -0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 304% / 17% / 1% |
| rank IC (1 session ahead), mean | -0.0032 |
| IC information ratio, annualised | -0.59 |
| IC t-stat (Newey-West, 10 lags) | -1.73 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0040 / -1.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.09 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.55 |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -1.25% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.26% / -0.34% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.27 | -0.17 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.61 | -0.39 |
| residual Sharpe after momentum and reversal | -0.68 | -0.20 |
| Sharpe, gross, returns clipped at ±30% | -0.32 | -0.16 |
| rank IC x 100 | -0.32 | 0.20 |
| IC t-stat | -1.73 | 1.25 |
| P&L t-stat, gross, unsmoothed | -2.09 | -1.33 |
| Sharpe, gross, best-net half-life | -0.27 | -0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.55 | -0.41 |
| best-net half-life | 60 | 60 |
| style R² | 0.53 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.27 | **-0.68** | 0.33 | -0.01 | 0.44 |
| unsmoothed (h0) | -0.61 | -0.63 | 0.19 | -0.12 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.10 | 0.37 | -0.05 | 0.02 | -0.00 | 0.66 | -0.01 | 0.25 | 0.02 | -0.28 | -0.28 | -0.32 | -0.31 | 0.22 | 0.53 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.31 | -0.61 | -4.03% | 1.92% | 15.3% |
| 2 | -1.07 | -0.55 | -3.27% | 1.35% | 10.7% |
| 5 | -0.97 | -0.52 | -2.78% | 1.05% | 8.3% |
| 10 | -0.89 | -0.51 | -2.41% | 0.79% | 6.3% |
| 20 | -0.68 | -0.35 | -1.73% | 0.59% | 4.7% |
| 40 | -0.58 | -0.28 | -1.34% | 0.44% | 3.5% |
| 60 | -0.55 | -0.27 | -1.25% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.32 | -0.33 | -0.30 | -0.25 | -0.11 | -0.08 | -0.09 | -0.08 | -0.04 | -0.17 | -0.17 | -0.20 | -0.21 | -0.24 | -0.23 | -0.22 | -0.29 | -0.27 | -0.24 | -0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.57 | -0.89 | -1.19 | -1.20 | -1.99 | -0.89 | -1.19 |
| 2013 | -0.30 | 0.65 | 0.27 | 1.06 | 0.27 | 0.65 | 0.27 |
| 2014 | -0.96 | 0.37 | 0.03 | -1.41 | -2.06 | 0.37 | 0.03 |
| 2015 | -0.37 | 0.27 | 0.00 | 1.16 | 0.39 | 0.27 | 0.00 |
| 2016 | 0.10 | -1.51 | -1.86 | -1.14 | -1.95 | -1.51 | -1.86 |
| 2017 | 0.18 | 1.23 | 0.93 | 0.45 | -0.43 | 1.23 | 0.93 |
| 2018 | 1.16 | -0.87 | -1.18 | -2.52 | -3.45 | -0.87 | -1.18 |
| 2019 | 0.02 | -0.91 | -1.22 | -0.40 | -1.13 | -0.91 | -1.22 |
| 2020 | -0.99 | -0.64 | -0.86 | -0.89 | -1.34 | -0.64 | -0.86 |
| 2021 | -0.92 | -0.12 | -0.33 | -1.09 | -1.66 | -0.12 | -0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.27

- Top 1% of name-days: 304% of the gross P&L (17% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe -0.32 (return a year -0.72% against -0.61%).
- Against the market: long side -0.26% a year (Sharpe -0.19), short side -0.34% (Sharpe -0.18; positive = its names lagged the market); long share 43%. Raw: long 7.60%, short -8.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -10% | 0.06% | 0.05 | 0.31 |
| mid | 49% | -0.30% | -0.26 | 0.34 |
| high | 60% | -0.37% | -0.28 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.091% | -14.8% | 506 |
| FLGT@2016-09-29 | FLGT | -0.076% | 12.5% | 442 |
| PI@2016-07-21 | PI | -0.065% | 10.6% | 1113 |
| TSLA@2010-06-29 | TSLA | 0.057% | -9.3% | 2517 |
| MWK@2019-06-12 | ATER | -0.055% | 9.0% | 169 |
| ELF@2016-09-22 | ELF | -0.051% | 8.3% | 1070 |
| BLUE@2013-06-19 | BLUE | 0.049% | -7.9% | 1868 |
| AAVL@2014-07-31 | ADVM | -0.048% | 7.8% | 650 |
| VNCE@2013-11-22 | VNCE | 0.045% | -7.4% | 188 |
| GME@2004-01-02 | GME | 0.045% | -7.4% | 2285 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00465 | -92.8% | 0.4313% | -7.0% | yes |
| 2012-06-18 | BODY@2010-10-15 | BODY | -0.00697 | -48.6% | 0.3387% | -5.5% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00411 | 78.6% | -0.3235% | 5.3% |  |
| 2021-09-13 | MWK@2019-06-12 | ATER | -0.00558 | 52.4% | -0.2924% | 4.8% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00515 | -55.0% | 0.2831% | -4.6% |  |
| 2012-05-31 | END@2004-06-15 | END | -0.00398 | 70.5% | -0.2809% | 4.6% |  |
| 2014-11-05 | ENPH@2012-03-30 | ENPH | -0.01216 | -22.8% | 0.2767% | -4.5% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00519 | -51.9% | 0.2693% | -4.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00230 | 112.4% | -0.2586% | 4.2% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.00513 | 50.0% | -0.2567% | 4.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.61

- Top 1% of name-days: 297% of the gross P&L (37% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe -0.70 (return a year -2.05% against -1.88%).
- Against the market: long side -0.46% a year (Sharpe -0.26), short side -1.42% (Sharpe -0.42; positive = its names lagged the market); long share 24%. Raw: long 6.21%, short -8.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | -0.27% | -0.15 | 0.27 |
| mid | 19% | -0.35% | -0.20 | 0.31 |
| high | 67% | -1.26% | -0.64 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.218% | -11.6% | 479 |
| MWK@2019-06-12 | ATER | -0.127% | 6.8% | 112 |
| SIG@2004-11-16 | SIG | -0.127% | 6.7% | 2297 |
| PCG@2004-01-02 | PCG | -0.124% | 6.6% | 2297 |
| MW@2004-01-02 | TLRD | 0.123% | -6.6% | 1882 |
| OCN@2004-01-02 | OCN | 0.120% | -6.4% | 1078 |
| WVE@2015-11-11 | WVE | 0.110% | -5.8% | 491 |
| MRTX@2013-07-15 | MRTX | 0.106% | -5.7% | 952 |
| PLCE@2004-01-02 | PLCE | -0.091% | 4.9% | 2297 |
| TSRO@2012-06-28 |  | -0.089% | 4.8% | 1357 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01874 | -92.8% | 1.7379% | -9.3% | yes |
| 2020-09-02 | CORT@2004-04-14 | CORT | -0.01669 | 58.5% | -0.9757% | 5.2% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.01885 | 51.2% | -0.9661% | 5.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.01257 | 74.6% | -0.9376% | 5.0% |  |
| 2019-12-30 | WVE@2015-11-11 | WVE | -0.01812 | -49.5% | 0.8962% | -4.8% |  |
| 2020-01-16 | SIG@2004-11-16 | SIG | -0.02191 | 40.2% | -0.8809% | 4.7% |  |
| 2015-01-13 | OCN@2004-01-02 | OCN | -0.02305 | -36.2% | 0.8337% | -4.4% |  |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | -0.01480 | 45.6% | -0.6752% | 3.6% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.01201 | -51.9% | 0.6227% | -3.3% |  |
| 2014-10-10 | SOLR@2008-07-24 | GTAT | -0.01596 | -37.2% | 0.5939% | -3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.47 | -0.24 | -0.15 |

## Trials

Trials in this window, every evaluation counted: **94,103**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
