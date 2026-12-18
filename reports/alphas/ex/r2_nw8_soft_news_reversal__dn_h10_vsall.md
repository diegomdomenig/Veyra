# r2_nw8_soft_news_reversal__dn_h10_vsall

Down leg decayed over 10 sessions, against every other name at 0.

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.18** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.16 / -0.04 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.16 / 0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 727% / 19% / 226% |
| rank IC (1 session ahead), mean | -0.0029 |
| IC information ratio, annualised | -0.50 |
| IC t-stat (Newey-West, 10 lags) | -1.51 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0035 / 0.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.54 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | -0.37% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.20% / 0.12% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 79% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.53.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.18 | 0.10 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.17 | 0.10 |
| residual Sharpe after momentum and reversal | 0.16 | -0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.16 | 0.02 |
| rank IC x 100 | -0.29 | 0.07 |
| IC t-stat | -1.51 | 0.45 |
| P&L t-stat, gross, unsmoothed | 0.54 | 0.35 |
| Sharpe, gross, best-net half-life | 0.18 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.18 | **0.16** | -0.06 | 0.05 | 0.03 |
| unsmoothed (h0) | 0.17 | -0.04 | 0.01 | 0.19 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.11 | 0.23 | -0.24 | 0.19 | 0.25 | -0.12 | -0.09 | -0.02 | -0.21 | 0.04 | 0.05 | -0.13 | -0.05 | 0.08 | 0.20 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.98 | 0.17 | -2.71% | 2.98% | 23.6% |
| 2 | -1.06 | -0.19 | -2.61% | 1.93% | 15.3% |
| 5 | -0.90 | -0.19 | -2.01% | 1.34% | 10.7% |
| 10 | -0.67 | -0.09 | -1.35% | 0.92% | 7.3% |
| 20 | -0.42 | 0.06 | -0.79% | 0.65% | 5.2% |
| 40 | -0.25 | 0.16 | -0.44% | 0.48% | 3.8% |
| 60 | -0.20 | 0.18 | -0.37% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.29 | -0.35 | -0.20 | -0.20 | -0.16 | -0.35 | -0.40 | -0.33 | -0.36 | -0.31 | -0.37 | -0.44 | -0.59 | -0.50 | -0.45 | -0.45 | -0.41 | -0.39 | -0.33 | -0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | -0.77 | -1.07 | -2.32 | -3.70 | -0.77 | -1.07 |
| 2013 | 0.10 | 2.99 | 2.47 | 0.14 | -1.45 | 2.99 | 2.47 |
| 2014 | -0.78 | 1.71 | 1.09 | -0.48 | -2.11 | 1.71 | 1.09 |
| 2015 | -0.67 | -1.92 | -2.41 | -0.97 | -2.34 | -1.92 | -2.41 |
| 2016 | 0.62 | -1.39 | -1.79 | -0.14 | -1.39 | -1.39 | -1.79 |
| 2017 | -0.60 | 0.58 | 0.17 | 0.98 | -0.65 | 0.58 | 0.17 |
| 2018 | 0.06 | -0.35 | -0.75 | 0.85 | -0.41 | -0.35 | -0.75 |
| 2019 | -0.67 | 0.30 | -0.04 | -0.05 | -1.11 | 0.30 | -0.04 |
| 2020 | -0.67 | 1.67 | 1.33 | 2.13 | 1.48 | 1.67 | 1.33 |
| 2021 | 0.10 | -0.38 | -0.69 | -0.27 | -1.18 | -0.38 | -0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.18

