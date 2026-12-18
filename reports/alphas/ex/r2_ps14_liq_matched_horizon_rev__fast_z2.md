# r2_ps14_liq_matched_horizon_rev__fast_z2

-Z_2 to t-1 only in the fastest third (slow < 1/3): the sharp test.

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.33 / -0.19 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.86 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 119% / 19% / -9% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.07 |
| IC t-stat (Newey-West, 10 lags) | -0.21 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.09 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -2.05 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 28.2% |
| cost-model cost a year | 14.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.27% / 1.27% |
| beta to the equal-weighted market | 0.09 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.75 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.42 | 0.34 |
| residual Sharpe after momentum and reversal | 0.33 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 0.80 |
| rank IC x 100 | -0.02 | -0.01 |
| IC t-stat | -0.21 | -0.07 |
| P&L t-stat, gross, unsmoothed | 1.09 | 1.01 |
| Sharpe, gross, best-net half-life | 0.66 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | 0.04 |
| best-net half-life | 10 | 10 |
| style R² | 0.58 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.77 | **0.33** | -0.18 | 1.23 | 0.74 |
| unsmoothed (h0) | 0.42 | -0.19 | -0.04 | 0.94 | 0.52 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.36 | 0.07 | -0.07 | 0.04 | 0.21 | -0.24 | -0.66 | -0.02 | -0.28 | 0.12 | 0.24 | 0.11 | 0.14 | -0.01 | 0.58 | -1.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.08 | 0.42 | -10.18% | 11.97% | 95.0% |
| 2 | -0.61 | 0.77 | -3.27% | 7.15% | 56.8% |
| 5 | -0.17 | 0.77 | -0.92% | 4.88% | 38.7% |
| 10 | -0.05 | 0.66 | -0.25% | 3.55% | 28.2% |
| 20 | -0.13 | 0.39 | -0.73% | 2.59% | 20.6% |
| 40 | -0.31 | 0.09 | -1.71% | 1.95% | 15.5% |
| 60 | -0.39 | -0.05 | -2.23% | 1.71% | 13.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | 0.03 | 0.01 | -0.14 | -0.12 | -0.02 | -0.05 | -0.08 | -0.10 | -0.08 | 0.07 | 0.07 | -0.05 | -0.09 | -0.11 | -0.12 | -0.08 | 0.01 | -0.02 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 2.53 | 0.95 | 2.40 | -2.28 | 2.28 | 1.25 |
| 2013 | 0.14 | 0.85 | -0.92 | 0.56 | -4.14 | 0.19 | -1.06 |
| 2014 | -0.26 | -0.07 | -1.25 | -1.32 | -4.84 | -0.56 | -1.37 |
| 2015 | -0.18 | -0.17 | -1.24 | -0.82 | -3.94 | -0.42 | -1.17 |
| 2016 | -0.22 | 0.40 | -0.85 | -0.03 | -3.27 | 0.78 | -0.14 |
| 2017 | -0.05 | 1.59 | -0.01 | 0.56 | -3.71 | 1.60 | 0.42 |
| 2018 | 0.17 | 1.33 | -0.27 | 2.25 | -1.71 | 0.73 | -0.44 |
| 2019 | -0.47 | 0.14 | -1.25 | -0.63 | -3.99 | 0.78 | -0.25 |
| 2020 | 0.63 | 1.75 | 1.29 | 2.09 | 0.91 | 1.50 | 1.15 |
| 2021 | -0.34 | 0.12 | -0.58 | -1.15 | -3.03 | 0.14 | -0.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.77

- Top 1% of name-days: 119% of the gross P&L (19% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 4.41% against 4.21%).
- Against the market: long side 2.50% a year (Sharpe 0.47), short side 1.70% (Sharpe 0.44; positive = its names lagged the market); long share 59%. Raw: long 10.37%, short -6.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 1.04% | 0.53 | 0.26 |
| mid | 48% | 2.03% | 0.83 | 0.40 |
| high | 27% | 1.14% | 0.45 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.120% | -2.9% | 2014 |
| AVII@2004-01-02 | SRPT | -0.112% | -2.7% | 2328 |
| AMC@2013-12-18 | AMC | -0.102% | -2.4% | 946 |
| INSM@2004-01-02 | INSM | 0.096% | 2.3% | 2055 |
| GME@2004-01-02 | GME | -0.080% | -1.9% | 2285 |
| MGNX@2013-10-10 | MGNX | 0.077% | 1.8% | 1742 |
| INHX@2004-06-04 |  | 0.074% | 1.8% | 40 |
| SGMS@2004-01-02 | SGMS | -0.071% | -1.7% | 2517 |
| UNFI@2004-01-02 | UNFI | -0.068% | -1.6% | 1850 |
| BOOT@2014-10-30 | BOOT | -0.067% | -1.6% | 1471 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00425 | 281.1% | -1.1948% | -2.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00522 | 199.7% | -1.0429% | -2.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00550 | 134.8% | -0.7413% | -1.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00513 | 140.1% | 0.7183% | 1.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00618 | 95.2% | -0.5886% | -1.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00329 | 171.6% | 0.5654% | 1.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00489 | 112.4% | -0.5497% | -1.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00382 | 130.4% | 0.4980% | 1.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00481 | 92.7% | -0.4462% | -1.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00299 | 145.0% | 0.4332% | 1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.42

- Top 1% of name-days: 90% of the gross P&L (11% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 2.15% against 2.04%).
- Against the market: long side 1.01% a year (Sharpe 0.19), short side 1.04% (Sharpe 0.25; positive = its names lagged the market); long share 49%. Raw: long 8.88%, short -6.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.58% | 0.31 | 0.25 |
| mid | 51% | 1.04% | 0.44 | 0.40 |
| high | 21% | 0.43% | 0.19 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.225% | -11.0% | 2284 |
| PBYI@2012-10-19 | PBYI | 0.128% | 6.3% | 1906 |
| AVII@2004-01-02 | SRPT | -0.121% | -5.9% | 2197 |
| ICPT@2012-10-11 | ICPT | -0.096% | -4.7% | 1984 |
| AMC@2013-12-18 | AMC | -0.095% | -4.6% | 945 |
| LCI@2004-01-02 | LCI | 0.082% | 4.0% | 1636 |
| CHRS@2014-11-06 | CHRS | 0.076% | 3.7% | 1425 |
| GGC@2004-01-02 |  | -0.075% | -3.7% | 1175 |
| RAD@2004-01-02 | RAD | -0.075% | -3.7% | 1376 |
| CAKE@2004-01-02 | CAKE | 0.072% | 3.5% | 896 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00292 | 295.4% | 0.8616% | 4.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00227 | 281.1% | -0.6393% | -3.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00372 | 134.8% | -0.5015% | -2.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00244 | 193.5% | 0.4720% | 2.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00476 | 95.2% | -0.4529% | -2.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00220 | 199.7% | -0.4399% | -2.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00277 | 145.0% | 0.4019% | 2.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00298 | 130.4% | 0.3885% | 1.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00225 | 171.6% | 0.3855% | 1.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00356 | 103.9% | -0.3705% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | 0.01 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **5,504**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
