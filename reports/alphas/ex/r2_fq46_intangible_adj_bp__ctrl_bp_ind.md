# r2_fq46_intangible_adj_bp__ctrl_bp_ind

Control: plain book-to-price within industry, ind(equity / market cap), same frame and dating as the main.

Family FU-Q, catalogue idea FQ46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.11** |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.11 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.07 / -0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -48% / 12% / 131% |
| rank IC (1 session ahead), mean | -0.0042 |
| IC information ratio, annualised | -0.88 |
| IC t-stat (Newey-West, 10 lags) | -2.67 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0042 / -2.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.33 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | -1.02% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.29% / -0.62% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.11 | 0.12 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.11 | 0.12 |
| residual Sharpe after momentum and reversal | 0.11 | 0.10 |
| Sharpe, gross, returns clipped at ±30% | -0.07 | 0.14 |
| rank IC x 100 | -0.42 | -0.48 |
| IC t-stat | -2.67 | -2.49 |
| P&L t-stat, gross, unsmoothed | -0.33 | 0.38 |
| Sharpe, gross, best-net half-life | -0.11 | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 | -0.04 |
| best-net half-life | 0 | 0 |
| style R² | 0.85 | 0.84 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.11 | **0.11** | -0.51 | 0.12 | 0.61 |
| unsmoothed (h0) | -0.11 | 0.11 | -0.51 | 0.12 | 0.61 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.22 | -0.28 | -0.04 | 0.08 | -0.06 | -0.70 | -0.14 | -0.49 | -0.07 | 0.42 | 0.66 | 0.46 | 0.40 | -0.36 | 0.85 | -1.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | -0.11 | -1.02% | 0.44% | 3.5% |
| 2 | -0.36 | -0.18 | -1.09% | 0.30% | 2.4% |
| 5 | -0.40 | -0.23 | -1.21% | 0.28% | 2.2% |
| 10 | -0.43 | -0.26 | -1.29% | 0.26% | 2.1% |
| 20 | -0.46 | -0.29 | -1.38% | 0.25% | 2.0% |
| 40 | -0.49 | -0.32 | -1.44% | 0.25% | 2.0% |
| 60 | -0.52 | -0.34 | -1.48% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.42 | -0.43 | -0.44 | -0.44 | -0.45 | -0.45 | -0.46 | -0.46 | -0.46 | -0.45 | -0.45 | -0.46 | -0.46 | -0.47 | -0.46 | -0.47 | -0.47 | -0.48 | -0.48 | -0.48 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 0.81 | 0.50 | 0.81 | 0.50 | 0.81 | 0.50 |
| 2013 | 0.06 | -0.12 | -0.51 | -0.12 | -0.51 | -0.12 | -0.51 |
| 2014 | -0.09 | -0.10 | -0.44 | -0.10 | -0.44 | -0.10 | -0.44 |
| 2015 | -1.20 | -1.09 | -1.29 | -1.09 | -1.29 | -1.09 | -1.29 |
| 2016 | 0.55 | 1.61 | 1.36 | 1.61 | 1.36 | 1.61 | 1.36 |
| 2017 | -1.08 | -2.16 | -2.47 | -2.16 | -2.47 | -2.16 | -2.47 |
| 2018 | -1.11 | -1.39 | -1.65 | -1.39 | -1.65 | -1.39 | -1.65 |
| 2019 | -0.51 | 0.19 | -0.02 | 0.19 | -0.02 | 0.19 | -0.02 |
| 2020 | -0.97 | -0.47 | -0.63 | -0.47 | -0.63 | -0.47 | -0.63 |
| 2021 | 0.10 | 1.36 | 1.14 | 1.36 | 1.14 | 1.36 | 1.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.11

- Top 1% of name-days: -48% of the gross P&L (12% of the absolute contributions); top 10 names: 131%.
- Returns clipped at ±30%: gross Sharpe -0.07 (return a year -0.21% against -0.33%).
- Against the market: long side 0.29% a year (Sharpe 0.13), short side -0.62% (Sharpe -0.52; positive = its names lagged the market); long share -86%. Raw: long 8.17%, short -8.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -258% | 0.85% | 0.73 | 0.34 |
| mid | 215% | -0.71% | -0.49 | 0.33 |
| high | 143% | -0.47% | -0.37 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | -0.064% | 19.4% | 2517 |
| STRP@2013-08-01 |  | -0.051% | 15.5% | 565 |
| CD@2004-01-02 | CAR | -0.045% | 13.7% | 2517 |
| IMMU@2004-01-02 |  | -0.043% | 13.0% | 921 |
| UBNT@2011-10-14 | UI | -0.040% | 12.1% | 2307 |
| W@2014-10-02 | W | -0.039% | 11.9% | 1574 |
| DXCM@2005-04-14 | DXCM | -0.039% | 11.8% | 2516 |
| TSLA@2010-06-29 | TSLA | -0.038% | 11.6% | 2517 |
| LNG@2004-01-02 | LNG | -0.037% | 11.2% | 2517 |
| DPZ@2004-07-13 | DPZ | -0.036% | 11.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00074 | 281.1% | -0.2093% | 6.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00111 | 168.1% | -0.1872% | 5.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00123 | 151.2% | -0.1853% | 5.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00104 | 140.1% | -0.1458% | 4.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00072 | 199.7% | -0.1444% | 4.4% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00131 | 84.4% | -0.1105% | 3.4% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00124 | 85.2% | -0.1055% | 3.2% |  |
| 2020-03-17 | DBD@2004-01-02 | DBD | -0.00213 | 49.4% | -0.1051% | 3.2% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00096 | 108.0% | -0.1040% | 3.2% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00109 | 92.5% | -0.1006% | 3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | -0.43 | -0.65 |

## Trials

Trials in this window, every evaluation counted: **47,280**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
