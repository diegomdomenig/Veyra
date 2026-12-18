# r2_fq4_sbc_burden__big

The main score in the more liquid half (63-session dollar volume) only.

Family FU-Q, catalogue idea FQ4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.62** |
| Sharpe, gross, unsmoothed | -0.64 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.48 / -0.51 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.67 / -0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -2% / 15% / -8% |
| rank IC (1 session ahead), mean | -0.0025 |
| IC information ratio, annualised | -0.68 |
| IC t-stat (Newey-West, 10 lags) | -2.18 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | -0.0023 / -1.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.01 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.77 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.77 |
| Sharpe, net, traded one session later | -0.77 |
| Sharpe, net of the cost model ($100M) | -0.82 |
| annual return, net of 5 bps | -2.78% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.47% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.08% / -1.19% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.62 | -0.36 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | -0.64 | -0.41 |
| residual Sharpe after momentum and reversal | -0.48 | -0.24 |
| Sharpe, gross, returns clipped at ±30% | -0.67 | -0.34 |
| rank IC x 100 | -0.25 | -0.06 |
| IC t-stat | -2.18 | -0.43 |
| P&L t-stat, gross, unsmoothed | -2.01 | -1.28 |
| Sharpe, gross, best-net half-life | -0.62 | -0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.77 | -0.46 |
| best-net half-life | 40 | 60 |
| style R² | 0.68 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.62 | **-0.48** | -0.43 | -0.02 | 0.29 |
| unsmoothed (h0) | -0.64 | -0.51 | -0.47 | -0.01 | 0.30 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.09 | -0.36 | -0.06 | 0.04 | -0.10 | -0.49 | 0.03 | -0.50 | 0.05 | 0.47 | 0.42 | 0.50 | 0.49 | -0.42 | 0.68 | -1.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.83 | -0.64 | -3.19% | 0.47% | 3.8% |
| 2 | -0.79 | -0.63 | -3.03% | 0.36% | 2.8% |
| 5 | -0.78 | -0.63 | -2.97% | 0.32% | 2.6% |
| 10 | -0.78 | -0.63 | -2.93% | 0.30% | 2.4% |
| 20 | -0.77 | -0.62 | -2.85% | 0.29% | 2.3% |
| 40 | -0.77 | -0.62 | -2.78% | 0.27% | 2.2% |
| 60 | -0.77 | -0.63 | -2.74% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.25 | -0.24 | -0.24 | -0.24 | -0.24 | -0.23 | -0.23 | -0.23 | -0.23 | -0.24 | -0.24 | -0.23 | -0.23 | -0.24 | -0.24 | -0.25 | -0.25 | -0.24 | -0.25 | -0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | -0.24 | -0.48 | -0.56 | -0.91 | -0.24 | -0.48 |
| 2013 | 0.24 | 0.49 | 0.22 | 0.24 | -0.13 | 0.49 | 0.22 |
| 2014 | -0.16 | -1.57 | -1.79 | -1.43 | -1.71 | -1.57 | -1.79 |
| 2015 | -0.37 | -1.41 | -1.58 | -1.27 | -1.49 | -1.41 | -1.58 |
| 2016 | 0.11 | 1.22 | 1.06 | 1.18 | 0.98 | 1.22 | 1.06 |
| 2017 | -0.61 | -2.02 | -2.19 | -1.83 | -2.06 | -2.02 | -2.19 |
| 2018 | -0.51 | -1.68 | -1.84 | -1.66 | -1.88 | -1.68 | -1.84 |
| 2019 | -0.17 | -0.29 | -0.46 | -0.18 | -0.39 | -0.29 | -0.46 |
| 2020 | -1.25 | -1.88 | -1.99 | -2.02 | -2.14 | -1.88 | -1.99 |
| 2021 | 0.28 | 0.94 | 0.83 | 0.90 | 0.75 | 0.94 | 0.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.62

