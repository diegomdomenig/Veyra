# r2_ma4_credit_leads_equity__1530k3

Credit leads equity: stocks' within-industry exposure to the market-purged credit return (HYG - IEF) times the credit shock: 15:30 form over three sessions: today's 15:30 purged HYG move plus the two previous sessions' daily ones, orthogonal to the stock's own moves over the same span.

Family MA, catalogue idea MA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.11** |
| Sharpe, gross, unsmoothed | -0.15 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.11 / -0.12 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.12 / -0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -103% / 12% / -74% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.24 |
| IC t-stat (Newey-West, 10 lags) | -0.78 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.48 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.31 |
| Sharpe, net, traded one session later | -1.32 |
| Sharpe, net of the cost model ($100M) | -3.08 |
| annual return, net of 5 bps | -2.45% |
| daily turnover | 14.2% |
| cost-model cost a year | 5.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / -1.04% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | -0.03 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | -0.15 | -0.03 |
| residual Sharpe after momentum and reversal | 0.11 | 0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.12 | -0.00 |
| rank IC x 100 | -0.07 | -0.02 |
| IC t-stat | -0.78 | -0.18 |
| P&L t-stat, gross, unsmoothed | -0.48 | -0.10 |
| Sharpe, gross, best-net half-life | -0.22 | -0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.29 | -1.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.11 | **0.11** | -0.00 | -0.00 | 0.00 |
| unsmoothed (h0) | -0.15 | -0.12 | 0.00 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.08 | -0.10 | 0.02 | 0.08 | 0.01 | -0.04 | -0.11 | -0.08 | 0.02 | 0.06 | 0.01 | 0.09 | 0.03 | -0.05 | 0.05 | -1.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.49 | -0.15 | -7.77% | 7.29% | 57.8% |
| 2 | -3.31 | 0.11 | -5.89% | 5.83% | 46.2% |
| 5 | -2.83 | -0.15 | -4.95% | 4.44% | 35.3% |
| 10 | -2.33 | -0.14 | -4.02% | 3.53% | 28.0% |
| 20 | -1.78 | -0.25 | -3.34% | 2.63% | 20.8% |
| 40 | -1.42 | -0.20 | -2.69% | 2.07% | 16.4% |
| 60 | -1.29 | -0.22 | -2.45% | 1.79% | 14.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | 0.04 | 0.03 | 0.09 | 0.02 | 0.05 | -0.02 | -0.00 | -0.10 | -0.02 | -0.06 | -0.05 | 0.00 | -0.06 | -0.06 | -0.00 | -0.06 | 0.02 | -0.08 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.64 | -2.11 | -6.65 | -2.15 | -7.90 | -0.67 | -2.17 |
| 2013 | 0.04 | 0.79 | -4.39 | 0.31 | -6.58 | 1.01 | -1.09 |
| 2014 | -0.14 | -0.09 | -5.48 | -0.05 | -6.20 | 1.25 | -1.15 |
| 2015 | 0.12 | 0.39 | -2.02 | 0.13 | -3.32 | 0.88 | -0.02 |
| 2016 | -0.18 | 0.93 | -1.40 | -0.49 | -3.37 | -0.07 | -0.60 |
| 2017 | -0.13 | -0.93 | -4.37 | -0.41 | -4.61 | -1.71 | -3.27 |
| 2018 | 0.16 | 1.69 | -2.38 | 1.16 | -3.94 | -0.08 | -1.33 |
| 2019 | -0.11 | 0.75 | -4.35 | -0.44 | -7.42 | -0.44 | -1.85 |
| 2020 | 0.07 | -1.03 | -3.71 | -0.21 | -3.34 | -1.28 | -2.09 |
| 2021 | 0.11 | 0.45 | -3.27 | 0.41 | -3.91 | 0.09 | -0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.11

