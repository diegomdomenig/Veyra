# r2_nw7_large_move_no_news_reversal__h21

As main, decayed over 21 sessions (variant d).

Family NW, catalogue idea NW7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.68 / -0.51 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.98 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 26% / 18% / 6% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.26 |
| IC t-stat (Newey-West, 10 lags) | 3.87 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0049 / 3.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.04 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.72% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.44% / 1.09% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.55 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.01 | 0.01 |
| residual Sharpe after momentum and reversal | 0.68 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.98 | 0.60 |
| rank IC x 100 | 0.26 | 0.30 |
| IC t-stat | 3.87 | 3.75 |
| P&L t-stat, gross, unsmoothed | 0.04 | 0.05 |
| Sharpe, gross, best-net half-life | 0.85 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.19 |
| best-net half-life | 40 | 20 |
| style R² | 0.27 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.89 | **0.68** | -0.04 | 0.21 | 0.17 |
| unsmoothed (h0) | 0.01 | -0.51 | 0.07 | 0.53 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.19 | -0.06 | -0.06 | 0.05 | 0.15 | -0.16 | -0.35 | 0.08 | -0.16 | 0.09 | 0.14 | 0.21 | 0.14 | 0.07 | 0.27 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.90 | 0.01 | -3.41% | 3.21% | 25.5% |
| 2 | -0.42 | 0.25 | -1.43% | 2.04% | 16.2% |
| 5 | -0.15 | 0.47 | -0.41% | 1.49% | 11.8% |
| 10 | 0.15 | 0.73 | 0.36% | 1.09% | 8.6% |
| 20 | 0.38 | 0.89 | 0.76% | 0.76% | 6.1% |
| 40 | 0.40 | 0.85 | 0.72% | 0.56% | 4.4% |
| 60 | 0.37 | 0.79 | 0.64% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.29 | 0.29 | 0.24 | 0.20 | 0.20 | 0.18 | 0.20 | 0.18 | 0.17 | 0.18 | 0.17 | 0.16 | 0.14 | 0.12 | 0.13 | 0.14 | 0.16 | 0.12 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 0.48 | -0.21 | 0.92 | -0.47 | 0.61 | 0.02 |
| 2013 | 0.26 | -0.58 | -1.31 | -1.72 | -3.33 | -0.82 | -1.43 |
| 2014 | 0.15 | 0.47 | -0.11 | -0.65 | -1.76 | 0.17 | -0.30 |
| 2015 | 0.19 | 1.11 | 0.54 | 0.95 | -0.16 | 1.08 | 0.61 |
| 2016 | 0.34 | 0.30 | -0.30 | 0.07 | -0.97 | 0.59 | 0.05 |
| 2017 | 0.10 | -0.02 | -0.61 | -1.88 | -3.06 | 0.39 | -0.11 |
| 2018 | 0.28 | 1.23 | 0.52 | 1.59 | 0.22 | 1.08 | 0.51 |
| 2019 | 0.47 | 1.75 | 1.21 | -0.59 | -1.49 | 1.35 | 0.86 |
| 2020 | 0.20 | 0.94 | 0.65 | -0.16 | -0.69 | 1.10 | 0.81 |
| 2021 | 0.49 | 3.01 | 2.51 | 1.23 | 0.43 | 2.55 | 2.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.89

- Top 1% of name-days: 26% of the gross P&L (18% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 1.87% against 1.78%).
- Against the market: long side 0.68% a year (Sharpe 0.49), short side 1.10% (Sharpe 0.89; positive = its names lagged the market); long share 38%. Raw: long 8.54%, short -6.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.49% | 0.44 | 0.38 |
| mid | 44% | 0.79% | 0.71 | 0.35 |
| high | 28% | 0.50% | 0.59 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TMSTw@2014-06-19 | TMST | 0.045% | 2.5% | 1174 |
| CSIQ@2006-11-09 | CSIQ | 0.043% | 2.4% | 1784 |
| GERN@2004-01-02 | GERN | 0.043% | 2.4% | 60 |
| DNLI@2017-12-08 | DNLI | 0.042% | 2.3% | 703 |
| SSW@2005-08-09 | ATCO | 0.042% | 2.3% | 2517 |
| AER@2006-11-21 | AER | -0.039% | -2.2% | 2517 |
| BTE@2006-03-27 | BTE | -0.036% | -2.1% | 963 |
| RIG@2004-01-02 | RIG | 0.036% | 2.0% | 1950 |
| AT@2010-07-23 | AT | -0.035% | -2.0% | 311 |
| ANGI@2011-11-17 | ANGI | -0.035% | -2.0% | 1712 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-06 | DNLI@2017-12-08 | DNLI | 0.00922 | 36.2% | 0.3339% | 1.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00158 | 172.2% | -0.2716% | -1.5% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00418 | -62.9% | 0.2629% | 1.5% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | 0.00435 | -60.0% | -0.2610% | -1.5% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | -0.00479 | 51.3% | -0.2458% | -1.4% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | -0.00476 | 47.2% | -0.2243% | -1.3% |  |
| 2019-08-05 | GLYC@2014-01-10 | GLYC | 0.00318 | -69.3% | -0.2202% | -1.2% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00310 | 69.2% | 0.2142% | 1.2% |  |
| 2020-07-15 | BE@2018-07-25 | BE | -0.00573 | 34.8% | -0.1995% | -1.1% |  |
| 2021-04-26 | MVIS@2004-01-02 | MVIS | -0.00413 | 47.1% | -0.1947% | -1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.01

- Top 1% of name-days: -4586% of the gross P&L (15% of the absolute contributions); top 10 names: -1667%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.81% against 0.04%).
- Against the market: long side -0.33% a year (Sharpe -0.13), short side 0.40% (Sharpe 0.15; positive = its names lagged the market); long share -460%. Raw: long 7.52%, short -7.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2236% | -1.00% | -0.42 | 0.41 |
| mid | 1279% | 0.57% | 0.27 | 0.34 |
| high | 1057% | 0.47% | 0.32 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMO@2004-01-02 | SGMO | 0.186% | 416.3% | 377 |
| BE@2018-07-25 | BE | -0.178% | -398.6% | 80 |
| CVT@2013-08-09 |  | -0.162% | -361.3% | 55 |
| MGNX@2013-10-10 | MGNX | -0.159% | -355.6% | 439 |
| BLDP@2004-01-02 | BLDP | -0.119% | -265.3% | 136 |
| ASPS@2009-08-10 | ASPS | -0.115% | -256.6% | 752 |
| OSG@2004-01-02 | OSG | -0.114% | -254.9% | 61 |
| CYRX@2015-07-24 | CYRX | 0.114% | 254.4% | 159 |
| PCRX@2011-02-03 | PCRX | -0.101% | -225.0% | 450 |
| IMGN@2004-01-02 | IMGN | -0.098% | -220.0% | 318 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00663 | 230.9% | -1.5313% | -342.8% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.02332 | 65.4% | -1.5251% | -341.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00651 | 193.5% | -1.2605% | -282.2% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.01201 | 85.3% | -1.0244% | -229.3% |  |
| 2019-03-01 | IMGN@2004-01-02 | IMGN | 0.02108 | -46.8% | -0.9871% | -221.0% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.02319 | 33.8% | -0.7838% | -175.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00861 | -87.3% | -0.7517% | -168.3% | yes |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.01181 | -62.2% | -0.7343% | -164.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00738 | 95.2% | -0.7026% | -157.3% |  |
| 2020-07-15 | BE@2018-07-25 | BE | -0.01964 | 34.8% | -0.6843% | -153.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.32 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **52,306**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
