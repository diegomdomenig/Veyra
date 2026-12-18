# r2_ea19_streak_break__ctrl_nostreak

EA19 control: a same-sized miss / beat without a streak (misses after fewer than 4 beats, beats after fewer than 3 misses), scored BEAT x min(|SZ|, 3); held 42 sessions, against 0 for the rest of the universe.

Family EA, catalogue idea EA19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.63** |
| Sharpe, gross, unsmoothed | -0.10 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.58 / -0.15 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.65 / -0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -116% / 13% / -21% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.36 |
| IC t-stat (Newey-West, 10 lags) | -0.90 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 47% |
| event IC (scored names only), mean / t-stat | 0.0039 / 3.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.27 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | 0.34% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.65% / 0.26% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.44 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.10 | 0.02 |
| residual Sharpe after momentum and reversal | 0.58 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.51 |
| rank IC x 100 | -0.08 | 0.17 |
| IC t-stat | -0.90 | 1.59 |
| P&L t-stat, gross, unsmoothed | -0.27 | 0.07 |
| Sharpe, gross, best-net half-life | 0.63 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.28 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.63 | **0.58** | 0.14 | -0.03 | 0.20 |
| unsmoothed (h0) | -0.10 | -0.15 | 0.08 | -0.03 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.15 | -0.21 | 0.06 | 0.01 | -0.10 | 0.37 | 0.07 | 0.12 | 0.18 | -0.19 | -0.17 | 0.06 | -0.07 | 0.10 | 0.28 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.48 | -0.10 | -1.90% | 1.53% | 12.1% |
| 2 | -1.21 | -0.14 | -1.50% | 1.09% | 8.7% |
| 5 | -0.85 | 0.03 | -1.04% | 0.84% | 6.7% |
| 10 | -0.51 | 0.19 | -0.64% | 0.63% | 5.0% |
| 20 | -0.20 | 0.34 | -0.27% | 0.48% | 3.8% |
| 40 | 0.08 | 0.52 | 0.12% | 0.39% | 3.1% |
| 60 | 0.23 | 0.63 | 0.34% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.08 | -0.04 | -0.02 | -0.01 | 0.02 | 0.05 | 0.09 | 0.11 | 0.15 | 0.16 | 0.19 | 0.18 | 0.18 | 0.18 | 0.18 | 0.21 | 0.19 | 0.19 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | -1.54 | -1.98 | -1.90 | -2.79 | -1.54 | -1.98 |
| 2013 | 0.39 | 1.09 | 0.49 | 2.93 | 0.90 | 1.09 | 0.49 |
| 2014 | -0.20 | 1.58 | 1.06 | -0.17 | -2.09 | 1.58 | 1.06 |
| 2015 | 0.31 | 1.86 | 1.48 | 2.19 | 0.78 | 1.86 | 1.48 |
| 2016 | -0.48 | -1.52 | -1.91 | -1.99 | -3.80 | -1.52 | -1.91 |
| 2017 | -0.25 | 1.18 | 0.74 | 0.58 | -1.21 | 1.18 | 0.74 |
| 2018 | -0.07 | 1.13 | 0.67 | 0.36 | -1.37 | 1.13 | 0.67 |
| 2019 | -0.72 | -1.41 | -1.88 | -3.11 | -4.68 | -1.41 | -1.88 |
| 2020 | -0.53 | -0.12 | -0.47 | -3.14 | -4.13 | -0.12 | -0.47 |
| 2021 | 0.79 | 2.99 | 2.69 | 3.61 | 2.48 | 2.99 | 2.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.63

- Top 1% of name-days: -116% of the gross P&L (13% of the absolute contributions); top 10 names: -21%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 0.92% against 0.93%).
- Against the market: long side 0.65% a year (Sharpe 0.81), short side 0.26% (Sharpe 0.25; positive = its names lagged the market); long share 71%. Raw: long 8.34%, short -7.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.43% | 0.51 | 0.33 |
| mid | 34% | 0.31% | 0.33 | 0.32 |
| high | 20% | 0.19% | 0.25 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 |  | 0.058% | 6.2% | 2366 |
| SGMS@2004-01-02 | SGMS | -0.054% | -5.8% | 2408 |
| TSLA@2010-06-29 | TSLA | -0.039% | -4.2% | 2408 |
| BRLI@2004-01-02 |  | 0.037% | 4.0% | 813 |
| CVNA@2017-04-28 | CVNA | -0.036% | -3.8% | 903 |
| CRC@2014-12-01 | CRC | -0.033% | -3.6% | 943 |
| IMMU@2004-01-02 |  | -0.033% | -3.5% | 926 |
| NAV@2004-01-02 |  | -0.031% | -3.4% | 2302 |
| FTAI@2015-05-15 | FTAI | -0.030% | -3.3% | 442 |
| CWEI@2004-01-02 |  | -0.029% | -3.2% | 1231 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00173 | 199.7% | 0.3457% | 3.7% |  |
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.01589 | 17.6% | -0.2801% | -3.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00098 | 230.9% | 0.2270% | 2.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00160 | 114.4% | -0.1828% | -2.0% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.01111 | -15.2% | 0.1686% | 1.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00099 | 168.1% | -0.1658% | -1.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00120 | 120.1% | -0.1445% | -1.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00048 | 295.4% | -0.1414% | -1.5% |  |
| 2012-07-27 | OCZ@2010-04-23 | OCZ | -0.00459 | 30.1% | -0.1385% | -1.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00128 | 108.0% | -0.1380% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.10

- Top 1% of name-days: 169% of the gross P&L (13% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe -0.10 (return a year -0.12% against -0.13%).
- Against the market: long side 0.50% a year (Sharpe 0.46), short side -0.66% (Sharpe -0.69; positive = its names lagged the market); long share -317%. Raw: long 8.20%, short -8.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 339% | -0.44% | -0.60 | 0.31 |
| mid | -23% | 0.03% | 0.04 | 0.32 |
| high | -217% | 0.28% | 0.39 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.044% | -34.0% | 2176 |
| SGMS@2004-01-02 | SGMS | -0.034% | 25.7% | 2408 |
| BRLI@2004-01-02 |  | 0.033% | -25.5% | 813 |
| AVII@2004-01-02 | SRPT | 0.032% | -24.4% | 2328 |
| RH@2012-11-02 | RH | -0.031% | 23.6% | 2055 |
| TSRO@2012-06-28 |  | -0.030% | 23.3% | 1407 |
| GEF@2004-01-02 | GEF | -0.030% | 23.2% | 2408 |
| INSM@2004-01-02 | INSM | -0.029% | 22.0% | 2055 |
| IMMU@2004-01-02 |  | -0.028% | 21.4% | 926 |
| RAD@2004-01-02 | RAD | 0.026% | -19.7% | 1488 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00203 | 199.7% | 0.4056% | -31.1% |  |
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.01589 | 17.6% | -0.2801% | 21.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00197 | 96.0% | -0.1887% | 14.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00115 | 146.0% | 0.1682% | -12.9% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | -0.00330 | 43.4% | -0.1435% | 11.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00094 | 151.2% | -0.1425% | 10.9% |  |
| 2016-01-22 | GLNG@2004-01-02 | GLNG | -0.00280 | 50.7% | -0.1420% | 10.9% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00190 | 72.9% | 0.1384% | -10.6% |  |
| 2012-06-11 | CMTL@2004-01-02 | CMTL | 0.01483 | -9.3% | -0.1381% | 10.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00102 | 134.8% | 0.1370% | -10.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | -0.03 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **49,044**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
