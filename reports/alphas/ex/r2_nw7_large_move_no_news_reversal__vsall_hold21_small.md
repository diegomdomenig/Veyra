# r2_nw7_large_move_no_news_reversal__vsall_hold21_small

__vsall_hold21 in the small half (market-cap rank > 1,000).

Family NW, catalogue idea NW7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.70 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.01 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -21% / 24% / -7% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.10 |
| IC t-stat (Newey-West, 10 lags) | -0.38 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 90% |
| event IC (scored names only), mean / t-stat | 0.0067 / 4.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.42 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | 0.69% |
| daily turnover | 5.9% |
| cost-model cost a year | 2.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.84% / 0.84% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.62 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.45 | 0.32 |
| residual Sharpe after momentum and reversal | 0.70 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 0.73 |
| rank IC x 100 | -0.05 | 0.14 |
| IC t-stat | -0.38 | 1.36 |
| P&L t-stat, gross, unsmoothed | 1.42 | 1.06 |
| Sharpe, gross, best-net half-life | 0.86 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.19 |
| best-net half-life | 20 | 20 |
| style R² | 0.13 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.87 | **0.70** | -0.03 | 0.16 | 0.09 |
| unsmoothed (h0) | 0.45 | 0.05 | 0.04 | 0.38 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.12 | -0.04 | -0.02 | -0.00 | 0.11 | -0.11 | -0.22 | 0.04 | -0.14 | 0.08 | 0.11 | 0.16 | 0.13 | 0.03 | 0.13 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | 0.45 | -1.10% | 2.15% | 17.0% |
| 2 | 0.01 | 0.66 | 0.02% | 1.51% | 12.0% |
| 5 | 0.17 | 0.79 | 0.40% | 1.23% | 9.8% |
| 10 | 0.29 | 0.87 | 0.62% | 0.99% | 7.8% |
| 20 | 0.36 | 0.86 | 0.69% | 0.74% | 5.9% |
| 40 | 0.26 | 0.70 | 0.47% | 0.56% | 4.4% |
| 60 | 0.20 | 0.61 | 0.36% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.12 | -0.11 | -0.11 | -0.13 | -0.18 | -0.11 | -0.08 | -0.03 | -0.05 | -0.04 | -0.06 | -0.01 | -0.01 | -0.00 | -0.00 | 0.03 | -0.03 | -0.04 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 2.10 | 1.37 | 2.03 | 0.77 | 2.05 | 1.43 |
| 2013 | -0.54 | 0.01 | -0.83 | -0.76 | -2.08 | -0.13 | -0.85 |
| 2014 | -0.48 | 0.84 | 0.18 | 0.57 | -0.44 | 0.39 | -0.16 |
| 2015 | 0.26 | 1.79 | 1.09 | 1.96 | 0.98 | 1.76 | 1.19 |
| 2016 | -0.39 | -0.37 | -0.95 | -1.44 | -2.41 | 0.48 | -0.03 |
| 2017 | 0.30 | -0.87 | -1.45 | -1.33 | -2.28 | -0.76 | -1.25 |
| 2018 | -0.41 | -0.47 | -1.19 | 0.12 | -0.93 | -0.59 | -1.18 |
| 2019 | 0.43 | 1.81 | 1.28 | 1.34 | 0.50 | 1.78 | 1.31 |
| 2020 | -0.13 | 1.23 | 0.84 | 0.42 | -0.06 | 1.17 | 0.79 |
| 2021 | 0.55 | 2.28 | 1.75 | 1.61 | 0.80 | 2.17 | 1.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.87

- Top 1% of name-days: -21% of the gross P&L (24% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 2.03% against 1.86%).
- Against the market: long side 0.93% a year (Sharpe 0.42), short side 0.94% (Sharpe 0.44; positive = its names lagged the market); long share 50%. Raw: long 8.80%, short -6.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.59% | 0.34 | 0.58 |
| mid | 62% | 1.15% | 0.86 | 0.32 |
| high | 6% | 0.12% | 0.19 | 0.11 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TMSTw@2014-06-19 | TMST | 0.079% | 4.2% | 1174 |
| BE@2018-07-25 | BE | -0.074% | -3.9% | 547 |
| ANGI@2011-11-17 | ANGI | -0.062% | -3.3% | 2034 |
| MSTR@2004-01-02 | MSTR | -0.062% | -3.3% | 2517 |
| GME@2004-01-02 | GME | -0.061% | -3.3% | 2285 |
| KMRT@2004-01-02 | SHLD | 0.056% | 3.0% | 1490 |
| AAOI@2013-09-26 | AAOI | -0.055% | -3.0% | 1553 |
| TDSC@2004-01-02 | DDD | -0.052% | -2.8% | 2434 |
| SXC@2011-07-21 | SXC | 0.052% | 2.8% | 1612 |
| RGEN@2004-01-02 | RGEN | 0.051% | 2.7% | 1911 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00308 | 172.2% | -0.5307% | -2.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00302 | 134.8% | -0.4076% | -2.2% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00366 | 106.0% | -0.3876% | -2.1% |  |
| 2020-07-15 | BE@2018-07-25 | BE | -0.01017 | 34.8% | -0.3544% | -1.9% |  |
| 2020-08-06 | DNLI@2017-12-08 | DNLI | 0.00952 | 36.2% | 0.3448% | 1.9% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | 0.00560 | -60.0% | -0.3358% | -1.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00285 | 114.4% | -0.3256% | -1.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00264 | 121.7% | 0.3209% | 1.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00328 | 92.7% | -0.3045% | -1.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00246 | 119.6% | -0.2943% | -1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.45

- Top 1% of name-days: -87% of the gross P&L (29% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 1.74% against 1.30%).
- Against the market: long side 0.19% a year (Sharpe 0.08), short side 1.12% (Sharpe 0.44; positive = its names lagged the market); long share 15%. Raw: long 8.06%, short -6.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.19% | 0.08 | 0.58 |
| mid | 71% | 0.93% | 0.54 | 0.31 |
| high | 14% | 0.19% | 0.25 | 0.12 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.084% | -6.4% | 1742 |
| ASPS@2009-08-10 | ASPS | -0.080% | -6.1% | 2223 |
| PRTA@2012-12-21 | PRTA | 0.078% | 6.0% | 1911 |
| KMRT@2004-01-02 | SHLD | 0.077% | 6.0% | 1490 |
| SXC@2011-07-21 | SXC | 0.077% | 5.9% | 1612 |
| SGMO@2004-01-02 | SGMO | 0.076% | 5.8% | 1890 |
| CENX@2004-01-02 | CENX | -0.075% | -5.8% | 1972 |
| BE@2018-07-25 | BE | -0.074% | -5.7% | 547 |
| TMSTw@2014-06-19 | TMST | 0.073% | 5.6% | 1174 |
| DPII@2004-01-02 | INFI | -0.069% | -5.3% | 962 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00568 | 193.5% | -1.0984% | -8.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00418 | 230.9% | -0.9663% | -7.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00398 | 172.2% | -0.6856% | -5.3% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.00874 | 65.4% | -0.5715% | -4.4% |  |
| 2020-06-30 | BE@2018-07-25 | BE | -0.01444 | 32.4% | -0.4671% | -3.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00272 | 170.8% | -0.4640% | -3.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00378 | 119.6% | -0.4516% | -3.5% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.00620 | -69.2% | -0.4287% | -3.3% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00503 | -84.5% | 0.4249% | 3.3% | yes |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00622 | 68.1% | -0.4230% | -3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | -0.02 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **54,980**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
