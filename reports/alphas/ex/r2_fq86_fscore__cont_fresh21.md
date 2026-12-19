# r2_fq86_fscore__cont_fresh21

__cont only in the 21 sessions after the filing that revealed it (the 63-session window of __cont_fresh spans nearly a whole quarter).

Family FU-Q, catalogue idea FQ86; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.66 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.98 / 0.96 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -27% / 20% / 15% |
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 2.37 |
| IC t-stat (Newey-West, 10 lags) | 7.16 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0102 / 7.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.32 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.92 |
| annual return, net of 5 bps | 0.16% |
| daily turnover | 10.1% |
| cost-model cost a year | 3.47% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.10% / 0.56% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.34 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.69 | 0.32 |
| residual Sharpe after momentum and reversal | 0.66 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.98 | 0.56 |
| rank IC x 100 | 0.43 | 0.46 |
| IC t-stat | 7.16 | 5.99 |
| P&L t-stat, gross, unsmoothed | 2.32 | 1.03 |
| Sharpe, gross, best-net half-life | 0.76 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | -0.15 |
| best-net half-life | 5 | 10 |
| style R² | 0.32 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.76 | **0.66** | 0.23 | 0.00 | 0.22 |
| unsmoothed (h0) | 0.69 | 0.58 | 0.24 | 0.02 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.15 | -0.12 | 0.05 | -0.01 | -0.10 | 0.40 | -0.05 | 0.13 | 0.17 | -0.14 | -0.17 | 0.15 | -0.10 | 0.21 | 0.32 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | 0.69 | -1.28% | 3.25% | 25.8% |
| 2 | -0.04 | 0.76 | -0.10% | 1.99% | 15.8% |
| 5 | 0.07 | 0.76 | 0.16% | 1.27% | 10.1% |
| 10 | 0.06 | 0.59 | 0.12% | 0.77% | 6.1% |
| 20 | -0.01 | 0.40 | -0.01% | 0.49% | 3.9% |
| 40 | -0.04 | 0.30 | -0.07% | 0.37% | 3.0% |
| 60 | -0.04 | 0.29 | -0.06% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.40 | 0.40 | 0.39 | 0.41 | 0.37 | 0.37 | 0.38 | 0.37 | 0.35 | 0.36 | 0.37 | 0.35 | 0.33 | 0.34 | 0.36 | 0.35 | 0.34 | 0.33 | 0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.40 | -0.08 | -0.90 | -0.19 | -1.62 | -0.08 | -0.90 |
| 2013 | 0.17 | -0.13 | -1.30 | 0.37 | -1.18 | -0.13 | -1.30 |
| 2014 | 0.70 | 1.50 | 0.45 | 1.67 | 0.10 | 1.50 | 0.45 |
| 2015 | 0.55 | 2.05 | 1.26 | 1.52 | 0.18 | 2.05 | 1.26 |
| 2016 | 0.10 | -0.70 | -1.43 | 0.09 | -1.15 | -0.70 | -1.43 |
| 2017 | 0.88 | 2.23 | 1.43 | 2.31 | 1.07 | 2.23 | 1.43 |
| 2018 | 0.54 | 1.74 | 0.95 | 0.85 | -0.60 | 1.74 | 0.95 |
| 2019 | -0.08 | -0.74 | -1.67 | -1.28 | -2.59 | -0.74 | -1.67 |
| 2020 | 0.16 | -0.22 | -0.68 | 0.64 | -0.22 | -0.22 | -0.68 |
| 2021 | 0.87 | 2.05 | 1.60 | 1.11 | 0.47 | 2.05 | 1.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.76

