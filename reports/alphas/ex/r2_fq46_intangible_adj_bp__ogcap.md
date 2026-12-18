# r2_fq46_intangible_adj_bp__ogcap

SG&A capital yield: ind(SG&A capital / market cap), 0 where SG&A is not tagged.

Family FU-Q, catalogue idea FQ46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.22** |
| Sharpe, gross, unsmoothed | -0.22 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.04 / -0.04 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.17 / -0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -37% / 12% / 8% |
| rank IC (1 session ahead), mean | -0.0026 |
| IC information ratio, annualised | -0.65 |
| IC t-stat (Newey-West, 10 lags) | -1.98 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 35% |
| event IC (scored names only), mean / t-stat | -0.0028 / -1.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.68 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.46 |
| Sharpe, net, traded one session later | -0.45 |
| Sharpe, net of the cost model ($100M) | -0.63 |
| annual return, net of 5 bps | -1.14% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.36% / -0.98% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.22 | -0.02 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.22 | -0.02 |
| residual Sharpe after momentum and reversal | -0.04 | -0.01 |
| Sharpe, gross, returns clipped at ±30% | -0.17 | 0.03 |
| rank IC x 100 | -0.26 | -0.22 |
| IC t-stat | -1.98 | -1.36 |
| P&L t-stat, gross, unsmoothed | -0.68 | -0.06 |
| Sharpe, gross, best-net half-life | -0.23 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 | -0.18 |
| best-net half-life | 2 | 2 |
| style R² | 0.76 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.22 | **-0.04** | -0.35 | 0.03 | 0.37 |
| unsmoothed (h0) | -0.22 | -0.04 | -0.35 | 0.03 | 0.37 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.11 | -0.41 | -0.02 | 0.03 | -0.11 | -0.57 | -0.02 | -0.51 | 0.06 | 0.43 | 0.48 | 0.51 | 0.56 | -0.39 | 0.76 | -1.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.46 | -0.22 | -1.21% | 0.37% | 2.9% |
| 2 | -0.43 | -0.23 | -1.14% | 0.29% | 2.3% |
| 5 | -0.44 | -0.25 | -1.17% | 0.27% | 2.1% |
| 10 | -0.46 | -0.26 | -1.20% | 0.26% | 2.0% |
| 20 | -0.48 | -0.29 | -1.24% | 0.25% | 2.0% |
| 40 | -0.50 | -0.30 | -1.27% | 0.25% | 2.0% |
| 60 | -0.50 | -0.31 | -1.27% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.26 | -0.26 | -0.26 | -0.26 | -0.26 | -0.26 | -0.26 | -0.25 | -0.25 | -0.25 | -0.25 | -0.25 | -0.25 | -0.26 | -0.25 | -0.26 | -0.26 | -0.26 | -0.27 | -0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 1.47 | 1.02 | 1.47 | 1.02 | 1.43 | 1.05 |
| 2013 | 0.50 | 1.82 | 1.30 | 1.82 | 1.30 | 1.85 | 1.40 |
| 2014 | -0.23 | -0.30 | -0.65 | -0.30 | -0.65 | -0.21 | -0.52 |
| 2015 | -0.87 | -1.63 | -1.86 | -1.63 | -1.86 | -1.63 | -1.84 |
| 2016 | 0.65 | 2.22 | 1.99 | 2.22 | 1.99 | 2.20 | 1.99 |
| 2017 | -0.61 | -1.99 | -2.25 | -1.99 | -2.25 | -1.98 | -2.21 |
| 2018 | -0.77 | -0.91 | -1.17 | -0.91 | -1.17 | -0.91 | -1.13 |
| 2019 | -0.48 | -0.40 | -0.61 | -0.40 | -0.61 | -0.40 | -0.59 |
| 2020 | -1.06 | -1.58 | -1.75 | -1.58 | -1.75 | -1.62 | -1.78 |
| 2021 | 0.26 | 1.02 | 0.82 | 1.02 | 0.82 | 1.03 | 0.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.22

- Top 1% of name-days: -37% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe -0.17 (return a year -0.46% against -0.59%).
- Against the market: long side 0.38% a year (Sharpe 0.23), short side -0.97% (Sharpe -0.64; positive = its names lagged the market); long share -64%. Raw: long 8.26%, short -8.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -22% | 0.13% | 0.11 | 0.35 |
| mid | 69% | -0.41% | -0.36 | 0.33 |
| high | 53% | -0.31% | -0.34 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.057% | -9.6% | 2262 |
| MED@2004-01-02 | MED | 0.040% | -6.8% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.040% | 6.7% | 2517 |
| STRP@2013-08-01 |  | -0.037% | 6.2% | 565 |
| CTRN@2005-05-18 | CTRN | 0.037% | -6.2% | 2517 |
| IMMU@2004-01-02 |  | -0.036% | 6.0% | 921 |
| SKX@2004-01-02 | SKX | -0.036% | 6.0% | 2517 |
| W@2014-10-02 | W | -0.036% | 6.0% | 1574 |
| COKE@2004-01-02 | COKE | 0.036% | -6.0% | 2517 |
| ALNY@2004-05-28 | ALNY | -0.035% | 5.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00092 | 230.9% | -0.2116% | 3.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00071 | 281.1% | -0.1991% | 3.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00083 | 193.5% | -0.1608% | 2.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00081 | 172.2% | 0.1397% | -2.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00082 | 168.1% | -0.1376% | 2.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00047 | 295.4% | -0.1375% | 2.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00080 | 170.8% | 0.1360% | -2.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00099 | 134.8% | 0.1341% | -2.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00088 | 151.2% | -0.1333% | 2.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00114 | 114.4% | -0.1308% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.35 | -0.51 |

## Trials

Trials in this window, every evaluation counted: **49,394**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
