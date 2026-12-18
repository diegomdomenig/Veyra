# r2_nw19_news_day_momentum__attn

z(sum of ar over information days: no news, or hard news) - z(sum over attention days: news without a hard corporate article, or LIST-only), not earnings, main's names.

Family NW, catalogue idea NW19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.24 / 0.16 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.52 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -198% / 16% / -51% |
| rank IC (1 session ahead), mean | 0.0056 |
| IC information ratio, annualised | 1.87 |
| IC t-stat (Newey-West, 10 lags) | 6.41 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0057 / 6.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.10 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.40% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / 0.38% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.47 |
| best-gross half-life | 20 | 2 |
| Sharpe, gross, unsmoothed | 0.35 | 0.45 |
| residual Sharpe after momentum and reversal | 0.24 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.60 |
| rank IC x 100 | 0.56 | 0.71 |
| IC t-stat | 6.41 | 6.51 |
| P&L t-stat, gross, unsmoothed | 1.10 | 1.37 |
| Sharpe, gross, best-net half-life | 0.40 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.24 |
| best-net half-life | 20 | 20 |
| style R² | 0.37 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.40 | **0.24** | 0.33 | -0.01 | 0.33 |
| unsmoothed (h0) | 0.35 | 0.16 | 0.34 | 0.00 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.15 | -0.12 | 0.04 | 0.01 | -0.21 | 0.50 | 0.01 | 0.21 | 0.19 | -0.18 | -0.19 | -0.04 | -0.11 | 0.15 | 0.37 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.20 | 0.35 | -0.53% | 1.25% | 9.9% |
| 2 | 0.04 | 0.37 | 0.10% | 0.67% | 5.3% |
| 5 | 0.08 | 0.36 | 0.20% | 0.52% | 4.1% |
| 10 | 0.09 | 0.35 | 0.24% | 0.45% | 3.6% |
| 20 | 0.15 | 0.40 | 0.40% | 0.40% | 3.1% |
| 40 | 0.07 | 0.31 | 0.19% | 0.36% | 2.9% |
| 60 | 0.06 | 0.29 | 0.15% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.56 | 0.56 | 0.56 | 0.55 | 0.56 | 0.55 | 0.55 | 0.56 | 0.55 | 0.54 | 0.54 | 0.54 | 0.55 | 0.56 | 0.56 | 0.55 | 0.55 | 0.56 | 0.54 | 0.54 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.64 | 1.57 | 1.22 | 1.56 | 0.83 | 1.57 | 1.22 |
| 2013 | 0.39 | 0.93 | 0.58 | 0.62 | -0.25 | 0.93 | 0.58 |
| 2014 | 0.50 | 0.60 | 0.26 | 0.95 | 0.19 | 0.60 | 0.26 |
| 2015 | 0.94 | 2.10 | 1.86 | 1.82 | 1.26 | 2.10 | 1.86 |
| 2016 | 0.34 | 0.04 | -0.22 | 0.15 | -0.43 | 0.04 | -0.22 |
| 2017 | 0.62 | 0.77 | 0.49 | 1.43 | 0.80 | 0.77 | 0.49 |
| 2018 | 0.82 | 0.98 | 0.73 | 1.18 | 0.60 | 0.98 | 0.73 |
| 2019 | 0.33 | -0.28 | -0.49 | -0.22 | -0.71 | -0.28 | -0.49 |
| 2020 | 0.29 | -0.98 | -1.21 | -1.74 | -2.22 | -0.98 | -1.21 |
| 2021 | 0.73 | -0.13 | -0.31 | -0.29 | -0.67 | -0.13 | -0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.40

- Top 1% of name-days: -198% of the gross P&L (16% of the absolute contributions); top 10 names: -51%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.30% against 1.04%).
- Against the market: long side 0.71% a year (Sharpe 0.27), short side 0.38% (Sharpe 0.13; positive = its names lagged the market); long share 65%. Raw: long 8.53%, short -7.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 77% | 0.81% | 0.72 | 0.16 |
| mid | -16% | -0.16% | -0.11 | 0.33 |
| high | 38% | 0.40% | 0.24 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.142% | -13.6% | 2328 |
| PBYI@2012-10-19 | PBYI | -0.123% | -11.8% | 1821 |
| GME@2004-01-02 | GME | -0.123% | -11.8% | 2285 |
| MU@2004-01-02 | MU | -0.093% | -8.9% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.091% | -8.7% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.089% | -8.5% | 985 |
| AMD@2004-01-02 | AMD | -0.079% | -7.6% | 1532 |
| SHOP@2015-05-21 | SHOP | 0.073% | 7.0% | 1407 |
| SGMS@2004-01-02 | SGMS | 0.072% | 6.9% | 2517 |
| PCYC@2004-01-02 |  | 0.067% | 6.4% | 857 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00302 | 295.4% | -0.8935% | -8.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00278 | 193.5% | -0.5385% | -5.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00264 | 199.7% | -0.5265% | -5.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00271 | 168.1% | -0.4559% | -4.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00254 | 134.8% | -0.3430% | -3.3% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | -0.00432 | -74.4% | 0.3214% | 3.1% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00357 | 87.3% | -0.3119% | -3.0% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00275 | 109.7% | -0.3011% | -2.9% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | 0.00395 | 74.6% | 0.2943% | 2.8% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00332 | -81.4% | -0.2699% | -2.6% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.35

- Top 1% of name-days: -245% of the gross P&L (16% of the absolute contributions); top 10 names: -69%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 1.22% against 0.96%).
- Against the market: long side 0.66% a year (Sharpe 0.25), short side 0.36% (Sharpe 0.12; positive = its names lagged the market); long share 65%. Raw: long 8.48%, short -7.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 0.62% | 0.56 | 0.15 |
| mid | -0% | -0.00% | -0.00 | 0.32 |
| high | 35% | 0.34% | 0.19 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.146% | -15.2% | 2328 |
| GME@2004-01-02 | GME | -0.134% | -13.9% | 2285 |
| MU@2004-01-02 | MU | -0.107% | -11.1% | 2517 |
| PBYI@2012-10-19 | PBYI | -0.103% | -10.7% | 1821 |
| TSLA@2010-06-29 | TSLA | -0.094% | -9.8% | 2517 |
| SGMS@2004-01-02 | SGMS | 0.089% | 9.2% | 2451 |
| X@2004-01-02 | X | -0.079% | -8.2% | 2517 |
| AMD@2004-01-02 | AMD | -0.078% | -8.1% | 1532 |
| NVAX@2004-01-02 | NVAX | -0.077% | -8.0% | 985 |
| CSIQ@2006-11-09 | CSIQ | 0.071% | 7.4% | 2142 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00291 | 295.4% | -0.8608% | -9.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00277 | 199.7% | -0.5523% | -5.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00250 | 193.5% | -0.4842% | -5.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00262 | 168.1% | -0.4404% | -4.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00294 | 134.8% | -0.3962% | -4.1% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00382 | 87.3% | -0.3335% | -3.5% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00448 | 70.0% | 0.3140% | 3.3% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | 0.00408 | 74.6% | 0.3040% | 3.2% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00274 | 109.7% | -0.3004% | -3.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00225 | 130.0% | -0.2925% | -3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.79 | 0.50 | 0.56 |

## Trials

Trials in this window, every evaluation counted: **71,479**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
