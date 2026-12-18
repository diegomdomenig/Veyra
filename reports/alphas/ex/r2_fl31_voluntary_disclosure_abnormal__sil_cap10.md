# r2_fl31_voluntary_disclosure_abnormal__sil_cap10

FL31 silence, ranked only among the firms it covers (others neutral): -min(sessions since the firm's last voluntary 8-K / its median gap between voluntary 8-Ks over the 480 sessions to that filing, 10), for firms with 6+ voluntary 8-Ks on rows t-504 .. t-1.

Family FL, catalogue idea FL31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.96 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.80 / 0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 39% / 16% / 14% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.32 |
| IC t-stat (Newey-West, 10 lags) | 0.98 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.98 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.51 |
| Sharpe, net, traded one session later | 0.50 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 0.86% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.32% / 1.16% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.60 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.30 | 0.09 |
| residual Sharpe after momentum and reversal | 0.96 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 0.80 | 0.51 |
| rank IC x 100 | 0.04 | -0.00 |
| IC t-stat | 0.98 | -0.06 |
| P&L t-stat, gross, unsmoothed | 0.98 | 0.28 |
| Sharpe, gross, best-net half-life | 0.88 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.88 | **0.96** | 0.03 | -0.06 | 0.02 |
| unsmoothed (h0) | 0.30 | 0.36 | 0.03 | -0.05 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.09 | -0.07 | -0.02 | 0.07 | -0.25 | 0.08 | 0.09 | 0.01 | 0.10 | 0.01 | -0.06 | 0.00 | -0.09 | -0.02 | 0.09 | 0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.84 | 0.30 | -1.32% | 1.55% | 12.3% |
| 2 | -0.38 | 0.45 | -0.58% | 1.03% | 8.2% |
| 5 | -0.14 | 0.56 | -0.21% | 0.82% | 6.5% |
| 10 | 0.08 | 0.67 | 0.13% | 0.66% | 5.3% |
| 20 | 0.30 | 0.79 | 0.47% | 0.52% | 4.2% |
| 40 | 0.44 | 0.85 | 0.73% | 0.42% | 3.3% |
| 60 | 0.51 | 0.88 | 0.86% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.06 | 0.08 | 0.09 | 0.10 | 0.11 | 0.10 | 0.09 | 0.09 | 0.10 | 0.11 | 0.14 | 0.13 | 0.12 | 0.11 | 0.13 | 0.12 | 0.13 | 0.11 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 0.93 | 0.56 | 0.20 | -1.13 | 0.93 | 0.56 |
| 2013 | -0.09 | 0.04 | -0.44 | -0.26 | -1.72 | 0.04 | -0.44 |
| 2014 | -0.04 | 1.27 | 0.87 | -0.61 | -2.09 | 1.27 | 0.87 |
| 2015 | -0.09 | 0.00 | -0.41 | 0.23 | -1.00 | 0.00 | -0.41 |
| 2016 | 0.12 | 1.86 | 1.50 | 1.13 | -0.01 | 1.86 | 1.50 |
| 2017 | -0.05 | -0.30 | -0.71 | -0.44 | -1.66 | -0.30 | -0.71 |
| 2018 | 0.30 | 2.28 | 1.89 | 1.61 | 0.50 | 2.28 | 1.89 |
| 2019 | 0.01 | 0.71 | 0.30 | 0.32 | -0.73 | 0.71 | 0.30 |
| 2020 | -0.14 | 0.69 | 0.39 | -0.21 | -1.11 | 0.69 | 0.39 |
| 2021 | 0.30 | 1.16 | 0.84 | 0.83 | -0.09 | 1.16 | 0.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.88

- Top 1% of name-days: 39% of the gross P&L (16% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 1.22% against 1.48%).
- Against the market: long side 0.32% a year (Sharpe 0.24), short side 1.16% (Sharpe 0.76; positive = its names lagged the market); long share 22%. Raw: long 8.18%, short -6.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 73% | 1.08% | 1.03 | 0.29 |
| mid | 3% | 0.05% | 0.04 | 0.32 |
| high | 24% | 0.35% | 0.32 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.135% | 9.1% | 464 |
| PBYI@2012-10-19 | PBYI | 0.071% | 4.8% | 1951 |
| LRCX@2004-01-02 | LRCX | 0.070% | 4.7% | 1584 |
| LCC@2005-09-27 | AAL | -0.070% | -4.7% | 2516 |
| PETS@2004-01-23 | PETS | -0.067% | -4.6% | 2517 |
| AVII@2004-01-02 | SRPT | 0.065% | 4.4% | 2328 |
| AXSM@2015-11-19 | AXSM | 0.064% | 4.4% | 695 |
| AMC@2013-12-18 | AMC | -0.064% | -4.3% | 1305 |
| MELI@2007-08-10 | MELI | 0.063% | 4.2% | 2226 |
| CVNA@2017-04-28 | CVNA | -0.062% | -4.2% | 670 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00346 | 295.4% | 1.0215% | 6.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00427 | 199.7% | 0.8528% | 5.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00261 | 171.6% | -0.4480% | -3.0% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00421 | 92.5% | -0.3895% | -2.6% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00374 | 86.9% | 0.3249% | 2.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00167 | 193.5% | -0.3227% | -2.2% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00457 | 62.5% | 0.2860% | 1.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00230 | 121.7% | 0.2799% | 1.9% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.00337 | -81.4% | 0.2745% | 1.9% | yes |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00257 | 106.0% | 0.2720% | 1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.30

- Top 1% of name-days: 57% of the gross P&L (12% of the absolute contributions); top 10 names: 53%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.43% against 0.47%).
- Against the market: long side -0.44% a year (Sharpe -0.31), short side 0.92% (Sharpe 0.61; positive = its names lagged the market); long share -94%. Raw: long 7.42%, short -6.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 128% | 0.61% | 0.60 | 0.28 |
| mid | -22% | -0.11% | -0.10 | 0.32 |
| high | -5% | -0.03% | -0.03 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.089% | 18.7% | 713 |
| ITCI@2014-01-31 | ITCI | -0.070% | -14.7% | 1595 |
| NLNK@2011-11-11 | NLNK | -0.068% | -14.4% | 1049 |
| SM@2004-01-02 | SM | 0.065% | 13.7% | 2307 |
| X@2004-01-02 | X | 0.063% | 13.3% | 1415 |
| RCL@2004-01-02 | RCL | -0.062% | -13.1% | 1174 |
| ESPR@2013-06-26 | ESPR | 0.062% | 13.1% | 1599 |
| MTDR@2012-02-02 | MTDR | 0.061% | 12.8% | 1924 |
| VIA.B@2004-01-02 | VIAC | 0.059% | 12.5% | 884 |
| NVAX@2004-01-02 | NVAX | 0.054% | 11.5% | 464 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00316 | 230.9% | 0.7307% | 15.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00248 | 193.5% | -0.4797% | -10.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00236 | 199.7% | 0.4709% | 10.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00185 | 171.6% | -0.3183% | -6.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00158 | 172.2% | -0.2723% | -5.8% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00240 | 106.0% | 0.2546% | 5.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00260 | 96.0% | 0.2495% | 5.3% |  |
| 2015-06-01 | IMGN@2004-01-02 | IMGN | 0.00342 | 71.9% | 0.2458% | 5.2% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00287 | -85.4% | -0.2449% | -5.2% | yes |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00247 | 95.2% | -0.2353% | -5.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | -0.02 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **32,594**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
