# r2_fq46_intangible_adj_bp__small

The main score in the less liquid half (63-session dollar volume, previous session) only.

Family FU-Q, catalogue idea FQ46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.82 / 0.82 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.50 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 59% / 12% / -52% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.65 |
| IC t-stat (Newey-West, 10 lags) | -1.92 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0014 / -1.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.46 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | 0.43% |
| daily turnover | 4.4% |
| cost-model cost a year | 2.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.10% / 0.12% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.55 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.54 | 0.55 |
| residual Sharpe after momentum and reversal | 0.82 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.48 |
| rank IC x 100 | -0.14 | -0.28 |
| IC t-stat | -1.92 | -3.12 |
| P&L t-stat, gross, unsmoothed | 1.46 | 1.53 |
| Sharpe, gross, best-net half-life | 0.54 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.27 |
| best-net half-life | 0 | 0 |
| style R² | 0.45 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.54 | **0.82** | -0.27 | 0.04 | 0.29 |
| unsmoothed (h0) | 0.54 | 0.82 | -0.27 | 0.04 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.16 | -0.13 | 0.08 | -0.03 | -0.04 | -0.49 | -0.04 | -0.34 | -0.04 | 0.26 | 0.50 | 0.19 | 0.15 | -0.25 | 0.45 | 0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.19 | 0.54 | 0.43% | 0.55% | 4.4% |
| 2 | 0.18 | 0.46 | 0.41% | 0.37% | 3.0% |
| 5 | 0.14 | 0.40 | 0.32% | 0.33% | 2.6% |
| 10 | 0.12 | 0.37 | 0.26% | 0.31% | 2.4% |
| 20 | 0.11 | 0.35 | 0.24% | 0.29% | 2.3% |
| 40 | 0.10 | 0.35 | 0.22% | 0.28% | 2.2% |
| 60 | 0.09 | 0.33 | 0.19% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.15 | -0.17 | -0.18 | -0.18 | -0.18 | -0.19 | -0.19 | -0.19 | -0.19 | -0.19 | -0.19 | -0.19 | -0.20 | -0.20 | -0.21 | -0.20 | -0.21 | -0.22 | -0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 1.92 | 1.48 | 1.92 | 1.48 | 1.92 | 1.48 |
| 2013 | -0.16 | -0.77 | -1.25 | -0.77 | -1.25 | -0.77 | -1.25 |
| 2014 | 0.11 | 1.01 | 0.55 | 1.01 | 0.55 | 1.01 | 0.55 |
| 2015 | -0.45 | -0.40 | -0.70 | -0.40 | -0.70 | -0.40 | -0.70 |
| 2016 | 0.13 | 1.20 | 0.85 | 1.20 | 0.85 | 1.20 | 0.85 |
| 2017 | -0.57 | -2.09 | -2.52 | -2.09 | -2.52 | -2.09 | -2.52 |
| 2018 | -0.20 | 0.56 | 0.16 | 0.56 | 0.16 | 0.56 | 0.16 |
| 2019 | -0.39 | 0.09 | -0.25 | 0.09 | -0.25 | 0.09 | -0.25 |
| 2020 | -0.27 | 0.69 | 0.43 | 0.69 | 0.43 | 0.69 | 0.43 |
| 2021 | 0.16 | 2.91 | 2.55 | 2.91 | 2.55 | 2.91 | 2.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.54

- Top 1% of name-days: 59% of the gross P&L (12% of the absolute contributions); top 10 names: -52%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 1.11% against 1.23%).
- Against the market: long side 1.10% a year (Sharpe 0.42), short side 0.12% (Sharpe 0.05; positive = its names lagged the market); long share 90%. Raw: long 8.99%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 95% | 1.17% | 0.72 | 0.67 |
| mid | 5% | 0.06% | 0.05 | 0.33 |
| high | 0% | 0.00% | 0.29 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOOT@2014-10-30 | BOOT | -0.136% | -11.1% | 1395 |
| SGMS@2004-01-02 | SGMS | -0.115% | -9.4% | 1782 |
| STRP@2013-08-01 |  | -0.073% | -6.0% | 489 |
| AMHC@2004-01-02 | TVTY | -0.070% | -5.7% | 2488 |
| STC@2004-01-02 | STC | -0.066% | -5.4% | 2517 |
| ARM@2004-01-02 | MTOR | -0.064% | -5.2% | 2090 |
| FOLD@2007-05-31 | FOLD | -0.063% | -5.1% | 921 |
| BPOP@2004-01-02 | BPOP | 0.058% | 4.7% | 1389 |
| LGIH@2013-11-07 | LGIH | -0.058% | -4.7% | 1488 |
| ICPT@2012-10-11 | ICPT | -0.057% | -4.7% | 297 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00154 | 281.1% | -0.4328% | -3.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00154 | 230.9% | 0.3557% | 2.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00204 | 151.2% | -0.3080% | -2.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00149 | 193.5% | 0.2874% | 2.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00185 | 145.0% | -0.2675% | -2.2% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00293 | -87.3% | 0.2557% | 2.1% | yes |
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.00347 | 71.6% | -0.2484% | -2.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00174 | 130.4% | 0.2272% | 1.9% |  |
| 2012-05-31 | END@2004-06-15 | END | -0.00314 | 70.5% | -0.2213% | -1.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00192 | 114.4% | -0.2191% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.16 | 2.02 |

## Trials

Trials in this window, every evaluation counted: **48,904**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
