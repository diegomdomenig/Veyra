# r2_fq46_intangible_adj_bp__xtech

The main score outside technology and health care (names inside at 0).

Family FU-Q, catalogue idea FQ46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.28** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.58 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.25 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 181% / 12% / -64% |
| rank IC (1 session ahead), mean | -0.0024 |
| IC information ratio, annualised | -0.90 |
| IC t-stat (Newey-West, 10 lags) | -2.70 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | -0.0028 / -2.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.82 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.15% / 0.46% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.28 | 0.39 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.28 | 0.39 |
| residual Sharpe after momentum and reversal | 0.58 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | 0.35 |
| rank IC x 100 | -0.24 | -0.26 |
| IC t-stat | -2.70 | -2.30 |
| P&L t-stat, gross, unsmoothed | 0.82 | 1.18 |
| Sharpe, gross, best-net half-life | 0.28 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | 0.20 |
| best-net half-life | 0 | 0 |
| style R² | 0.59 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.28 | **0.58** | -0.30 | 0.04 | 0.39 |
| unsmoothed (h0) | 0.28 | 0.58 | -0.30 | 0.04 | 0.39 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.20 | -0.11 | -0.04 | 0.07 | -0.01 | -0.55 | -0.07 | -0.40 | -0.10 | 0.35 | 0.59 | 0.28 | 0.24 | -0.28 | 0.59 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.02 | 0.28 | -0.05% | 0.41% | 3.3% |
| 2 | -0.04 | 0.20 | -0.10% | 0.29% | 2.3% |
| 5 | -0.08 | 0.15 | -0.18% | 0.26% | 2.1% |
| 10 | -0.11 | 0.12 | -0.23% | 0.25% | 2.0% |
| 20 | -0.13 | 0.10 | -0.27% | 0.24% | 1.9% |
| 40 | -0.14 | 0.09 | -0.29% | 0.24% | 1.9% |
| 60 | -0.15 | 0.08 | -0.32% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.24 | -0.25 | -0.25 | -0.26 | -0.26 | -0.27 | -0.26 | -0.26 | -0.25 | -0.26 | -0.25 | -0.26 | -0.26 | -0.26 | -0.26 | -0.26 | -0.27 | -0.27 | -0.27 | -0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 0.91 | 0.58 | 0.91 | 0.58 | 0.91 | 0.58 |
| 2013 | -0.30 | 0.14 | -0.29 | 0.14 | -0.29 | 0.14 | -0.29 |
| 2014 | -0.19 | -0.31 | -0.71 | -0.31 | -0.71 | -0.31 | -0.71 |
| 2015 | -0.56 | -0.44 | -0.73 | -0.44 | -0.73 | -0.44 | -0.73 |
| 2016 | 0.33 | 1.40 | 1.09 | 1.40 | 1.09 | 1.40 | 1.09 |
| 2017 | -0.68 | -2.49 | -2.90 | -2.49 | -2.90 | -2.49 | -2.90 |
| 2018 | -0.30 | -0.24 | -0.58 | -0.24 | -0.58 | -0.24 | -0.58 |
| 2019 | -0.55 | -0.24 | -0.52 | -0.24 | -0.52 | -0.24 | -0.52 |
| 2020 | -0.47 | 0.59 | 0.35 | 0.59 | 0.35 | 0.59 | 0.35 |
| 2021 | 0.29 | 2.17 | 1.88 | 2.17 | 1.88 | 2.17 | 1.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.28

- Top 1% of name-days: 181% of the gross P&L (12% of the absolute contributions); top 10 names: -64%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.54% against 0.61%).
- Against the market: long side 0.15% a year (Sharpe 0.05), short side 0.46% (Sharpe 0.22; positive = its names lagged the market); long share 24%. Raw: long 8.03%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 178% | 1.09% | 1.09 | 0.33 |
| mid | -43% | -0.27% | -0.23 | 0.33 |
| high | -35% | -0.21% | -0.17 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOOT@2014-10-30 | BOOT | -0.076% | -12.4% | 1471 |
| LNG@2004-01-02 | LNG | -0.067% | -10.9% | 2517 |
| NAV@2004-01-02 |  | -0.066% | -10.8% | 2391 |
| MOH@2004-01-02 | MOH | -0.065% | -10.7% | 2517 |
| RH@2012-11-02 | RH | -0.059% | -9.5% | 2055 |
| IHP@2004-01-02 | DIN | -0.058% | -9.4% | 2517 |
| DPZ@2004-07-13 | DPZ | -0.057% | -9.3% | 2517 |
| PCS@2007-04-19 | TMUS | 0.056% | 9.2% | 2517 |
| W@2014-10-02 | W | -0.056% | -9.1% | 1574 |
| RLGY@2012-10-11 | RLGY | 0.055% | 9.0% | 1722 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00209 | 114.4% | -0.2385% | -3.9% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00243 | -87.3% | 0.2123% | 3.5% | yes |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.00277 | 76.6% | -0.2120% | -3.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00139 | 151.2% | -0.2098% | -3.4% |  |
| 2012-05-31 | END@2004-06-15 | END | -0.00262 | 70.5% | -0.1848% | -3.0% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.00237 | 71.6% | -0.1699% | -2.8% |  |
| 2020-03-20 | GCA@2005-09-23 | EVRI | -0.00352 | 45.3% | -0.1593% | -2.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00108 | 146.0% | 0.1581% | 2.6% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00182 | 85.8% | -0.1564% | -2.5% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | -0.00231 | -67.2% | 0.1552% | 2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | -0.25 | -0.42 |

## Trials

Trials in this window, every evaluation counted: **48,484**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