- Top 1% of name-days: -103% of the gross P&L (12% of the absolute contributions); top 10 names: -74%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.20% against 0.18%).
- Against the market: long side 0.78% a year (Sharpe 0.65), short side -0.61% (Sharpe -0.51; positive = its names lagged the market); long share 460%. Raw: long 8.67%, short -8.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -42% | -0.08% | -0.08 | 0.31 |
| mid | -119% | -0.22% | -0.25 | 0.33 |
| high | 261% | 0.48% | 0.54 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBF@2012-12-13 | PBF | 0.047% | 25.8% | 1658 |
| LPI@2011-12-15 | LPI | -0.045% | -24.5% | 1281 |
| GES@2004-01-02 | GES | -0.042% | -23.1% | 2517 |
| JBLU@2004-01-02 | JBLU | 0.040% | 21.8% | 2434 |
| RRGB@2004-01-02 | RRGB | -0.037% | -20.2% | 2517 |
| EDIT@2016-02-03 | EDIT | -0.036% | -19.4% | 900 |
| ARWR@2004-09-03 | ARWR | -0.033% | -18.1% | 1111 |
| KSS@2004-01-02 | KSS | 0.033% | 18.0% | 2517 |
| NOI@2004-01-02 | NOV | -0.032% | -17.5% | 2517 |
| BYD@2004-01-02 | BYD | -0.031% | -17.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-05-24 | PBYI@2012-10-19 | PBYI | -0.00731 | 29.7% | -0.2169% | -11.8% |  |
| 2019-01-02 | WATT@2014-03-28 | WATT | 0.01115 | 18.7% | 0.2080% | 11.3% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00219 | 88.3% | 0.1932% | 10.5% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.00275 | -69.2% | -0.1900% | -10.3% |  |
| 2015-10-08 | EXAS@2004-01-02 | EXAS | 0.00780 | -22.2% | -0.1728% | -9.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00098 | 171.6% | -0.1677% | -9.1% |  |
| 2021-12-02 | PTEN@2004-01-02 | PTEN | 0.03242 | 5.0% | 0.1635% | 8.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00120 | 134.8% | -0.1616% | -8.8% |  |
| 2021-11-05 | ARCT@2017-11-16 | ARCT | -0.00943 | -16.4% | 0.1546% | 8.4% |  |
| 2021-12-02 | LGF.B@2016-12-09 | LGF.B | -0.03941 | 3.8% | -0.1514% | -8.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.15

- Top 1% of name-days: 50% of the gross P&L (11% of the absolute contributions); top 10 names: 52%.
- Returns clipped at ±30%: gross Sharpe -0.09 (return a year -0.15% against -0.24%).
- Against the market: long side 0.66% a year (Sharpe 0.58), short side -0.89% (Sharpe -0.76; positive = its names lagged the market); long share -279%. Raw: long 8.54%, short -8.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 190% | -0.45% | -0.50 | 0.31 |
| mid | -66% | 0.16% | 0.19 | 0.33 |
| high | -24% | 0.06% | 0.07 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GES@2004-01-02 | GES | -0.038% | 16.3% | 2517 |
| PBF@2012-12-13 | PBF | 0.032% | -13.7% | 1658 |
| JBLU@2004-01-02 | JBLU | 0.032% | -13.6% | 2434 |
| LPI@2011-12-15 | LPI | -0.031% | 13.3% | 1281 |
| WLK@2004-08-11 | WLK | -0.030% | 12.7% | 2517 |
| INSM@2004-01-02 | INSM | -0.030% | 12.7% | 1737 |
| CLR@2007-05-15 | CLR | -0.029% | 12.3% | 2517 |
| PRU@2004-01-02 | PRU | -0.028% | 12.0% | 2517 |
| UNFI@2004-01-02 | UNFI | 0.028% | -11.9% | 2517 |
| GEB@2004-01-02 | INO | -0.028% | 11.8% | 987 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00141 | 134.8% | -0.1895% | 8.0% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00198 | 88.3% | 0.1745% | -7.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00109 | 146.0% | 0.1594% | -6.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00087 | 171.6% | -0.1501% | 6.4% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00160 | -84.5% | -0.1356% | 5.8% | yes |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00123 | 95.2% | 0.1174% | -5.0% |  |
| 2016-11-02 | CEMP@2012-02-03 | CEMP | 0.00190 | -60.9% | -0.1158% | 4.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00123 | 92.7% | -0.1145% | 4.9% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00124 | -86.4% | -0.1070% | 4.5% | yes |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00140 | 74.1% | -0.1034% | 4.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | -0.07 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **14,772**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