- Top 1% of name-days: 727% of the gross P&L (19% of the absolute contributions); top 10 names: 226%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.28% against 0.31%).
- Against the market: long side 0.20% a year (Sharpe 0.11), short side 0.12% (Sharpe 0.11; positive = its names lagged the market); long share 62%. Raw: long 8.06%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 292% | 0.91% | 0.61 | 0.21 |
| mid | -301% | -0.94% | -0.64 | 0.29 |
| high | 109% | 0.34% | 0.26 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.179% | 57.4% | 2517 |
| FB@2012-05-18 | FB | 0.169% | 54.2% | 2162 |
| BODY@2010-10-15 | BODY | -0.122% | -39.0% | 398 |
| NVAX@2004-01-02 | NVAX | 0.120% | 38.3% | 976 |
| MSFT@2004-01-02 | MSFT | 0.118% | 37.9% | 2517 |
| BVSN@2004-01-02 | BVSN | -0.098% | -31.2% | 229 |
| GM@2010-11-18 | GM | 0.097% | 31.0% | 2517 |
| LYFT@2019-03-29 | LYFT | 0.086% | 27.7% | 442 |
| NFLX@2004-01-02 | NFLX | 0.079% | 25.4% | 2517 |
| AMZN@2004-01-02 | AMZN | 0.076% | 24.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.02135 | -48.6% | -1.0368% | -33.3% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.01795 | 47.2% | 0.8463% | 27.1% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | 0.01568 | 37.5% | 0.5877% | 18.9% |  |
| 2020-12-02 | FCEL@2004-01-02 | FCEL | 0.01702 | -20.0% | -0.3405% | -10.9% |  |
| 2020-03-09 | NVAX@2004-01-02 | NVAX | 0.01714 | -19.7% | -0.3378% | -10.8% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.00416 | 81.1% | 0.3371% | 10.8% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00460 | 72.7% | 0.3340% | 10.7% |  |
| 2013-07-25 | FB@2012-05-18 | FB | 0.01088 | 29.6% | 0.3221% | 10.3% |  |
| 2020-03-16 | NVAX@2004-01-02 | NVAX | 0.01716 | -17.8% | -0.3061% | -9.8% |  |
| 2017-11-13 | TACX@2004-01-27 | HMNY | 0.01521 | 20.1% | 0.3050% | 9.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.17

- Top 1% of name-days: 1087% of the gross P&L (38% of the absolute contributions); top 10 names: 202%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.15% against 0.46%).
- Against the market: long side 0.36% a year (Sharpe 0.11), short side 0.12% (Sharpe 0.08; positive = its names lagged the market); long share 76%. Raw: long 7.59%, short -7.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 0.23% | 0.17 | 0.15 |
| mid | -34% | -0.16% | -0.08 | 0.21 |
| high | 85% | 0.39% | 0.19 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AIMT@2015-08-06 |  | 0.304% | 65.8% | 692 |
| AMC@2013-12-18 | AMC | 0.197% | 42.6% | 1132 |
| WYNN@2004-01-02 | WYNN | -0.136% | -29.4% | 1998 |
| FB@2012-05-18 | FB | 0.130% | 28.0% | 1756 |
| TGTX@2013-05-30 | TGTX | 0.129% | 27.9% | 1255 |
| TSLA@2010-06-29 | TSLA | 0.112% | 24.2% | 1998 |
| TCB@2004-01-02 |  | 0.100% | 21.7% | 1871 |
| MSFT@2004-01-02 | MSFT | 0.100% | 21.6% | 1998 |
| TK@2004-01-02 | TK | -0.095% | -20.5% | 1394 |
| SINA@2004-01-02 |  | 0.092% | 19.8% | 1816 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.01785 | 171.6% | 3.0627% | 66.3% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.01254 | 92.6% | 1.1612% | 25.1% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.01414 | 71.9% | 1.0170% | 22.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00988 | 95.2% | 0.9411% | 20.4% |  |
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.01588 | -48.6% | -0.7708% | -16.7% |  |
| 2019-12-30 | WVE@2015-11-11 | WVE | 0.01334 | -49.5% | -0.6598% | -14.3% |  |
| 2018-11-16 | PCG@2004-01-02 | PCG | 0.01696 | 37.5% | 0.6366% | 13.8% |  |
| 2020-12-10 | SGMO@2004-01-02 | SGMO | 0.01198 | 53.0% | 0.6349% | 13.7% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | 0.01287 | -48.7% | -0.6270% | -13.6% |  |
| 2013-10-08 | TWGP@2004-10-21 | TWGP | 0.01515 | -40.8% | -0.6176% | -13.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | -0.20 | -0.20 |

## Trials

Trials in this window, every evaluation counted: **65,172**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