- Top 1% of name-days: -2% of the gross P&L (15% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe -0.67 (return a year -2.38% against -2.25%).
- Against the market: long side -1.08% a year (Sharpe -0.48), short side -1.19% (Sharpe -0.43; positive = its names lagged the market); long share 47%. Raw: long 6.79%, short -9.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | -0.08% | -0.45 | 0.01 |
| mid | 7% | -0.15% | -0.10 | 0.32 |
| high | 90% | -2.02% | -0.79 | 0.67 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.216% | 9.6% | 2478 |
| GME@2004-01-02 | GME | 0.191% | -8.5% | 2284 |
| BLNK@2018-02-14 | BLNK | 0.148% | -6.6% | 335 |
| AMZN@2004-01-02 | AMZN | -0.125% | 5.5% | 2517 |
| WHR@2004-01-02 | WHR | 0.114% | -5.1% | 2517 |
| LNG@2004-01-02 | LNG | -0.106% | 4.7% | 2460 |
| RHI@2004-01-02 | RHI | 0.106% | -4.7% | 2517 |
| W@2014-10-02 | W | -0.100% | 4.4% | 1573 |
| MELI@2007-08-10 | MELI | 0.093% | -4.1% | 2517 |
| AOS@2004-01-02 | AOS | 0.086% | -3.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00377 | 134.8% | 0.5088% | -2.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00406 | 103.9% | 0.4223% | -1.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00375 | 92.7% | 0.3480% | -1.5% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.00663 | 48.3% | 0.3204% | -1.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00309 | 98.0% | -0.3032% | 1.3% |  |
| 2019-11-01 | CRC@2014-12-01 | CRC | 0.00523 | 50.1% | 0.2618% | -1.2% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00383 | 67.9% | 0.2599% | -1.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00271 | 95.2% | 0.2583% | -1.1% |  |
| 2016-11-30 | CRC@2014-12-01 | CRC | 0.00537 | 44.4% | 0.2386% | -1.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00237 | 99.8% | -0.2369% | 1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.64

- Top 1% of name-days: 9% of the gross P&L (14% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe -0.67 (return a year -2.56% against -2.46%).
- Against the market: long side -1.24% a year (Sharpe -0.55), short side -1.27% (Sharpe -0.42; positive = its names lagged the market); long share 49%. Raw: long 6.63%, short -9.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | 0.00% | n/a | 0.00 |
| mid | 24% | -0.60% | -0.36 | 0.32 |
| high | 76% | -1.86% | -0.71 | 0.68 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.216% | 8.8% | 2478 |
| GME@2004-01-02 | GME | 0.216% | -8.7% | 2249 |
| BLNK@2018-02-14 | BLNK | 0.135% | -5.5% | 335 |
| AMZN@2004-01-02 | AMZN | -0.126% | 5.1% | 2517 |
| WHR@2004-01-02 | WHR | 0.117% | -4.7% | 2517 |
| MELI@2007-08-10 | MELI | 0.109% | -4.4% | 2517 |
| RHI@2004-01-02 | RHI | 0.106% | -4.3% | 2517 |
| LNG@2004-01-02 | LNG | -0.103% | 4.2% | 2451 |
| W@2014-10-02 | W | -0.095% | 3.9% | 1573 |
| AOS@2004-01-02 | AOS | 0.092% | -3.7% | 2367 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00421 | 134.8% | 0.5673% | -2.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00434 | 103.9% | 0.4515% | -1.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00423 | 92.7% | 0.3924% | -1.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00332 | 98.0% | -0.3250% | 1.3% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.00630 | 48.3% | 0.3045% | -1.2% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00420 | 67.9% | 0.2853% | -1.2% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00384 | 73.1% | 0.2807% | -1.1% |  |
| 2021-08-04 | MOXC@2016-11-15 | MOXC | 0.00770 | -35.6% | -0.2743% | 1.1% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.00566 | 47.2% | 0.2669% | -1.1% |  |
| 2019-11-01 | CRC@2014-12-01 | CRC | 0.00505 | 50.1% | 0.2532% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | -0.12 | -0.49 |

## Trials

Trials in this window, every evaluation counted: **55,050**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
