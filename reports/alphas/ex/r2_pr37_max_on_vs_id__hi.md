# r2_pr37_max_on_vs_id__hi

Minus (intraday spike at its peak, ln high/open ⟂ overnight MAX).

Family PX-R, catalogue idea PR37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.01 / -0.49 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.42 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -126% / 12% / -25% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 1.08 |
| IC t-stat (Newey-West, 10 lags) | 3.32 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 3.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.35 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.52 |
| Sharpe, net, traded one session later | -0.55 |
| Sharpe, net of the cost model ($100M) | -1.50 |
| annual return, net of 5 bps | -0.87% |
| daily turnover | 9.3% |
| cost-model cost a year | 2.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.34% / 0.26% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.28 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.12 | 0.15 |
| residual Sharpe after momentum and reversal | -0.01 | -0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.30 |
| rank IC x 100 | 0.27 | 0.21 |
| IC t-stat | 3.32 | 2.05 |
| P&L t-stat, gross, unsmoothed | 0.35 | 0.46 |
| Sharpe, gross, best-net half-life | 0.33 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.52 | -0.23 |
| best-net half-life | 5 | 20 |
| style R² | 0.27 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.33 | **-0.01** | 0.00 | 0.19 | 0.18 |
| unsmoothed (h0) | 0.12 | -0.49 | 0.03 | 0.31 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.03 | -0.14 | -0.07 | 0.08 | 0.06 | 0.03 | -0.40 | 0.01 | -0.15 | 0.08 | 0.14 | 0.15 | 0.13 | 0.02 | 0.27 | -1.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.44 | 0.12 | -2.76% | 2.74% | 21.7% |
| 2 | -0.70 | 0.30 | -1.24% | 1.52% | 12.1% |
| 5 | -0.52 | 0.33 | -0.87% | 1.18% | 9.3% |
| 10 | -0.55 | 0.20 | -0.90% | 0.97% | 7.7% |
| 20 | -0.70 | -0.07 | -1.15% | 0.79% | 6.2% |
| 40 | -0.85 | -0.32 | -1.42% | 0.64% | 5.1% |
| 60 | -0.90 | -0.42 | -1.54% | 0.57% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.28 | 0.31 | 0.31 | 0.34 | 0.30 | 0.28 | 0.26 | 0.23 | 0.21 | 0.20 | 0.15 | 0.14 | 0.12 | 0.13 | 0.13 | 0.12 | 0.11 | 0.06 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.32 | 0.94 | -0.26 | 0.62 | -1.86 | 0.94 | -0.26 |
| 2013 | 0.15 | -1.21 | -2.58 | -0.59 | -3.51 | -1.21 | -2.58 |
| 2014 | 0.50 | 0.56 | -0.74 | 0.41 | -1.97 | 0.56 | -0.74 |
| 2015 | 0.15 | 0.55 | -0.55 | -0.34 | -2.63 | 0.55 | -0.55 |
| 2016 | 0.75 | 1.57 | 0.55 | 1.24 | -0.86 | 1.57 | 0.55 |
| 2017 | 0.45 | -0.67 | -1.91 | -0.44 | -2.92 | -0.67 | -1.91 |
| 2018 | -0.25 | -1.40 | -2.48 | -1.72 | -3.99 | -1.40 | -2.48 |
| 2019 | 0.30 | 0.86 | -0.29 | -0.16 | -2.39 | 0.86 | -0.29 |
| 2020 | 0.13 | 0.27 | -0.16 | 0.41 | -0.35 | 0.27 | -0.16 |
| 2021 | 0.18 | 1.35 | 0.63 | 0.62 | -0.67 | 1.35 | 0.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.33

- Top 1% of name-days: -126% of the gross P&L (12% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.68% against 0.56%).
- Against the market: long side 0.34% a year (Sharpe 0.39), short side 0.26% (Sharpe 0.26; positive = its names lagged the market); long share 57%. Raw: long 8.17%, short -7.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.23% | 0.27 | 0.34 |
| mid | 85% | 0.48% | 0.53 | 0.34 |
| high | -27% | -0.15% | -0.16 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.045% | -8.0% | 2014 |
| SFIX@2017-11-17 | SFIX | -0.034% | -6.1% | 796 |
| TGTX@2013-05-30 | TGTX | -0.032% | -5.8% | 1579 |
| RCII@2004-01-02 | RCII | -0.031% | -5.6% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.031% | 5.6% | 1826 |
| TGI@2004-01-02 | TGI | 0.029% | 5.3% | 2517 |
| MGNX@2013-10-10 | MGNX | -0.029% | -5.1% | 1742 |
| PCG@2004-01-02 | PCG | -0.026% | -4.7% | 2517 |
| IMMU@2004-01-02 |  | -0.026% | -4.7% | 926 |
| ASPS@2009-08-10 | ASPS | 0.025% | 4.5% | 2223 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00084 | 281.1% | -0.2349% | -4.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00081 | 230.9% | -0.1862% | -3.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00129 | 140.1% | -0.1804% | -3.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00092 | 172.2% | -0.1590% | -2.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00084 | 151.2% | 0.1276% | 2.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00141 | 87.7% | -0.1237% | -2.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00063 | 193.5% | -0.1216% | -2.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00069 | 171.6% | 0.1189% | 2.1% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00174 | 65.2% | -0.1136% | -2.0% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.00179 | 60.8% | -0.1090% | -2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.12

- Top 1% of name-days: -486% of the gross P&L (12% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.40% against 0.23%).
- Against the market: long side 0.19% a year (Sharpe 0.18), short side 0.08% (Sharpe 0.07; positive = its names lagged the market); long share 71%. Raw: long 8.03%, short -7.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -13% | -0.03% | -0.03 | 0.34 |
| mid | 211% | 0.48% | 0.51 | 0.34 |
| high | -97% | -0.22% | -0.23 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.038% | -16.6% | 2014 |
| MGNX@2013-10-10 | MGNX | -0.034% | -14.9% | 1742 |
| SFIX@2017-11-17 | SFIX | -0.029% | -12.8% | 796 |
| CLVS@2011-11-16 | CLVS | 0.029% | 12.8% | 1913 |
| OSTK@2004-01-02 | OSTK | -0.029% | -12.6% | 2181 |
| SOLR@2008-07-24 |  | 0.028% | 12.3% | 505 |
| COLL@2015-05-07 | COLL | 0.026% | 11.6% | 1007 |
| ECPG@2004-01-02 | ECPG | 0.026% | 11.5% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.026% | 11.5% | 1826 |
| TGTX@2013-05-30 | TGTX | -0.026% | -11.2% | 1579 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00080 | 281.1% | -0.2258% | -9.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00085 | 230.9% | -0.1959% | -8.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00099 | 172.2% | -0.1706% | -7.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00120 | 140.1% | -0.1687% | -7.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00081 | 193.5% | -0.1575% | -6.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00109 | 130.4% | -0.1426% | -6.3% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00182 | 74.6% | -0.1355% | -6.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00046 | 295.4% | -0.1347% | -5.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00075 | 151.2% | 0.1131% | 5.0% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00194 | -55.0% | 0.1068% | 4.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.30 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **18,594**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