- Top 1% of name-days: -27% of the gross P&L (20% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 2.07% against 1.68%).
- Against the market: long side 1.10% a year (Sharpe 0.55), short side 0.56% (Sharpe 0.27; positive = its names lagged the market); long share 66%. Raw: long 8.98%, short -7.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.48% | 0.34 | 0.30 |
| mid | 56% | 0.93% | 0.77 | 0.33 |
| high | 16% | 0.27% | 0.23 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVM@2004-01-02 | CVM | -0.120% | -7.1% | 588 |
| CREE@2004-01-02 | WOLF | -0.118% | -7.0% | 2517 |
| LE@2014-04-07 | LE | 0.117% | 6.9% | 1689 |
| RHAT@2004-01-02 |  | 0.094% | 5.6% | 1907 |
| SGR@2004-01-02 |  | -0.093% | -5.6% | 291 |
| SIG@2004-11-16 | SIG | 0.078% | 4.7% | 2517 |
| WGO@2004-01-02 | WGO | 0.078% | 4.6% | 2012 |
| JCP@2004-01-02 | JCP | 0.076% | 4.5% | 1363 |
| VEEV@2013-10-16 | VEEV | 0.068% | 4.1% | 1775 |
| BKE@2004-01-02 | BKE | 0.067% | 4.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.02638 | 72.5% | -1.9134% | -11.4% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | -0.01710 | 55.5% | -0.9480% | -5.7% |  |
| 2021-01-29 | CVM@2004-01-02 | CVM | -0.03170 | 28.6% | -0.9069% | -5.4% |  |
| 2021-01-28 | CVM@2004-01-02 | CVM | -0.02937 | -22.4% | 0.6579% | 3.9% |  |
| 2021-02-02 | CVM@2004-01-02 | CVM | -0.03226 | -17.8% | 0.5742% | 3.4% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | 0.00943 | 45.4% | 0.4280% | 2.6% |  |
| 2021-11-01 | CMTL@2004-01-02 | CMTL | -0.01367 | 26.1% | -0.3567% | -2.1% |  |
| 2021-02-01 | CVM@2004-01-02 | CVM | -0.03210 | 10.8% | -0.3461% | -2.1% |  |
| 2021-01-27 | FIZ@2004-01-02 | FIZZ | 0.00800 | 40.2% | 0.3213% | 1.9% |  |
| 2020-01-21 | CVM@2004-01-02 | CVM | 0.01349 | 22.9% | 0.3094% | 1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.69

- Top 1% of name-days: 9% of the gross P&L (20% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 2.78% against 2.22%).
- Against the market: long side 0.89% a year (Sharpe 0.31), short side 1.29% (Sharpe 0.40; positive = its names lagged the market); long share 41%. Raw: long 8.78%, short -6.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.11% | 0.04 | 0.30 |
| mid | 59% | 1.31% | 0.69 | 0.32 |
| high | 36% | 0.79% | 0.47 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVM@2004-01-02 | CVM | -0.435% | -19.6% | 192 |
| PETS@2004-01-23 | PETS | -0.221% | -10.0% | 855 |
| RAD@2004-01-02 | RAD | 0.208% | 9.4% | 469 |
| KMX@2004-01-02 | KMX | -0.180% | -8.1% | 753 |
| ADBE@2004-01-02 | ADBE | 0.180% | 8.1% | 880 |
| JCP@2004-01-02 | JCP | 0.158% | 7.1% | 470 |
| PAY@2005-04-29 | PAY | -0.149% | -6.7% | 591 |
| THO@2004-01-02 | THO | -0.145% | -6.5% | 873 |
| WGO@2004-01-02 | WGO | 0.123% | 5.6% | 712 |
| FUL@2004-01-02 | FUL | 0.117% | 5.3% | 827 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.07337 | 72.5% | -5.3221% | -24.0% |  |
| 2021-01-28 | PETS@2004-01-23 | PETS | 0.07693 | -26.4% | -2.0288% | -9.2% |  |
| 2021-01-28 | CVM@2004-01-02 | CVM | -0.06682 | -22.4% | 1.4968% | 6.8% |  |
| 2021-01-29 | CVM@2004-01-02 | CVM | -0.05151 | 28.6% | -1.4737% | -6.7% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00994 | 81.1% | -0.8057% | -3.6% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | -0.01107 | 55.5% | -0.6141% | -2.8% |  |
| 2020-01-21 | CVM@2004-01-02 | CVM | 0.02623 | 22.9% | 0.6015% | 2.7% |  |
| 2021-01-26 | FCEL@2004-01-02 | FCEL | 0.02873 | 19.9% | 0.5714% | 2.6% |  |
| 2017-10-19 | ADBE@2004-01-02 | ADBE | 0.04375 | 12.2% | 0.5356% | 2.4% |  |
| 2018-01-25 | CAMP@2004-01-02 | CAMP | 0.05225 | 10.0% | 0.5211% | 2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.39 | 0.48 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **84,646**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
