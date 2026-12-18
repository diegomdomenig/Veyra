# r2_fq4_sbc_burden__small

The main score in the less liquid half (63-session dollar volume) only.

Family FU-Q, catalogue idea FQ4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.13** |
| Sharpe, gross, unsmoothed | -0.13 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.04 / 0.04 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.09 / -0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -127% / 13% / -141% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.01 |
| IC t-stat (Newey-West, 10 lags) | 0.03 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 7% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.38 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.33 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.80 |
| annual return, net of 5 bps | -1.24% |
| daily turnover | 4.1% |
| cost-model cost a year | 2.24% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.21% / -0.68% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.13 | -0.08 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.13 | -0.08 |
| residual Sharpe after momentum and reversal | 0.04 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | -0.09 | -0.01 |
| rank IC x 100 | 0.00 | 0.12 |
| IC t-stat | 0.03 | 1.04 |
| P&L t-stat, gross, unsmoothed | -0.38 | -0.23 |
| Sharpe, gross, best-net half-life | -0.13 | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | -0.23 |
| best-net half-life | 0 | 0 |
| style R² | 0.63 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.13 | **0.04** | -0.35 | 0.00 | 0.19 |
| unsmoothed (h0) | -0.13 | 0.04 | -0.35 | 0.00 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.05 | -0.43 | 0.00 | -0.01 | -0.24 | -0.38 | 0.00 | -0.35 | 0.11 | 0.39 | 0.43 | 0.56 | 0.50 | -0.39 | 0.63 | -0.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.33 | -0.13 | -1.24% | 0.51% | 4.1% |
| 2 | -0.34 | -0.17 | -1.26% | 0.39% | 3.1% |
| 5 | -0.36 | -0.19 | -1.32% | 0.36% | 2.8% |
| 10 | -0.38 | -0.22 | -1.40% | 0.34% | 2.7% |
| 20 | -0.42 | -0.26 | -1.50% | 0.32% | 2.6% |
| 40 | -0.45 | -0.29 | -1.58% | 0.31% | 2.5% |
| 60 | -0.46 | -0.30 | -1.62% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | -0.00 | -0.01 | -0.01 | -0.02 | -0.02 | -0.02 | -0.02 | -0.02 | 0.00 | -0.01 | 0.00 | -0.01 | -0.00 | 0.00 | -0.00 | -0.01 | -0.02 | -0.01 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.42 | 1.86 | 1.46 | 1.86 | 1.46 | 1.86 | 1.46 |
| 2013 | 0.14 | -0.25 | -0.62 | -0.25 | -0.62 | -0.25 | -0.62 |
| 2014 | 0.00 | -0.67 | -0.96 | -0.67 | -0.96 | -0.67 | -0.96 |
| 2015 | -0.26 | -1.56 | -1.77 | -1.56 | -1.77 | -1.56 | -1.77 |
| 2016 | 0.45 | 2.18 | 2.00 | 2.18 | 2.00 | 2.18 | 2.00 |
| 2017 | -0.08 | -0.47 | -0.70 | -0.47 | -0.70 | -0.47 | -0.70 |
| 2018 | -0.44 | -1.67 | -1.91 | -1.67 | -1.91 | -1.67 | -1.91 |
| 2019 | -0.28 | -1.03 | -1.24 | -1.03 | -1.24 | -1.03 | -1.24 |
| 2020 | -0.43 | -0.88 | -1.01 | -0.88 | -1.01 | -0.88 | -1.01 |
| 2021 | 0.50 | 1.41 | 1.23 | 1.41 | 1.23 | 1.41 | 1.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.13

- Top 1% of name-days: -127% of the gross P&L (13% of the absolute contributions); top 10 names: -141%.
- Returns clipped at ±30%: gross Sharpe -0.09 (return a year -0.31% against -0.47%).
- Against the market: long side 0.21% a year (Sharpe 0.08), short side -0.68% (Sharpe -0.25; positive = its names lagged the market); long share -43%. Raw: long 8.08%, short -8.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -104% | 0.49% | 0.18 | 0.66 |
| mid | 204% | -0.97% | -0.55 | 0.34 |
| high | 0% | -0.00% | -0.31 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.162% | -34.3% | 489 |
| HEES@2006-01-31 | HEES | 0.124% | -26.1% | 2411 |
| IPAR@2004-01-02 | IPAR | 0.111% | -23.3% | 2468 |
| SGMS@2004-01-02 | SGMS | 0.097% | -20.5% | 1770 |
| VVI@2004-01-02 | VVI | 0.087% | -18.5% | 2469 |
| UBNT@2011-10-14 | UI | 0.086% | -18.1% | 1339 |
| ASF@2004-01-02 | NSP | 0.086% | -18.1% | 2109 |
| TEN@2004-01-02 | TEN | -0.082% | 17.3% | 744 |
| ADPT@2014-06-25 | ADPT | -0.082% | 17.3% | 226 |
| CWEI@2004-01-02 | CWEI | 0.078% | -16.4% | 1143 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00444 | 151.2% | 0.6716% | -14.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00327 | 146.0% | 0.4772% | -10.1% |  |
| 2019-11-08 | ANAB@2017-01-26 | ANAB | 0.00547 | -71.8% | -0.3933% | 8.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00150 | 230.9% | -0.3461% | 7.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00302 | 112.4% | 0.3400% | -7.2% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | 0.00462 | -68.0% | -0.3142% | 6.6% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | 0.00521 | -57.4% | -0.2993% | 6.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00171 | 170.8% | -0.2918% | 6.2% |  |
| 2015-01-12 | TKMR@2010-11-15 | TKMR | 0.00467 | 57.2% | 0.2671% | -5.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00290 | 87.7% | 0.2545% | -5.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.05 | -0.53 |

## Trials

Trials in this window, every evaluation counted: **55,848**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
