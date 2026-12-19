# r2_fc31_cfo_resid_10q__eneg

The main where the release's EPS surprise was < 0; other names neutral.

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.46 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.53 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 49% / 17% / 49% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.74 |
| IC t-stat (Newey-West, 10 lags) | 2.16 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 1.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.31 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | 0.00 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | 0.10% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.70% / 0.08% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.51 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.43 | 0.51 |
| residual Sharpe after momentum and reversal | 0.46 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.47 |
| rank IC x 100 | 0.10 | 0.13 |
| IC t-stat | 2.16 | 2.87 |
| P&L t-stat, gross, unsmoothed | 1.31 | 1.49 |
| Sharpe, gross, best-net half-life | 0.49 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.49 | **0.46** | 0.04 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.43 | 0.44 | 0.02 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.00 | -0.01 | -0.04 | 0.01 | -0.10 | 0.13 | -0.01 | 0.02 | 0.02 | -0.00 | -0.04 | 0.07 | 0.00 | 0.06 | 0.05 | 0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | 0.43 | -2.24% | 3.80% | 30.2% |
| 2 | -0.37 | 0.29 | -1.42% | 2.28% | 18.1% |
| 5 | -0.29 | 0.38 | -0.71% | 1.36% | 10.8% |
| 10 | -0.32 | 0.29 | -0.59% | 0.88% | 7.0% |
| 20 | -0.19 | 0.31 | -0.33% | 0.61% | 4.8% |
| 40 | -0.01 | 0.43 | -0.02% | 0.48% | 3.8% |
| 60 | 0.06 | 0.49 | 0.10% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.07 | 0.07 | 0.08 | 0.09 | 0.07 | 0.08 | 0.11 | 0.10 | 0.13 | 0.10 | 0.09 | 0.09 | 0.09 | 0.09 | 0.12 | 0.09 | 0.07 | 0.05 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 1.85 | 1.49 | -0.40 | -1.34 | 1.85 | 1.49 |
| 2013 | 0.42 | 1.63 | 1.13 | 0.63 | -0.41 | 1.63 | 1.13 |
| 2014 | 0.21 | 0.48 | -0.05 | 0.61 | -0.62 | 0.48 | -0.05 |
| 2015 | 0.17 | 1.89 | 1.37 | 0.36 | -0.80 | 1.89 | 1.37 |
| 2016 | 0.03 | 0.13 | -0.30 | 0.87 | -0.04 | 0.13 | -0.30 |
| 2017 | 0.26 | -0.37 | -0.85 | 1.95 | 1.06 | -0.37 | -0.85 |
| 2018 | -0.02 | 2.00 | 1.52 | 1.00 | 0.13 | 2.00 | 1.52 |
| 2019 | -0.05 | 0.59 | 0.08 | 0.06 | -0.91 | 0.59 | 0.08 |
| 2020 | -0.22 | -2.54 | -2.89 | -1.32 | -2.18 | -2.54 | -2.89 |
| 2021 | 0.05 | 0.84 | 0.48 | 0.57 | -0.40 | 0.84 | 0.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.49

