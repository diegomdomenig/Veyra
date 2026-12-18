# r2_fq4_sbc_burden__tagged

The main score only where a stock-pay item is tagged (no zero fill).

Family FU-Q, catalogue idea FQ4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.39** |
| Sharpe, gross, unsmoothed | -0.39 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.22 / -0.22 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.40 / -0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 11% / 13% / -10% |
| rank IC (1 session ahead), mean | -0.0018 |
| IC information ratio, annualised | -0.33 |
| IC t-stat (Newey-West, 10 lags) | -1.00 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0018 / -0.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.18 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.56 |
| Sharpe, net, traded one session later | -0.56 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | -2.03% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.34% / -1.17% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 72% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.39 | -0.25 |
| best-gross half-life | 0 | 5 |
| Sharpe, gross, unsmoothed | -0.39 | -0.26 |
| residual Sharpe after momentum and reversal | -0.22 | -0.11 |
| Sharpe, gross, returns clipped at ±30% | -0.40 | -0.21 |
| rank IC x 100 | -0.18 | 0.15 |
| IC t-stat | -1.00 | 0.64 |
| P&L t-stat, gross, unsmoothed | -1.18 | -0.79 |
| Sharpe, gross, best-net half-life | -0.40 | -0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.55 | -0.36 |
| best-net half-life | 5 | 10 |
| style R² | 0.74 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.39 | **-0.22** | -0.43 | -0.01 | 0.27 |
| unsmoothed (h0) | -0.39 | -0.22 | -0.43 | -0.01 | 0.27 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.05 | -0.45 | -0.02 | 0.03 | -0.21 | -0.47 | 0.03 | -0.45 | 0.09 | 0.45 | 0.44 | 0.57 | 0.52 | -0.43 | 0.74 | -1.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.56 | -0.39 | -2.08% | 0.37% | 2.9% |
| 2 | -0.55 | -0.40 | -2.05% | 0.31% | 2.4% |
| 5 | -0.55 | -0.40 | -2.03% | 0.29% | 2.3% |
| 10 | -0.55 | -0.41 | -2.04% | 0.28% | 2.2% |
| 20 | -0.57 | -0.42 | -2.06% | 0.28% | 2.2% |
| 40 | -0.59 | -0.44 | -2.11% | 0.28% | 2.2% |
| 60 | -0.60 | -0.45 | -2.14% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.18 | -0.19 | -0.19 | -0.19 | -0.19 | -0.19 | -0.19 | -0.19 | -0.19 | -0.19 | -0.19 | -0.18 | -0.19 | -0.19 | -0.18 | -0.20 | -0.20 | -0.20 | -0.20 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.42 | 0.72 | 0.38 | 0.72 | 0.38 | 0.69 | 0.40 |
| 2013 | 0.54 | -0.08 | -0.42 | -0.08 | -0.42 | -0.13 | -0.43 |
| 2014 | -0.16 | -0.87 | -1.13 | -0.87 | -1.13 | -0.89 | -1.12 |
| 2015 | -0.65 | -1.48 | -1.67 | -1.48 | -1.67 | -1.51 | -1.68 |
| 2016 | 0.64 | 1.62 | 1.44 | 1.62 | 1.44 | 1.57 | 1.41 |
| 2017 | -0.55 | -1.01 | -1.21 | -1.01 | -1.21 | -1.01 | -1.18 |
| 2018 | -0.88 | -1.80 | -1.99 | -1.80 | -1.99 | -1.78 | -1.94 |
| 2019 | -0.44 | -0.41 | -0.59 | -0.41 | -0.59 | -0.48 | -0.64 |
| 2020 | -1.49 | -1.73 | -1.84 | -1.73 | -1.84 | -1.72 | -1.82 |
| 2021 | 0.73 | 1.41 | 1.28 | 1.41 | 1.28 | 1.45 | 1.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.39

- Top 1% of name-days: 11% of the gross P&L (13% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe -0.40 (return a year -1.46% against -1.46%).
- Against the market: long side -0.34% a year (Sharpe -0.19), short side -1.15% (Sharpe -0.49; positive = its names lagged the market); long share 23%. Raw: long 7.54%, short -9.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -29% | 0.43% | 0.30 | 0.33 |
| mid | 54% | -0.79% | -0.52 | 0.33 |
| high | 75% | -1.11% | -0.73 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.113% | 7.7% | 2478 |
| GME@2004-01-02 | GME | 0.110% | -7.5% | 2285 |
| UBNT@2011-10-14 | UI | 0.081% | -5.5% | 2307 |
| HEES@2006-01-31 | HEES | 0.079% | -5.4% | 2412 |
| AMZN@2004-01-02 | AMZN | -0.068% | 4.7% | 2517 |
| IPAR@2004-01-02 | IPAR | 0.060% | -4.1% | 2468 |
| SGMS@2004-01-02 | SGMS | 0.059% | -4.0% | 2358 |
| W@2014-10-02 | W | -0.058% | 4.0% | 1574 |
| DXCM@2005-04-14 | DXCM | -0.054% | 3.7% | 2480 |
| STRP@2013-08-01 |  | 0.054% | -3.7% | 565 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00241 | 151.2% | 0.3647% | -2.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00219 | 134.8% | 0.2957% | -2.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00182 | 146.0% | 0.2650% | -1.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00241 | 103.9% | 0.2501% | -1.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00218 | 92.7% | 0.2017% | -1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00085 | 230.9% | -0.1952% | 1.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00168 | 112.4% | 0.1886% | -1.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00157 | 98.0% | -0.1534% | 1.0% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00223 | 67.9% | 0.1515% | -1.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00090 | 168.1% | -0.1509% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | -0.12 | -0.59 |

## Trials

Trials in this window, every evaluation counted: **55,904**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
