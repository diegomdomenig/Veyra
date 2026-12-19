# r2_fq88_qmj_legs__lev_xmains

Leverage (-debt / assets) at equal FQ2 and FQ86 mains, rank residual.

Family FU-Q, catalogue idea FQ88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.21** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.22 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.16 / 0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 75% / 12% / -18% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.17 |
| IC t-stat (Newey-West, 10 lags) | 0.52 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.40 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.59% / -0.12% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | -0.03 |
| best-gross half-life | 40 | 5 |
| Sharpe, gross, unsmoothed | 0.14 | -0.04 |
| residual Sharpe after momentum and reversal | 0.22 | -0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.16 | -0.14 |
| rank IC x 100 | 0.05 | -0.19 |
| IC t-stat | 0.52 | -1.54 |
| P&L t-stat, gross, unsmoothed | 0.40 | -0.13 |
| Sharpe, gross, best-net half-life | 0.21 | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | -0.21 |
| best-net half-life | 40 | 20 |
| style R² | 0.65 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.21 | **0.22** | 0.17 | -0.09 | 0.15 |
| unsmoothed (h0) | 0.14 | 0.13 | 0.19 | -0.09 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.12 | 0.30 | -0.05 | 0.05 | -0.03 | 0.34 | 0.15 | 0.34 | -0.07 | -0.27 | -0.39 | -0.43 | -0.70 | 0.20 | 0.65 | 0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.14 | -0.28% | 0.33% | 2.6% |
| 2 | -0.08 | 0.16 | -0.18% | 0.29% | 2.3% |
| 5 | -0.06 | 0.18 | -0.13% | 0.28% | 2.2% |
| 10 | -0.05 | 0.19 | -0.12% | 0.28% | 2.2% |
| 20 | -0.04 | 0.20 | -0.09% | 0.27% | 2.1% |
| 40 | -0.02 | 0.21 | -0.05% | 0.26% | 2.1% |
| 60 | -0.03 | 0.21 | -0.05% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.05 | 0.04 | 0.04 | 0.05 | 0.05 | 0.05 | 0.05 | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 | 0.05 | 0.05 | 0.06 | 0.05 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.34 | -1.94 | -2.32 | -2.35 | -2.81 | -1.94 | -2.32 |
| 2013 | -0.59 | -1.88 | -2.25 | -2.05 | -2.48 | -1.88 | -2.25 |
| 2014 | 0.18 | 1.75 | 1.47 | 2.19 | 1.88 | 1.75 | 1.47 |
| 2015 | 0.60 | 1.07 | 0.86 | 1.12 | 0.88 | 1.07 | 0.86 |
| 2016 | -0.29 | -1.29 | -1.51 | -1.37 | -1.63 | -1.29 | -1.51 |
| 2017 | 0.21 | 1.09 | 0.82 | 0.98 | 0.67 | 1.09 | 0.82 |
| 2018 | 0.79 | 2.09 | 1.82 | 1.86 | 1.57 | 2.09 | 1.82 |
| 2019 | -0.27 | -0.61 | -0.88 | -0.98 | -1.28 | -0.61 | -0.88 |
| 2020 | 0.50 | 1.30 | 1.14 | 1.23 | 1.04 | 1.30 | 1.14 |
| 2021 | -0.27 | -1.17 | -1.40 | -1.03 | -1.27 | -1.17 | -1.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.21

- Top 1% of name-days: 75% of the gross P&L (12% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.35% against 0.46%).
- Against the market: long side 0.59% a year (Sharpe 0.34), short side -0.12% (Sharpe -0.09; positive = its names lagged the market); long share 124%. Raw: long 8.45%, short -7.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 126% | 0.58% | 0.55 | 0.33 |
| mid | -42% | -0.19% | -0.15 | 0.34 |
| high | 16% | 0.07% | 0.09 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.064% | 14.0% | 565 |
| SGMS@2004-01-02 | SGMS | -0.062% | -13.5% | 2517 |
| ALNY@2004-05-28 | ALNY | 0.060% | 13.0% | 2517 |
| IMMU@2004-01-02 |  | 0.058% | 12.6% | 926 |
| PODD@2007-05-15 | PODD | -0.057% | -12.3% | 2477 |
| TSLA@2010-06-29 | TSLA | -0.050% | -10.9% | 2478 |
| UBNT@2011-10-14 | UI | -0.050% | -10.8% | 2307 |
| TWP@2004-01-02 | TREX | 0.046% | 10.0% | 2372 |
| HTI@2004-11-01 | HALO | -0.046% | -10.0% | 2468 |
| STX@2004-01-02 | STX | -0.046% | -10.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00098 | 295.4% | 0.2893% | 6.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00097 | 281.1% | 0.2721% | 5.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00171 | 151.2% | 0.2590% | 5.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00129 | 199.7% | -0.2570% | -5.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00121 | 170.8% | 0.2059% | 4.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00134 | 146.0% | -0.1963% | -4.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00096 | 193.5% | 0.1865% | 4.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00176 | 97.6% | -0.1721% | -3.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00169 | 98.0% | 0.1661% | 3.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00093 | 168.1% | 0.1564% | 3.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.14

- Top 1% of name-days: 107% of the gross P&L (12% of the absolute contributions); top 10 names: -26%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.18% against 0.30%).
- Against the market: long side 0.44% a year (Sharpe 0.25), short side -0.12% (Sharpe -0.09; positive = its names lagged the market); long share 136%. Raw: long 8.30%, short -7.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 154% | 0.47% | 0.45 | 0.32 |
| mid | -58% | -0.18% | -0.13 | 0.34 |
| high | 4% | 0.01% | 0.01 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.066% | 21.8% | 565 |
| ALNY@2004-05-28 | ALNY | 0.065% | 21.3% | 2517 |
| IMMU@2004-01-02 |  | 0.058% | 18.9% | 926 |
| SGMS@2004-01-02 | SGMS | -0.056% | -18.4% | 2495 |
| TSLA@2010-06-29 | TSLA | -0.055% | -18.0% | 2420 |
| PODD@2007-05-15 | PODD | -0.053% | -17.4% | 2414 |
| HTI@2004-11-01 | HALO | -0.052% | -16.9% | 2402 |
| UBNT@2011-10-14 | UI | -0.049% | -16.2% | 2307 |
| URI@2004-01-02 | URI | -0.047% | -15.5% | 2428 |
| PBYI@2012-10-19 | PBYI | 0.045% | 14.9% | 1951 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00097 | 295.4% | 0.2864% | 9.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00100 | 281.1% | 0.2803% | 9.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00171 | 151.2% | 0.2583% | 8.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00123 | 199.7% | -0.2452% | -8.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00111 | 170.8% | 0.1896% | 6.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00098 | 193.5% | 0.1894% | 6.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00130 | 146.0% | -0.1892% | -6.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00104 | 171.6% | -0.1784% | -5.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00173 | 98.0% | 0.1694% | 5.6% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00188 | 87.0% | 0.1634% | 5.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.15 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **87,299**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