- Top 1% of name-days: 49% of the gross P&L (17% of the absolute contributions); top 10 names: 49%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 0.81% against 0.78%).
- Against the market: long side 0.70% a year (Sharpe 0.48), short side 0.08% (Sharpe 0.05; positive = its names lagged the market); long share 89%. Raw: long 8.57%, short -7.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | 0.00 | 0.31 |
| mid | 31% | 0.24% | 0.22 | 0.32 |
| high | 69% | 0.53% | 0.55 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.146% | 18.9% | 849 |
| FSLR@2006-11-17 | FSLR | 0.093% | 12.0% | 2517 |
| ANR@2005-02-15 | ANR | 0.079% | 10.2% | 523 |
| SPWRA@2008-09-30 | SPWR | 0.068% | 8.8% | 2189 |
| HPQ@2004-01-02 | HPQ | 0.065% | 8.4% | 2517 |
| AKS@2004-01-02 | AKS | -0.062% | -8.0% | 430 |
| PRTA@2012-12-21 | PRTA | -0.061% | -7.9% | 1676 |
| TSRO@2012-06-28 |  | -0.061% | -7.9% | 1137 |
| AAOI@2013-09-26 | AAOI | 0.055% | 7.1% | 1400 |
| KNDI@2008-03-18 | KNDI | 0.054% | 7.0% | 937 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00443 | 96.0% | 0.4252% | 5.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00511 | 68.6% | -0.3505% | -4.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00178 | 171.6% | -0.3061% | -4.0% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | 0.00500 | 59.9% | 0.2996% | 3.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00240 | 119.6% | -0.2869% | -3.7% |  |
| 2012-07-27 | ANR@2005-02-15 | ANR | -0.01398 | 20.1% | -0.2812% | -3.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00223 | 121.7% | 0.2712% | 3.5% |  |
| 2012-02-08 | CSC@2004-01-02 | CSC | -0.01341 | 18.5% | -0.2487% | -3.2% |  |
| 2012-02-03 | GNW@2004-05-25 | GNW | 0.01728 | 14.1% | 0.2429% | 3.1% |  |
| 2012-10-31 | WRNC@2004-01-02 | WRC | 0.00611 | 38.7% | 0.2364% | 3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.43

- Top 1% of name-days: 23% of the gross P&L (23% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 1.54% against 1.80%).
- Against the market: long side -0.01% a year (Sharpe -0.00), short side 1.78% (Sharpe 0.48; positive = its names lagged the market); long share -1%. Raw: long 6.97%, short -5.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 122% | 2.19% | 0.75 | 0.28 |
| mid | -56% | -1.01% | -0.39 | 0.29 |
| high | 34% | 0.62% | 0.24 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MU@2004-01-02 | MU | -0.517% | -28.7% | 322 |
| SGH@2017-05-24 | SGH | 0.408% | 22.7% | 99 |
| PVH@2004-01-02 | PVH | -0.263% | -14.6% | 280 |
| AIR@2004-01-02 | AIR | 0.246% | 13.7% | 255 |
| STRP@2013-08-01 | STRP | 0.245% | 13.6% | 85 |
| RHAT@2004-01-02 | RHT | 0.227% | 12.7% | 109 |
| CONN@2004-01-02 | CONN | 0.209% | 11.6% | 167 |
| ZUMZ@2005-05-06 | ZUMZ | -0.204% | -11.4% | 199 |
| FRED@2004-01-02 | FRED | 0.197% | 11.0% | 165 |
| JCP@2004-01-02 | JCP | 0.193% | 10.7% | 164 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-07-10 | SGH@2017-05-24 | SGH | 0.10209 | 24.8% | 2.5331% | 14.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.01613 | 151.2% | 2.4393% | 13.6% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | 0.04093 | 45.4% | 1.8575% | 10.3% |  |
| 2020-04-06 | DDS@2004-01-02 | DDS | 0.04039 | 38.4% | 1.5500% | 8.6% |  |
| 2021-04-07 | FIXX@2018-03-28 | FIXX | 0.05033 | -22.8% | -1.1473% | -6.4% |  |
| 2012-03-29 | PSS@2004-01-02 | PSS | -0.12689 | 8.4% | -1.0666% | -5.9% |  |
| 2015-10-15 | TCS@2013-11-01 | TCS | -0.10874 | 9.0% | -0.9808% | -5.5% |  |
| 2021-04-05 | THLD@2005-02-04 | MTEM | -0.04111 | -23.6% | 0.9682% | 5.4% |  |
| 2012-10-03 | HPQ@2004-01-02 | HPQ | 0.07388 | -13.0% | -0.9575% | -5.3% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.03330 | 27.8% | -0.9251% | -5.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.04 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **74,055**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
