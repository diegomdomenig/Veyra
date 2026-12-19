# r2_ps2_rev_three_leg__cv1530_ctrl

Control: the old rev_close_vwap at 15:30, -ln(last_1530/vwap_1530) of t.

Family PS, catalogue idea PS2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.44 / 0.04 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.87 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 96% / 15% / -0% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 0.99 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 0.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.82 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.72 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.35 |
| Sharpe, net, traded one session later | -0.77 |
| Sharpe, net of the cost model ($100M) | -2.69 |
| annual return, net of 5 bps | -2.14% |
| daily turnover | 19.8% |
| cost-model cost a year | 8.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.15% / 0.45% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 0.53 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.28 | 0.13 |
| residual Sharpe after momentum and reversal | 0.44 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.52 |
| rank IC x 100 | 0.14 | 0.16 |
| IC t-stat | 0.99 | 0.90 |
| P&L t-stat, gross, unsmoothed | 0.82 | 0.41 |
| Sharpe, gross, best-net half-life | 0.20 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.72 | -0.56 |
| best-net half-life | 40 | 40 |
| style R² | 0.54 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.86 | **0.44** | -0.02 | 0.60 | 0.52 |
| unsmoothed (h0) | 0.28 | 0.04 | 0.02 | 0.20 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.26 | 0.20 | -0.14 | 0.03 | 0.30 | -0.37 | -0.50 | -0.15 | -0.29 | 0.19 | 0.27 | 0.10 | 0.16 | -0.05 | 0.54 | -1.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.13 | 0.28 | -16.33% | 16.82% | 133.5% |
| 2 | -2.46 | 0.77 | -7.72% | 9.88% | 78.4% |
| 5 | -1.35 | 0.86 | -4.22% | 6.64% | 52.7% |
| 10 | -0.90 | 0.77 | -2.71% | 4.76% | 37.8% |
| 20 | -0.74 | 0.50 | -2.19% | 3.41% | 27.1% |
| 40 | -0.72 | 0.20 | -2.14% | 2.49% | 19.8% |
| 60 | -0.73 | 0.05 | -2.23% | 2.12% | 16.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | -0.09 | -0.08 | 0.02 | -0.17 | -0.17 | 0.09 | -0.10 | -0.09 | -0.14 | -0.18 | 0.10 | 0.06 | -0.01 | -0.06 | 0.01 | -0.05 | -0.09 | -0.05 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.12 | 0.28 | -3.60 | -2.73 | -13.22 | 1.42 | 0.23 |
| 2013 | -0.59 | 0.38 | -4.24 | -1.30 | -12.66 | 0.37 | -1.12 |
| 2014 | 0.09 | -0.01 | -3.05 | 0.48 | -8.02 | -0.29 | -1.39 |
| 2015 | 0.43 | 1.99 | -0.82 | 1.03 | -6.71 | -0.34 | -1.25 |
| 2016 | 0.76 | 1.44 | -1.63 | 1.79 | -5.65 | 0.89 | -0.40 |
| 2017 | 0.48 | -0.58 | -4.34 | 0.74 | -8.55 | -0.89 | -2.08 |
| 2018 | 0.01 | 0.38 | -3.28 | 0.66 | -9.39 | -0.98 | -2.05 |
| 2019 | 0.72 | 1.36 | -1.91 | 0.74 | -7.38 | 0.47 | -0.68 |
| 2020 | 0.36 | 1.68 | 0.66 | 0.10 | -3.19 | 0.91 | 0.36 |
| 2021 | 0.22 | 0.84 | -0.90 | 0.50 | -4.12 | 0.10 | -0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.86

- Top 1% of name-days: 96% of the gross P&L (15% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 2.58% against 2.67%).
- Against the market: long side 1.56% a year (Sharpe 0.77), short side 1.12% (Sharpe 0.74; positive = its names lagged the market); long share 58%. Raw: long 9.43%, short -6.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.69% | 0.48 | 0.35 |
| mid | 48% | 1.27% | 0.94 | 0.34 |
| high | 27% | 0.71% | 0.52 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.052% | -1.9% | 1491 |
| ICPT@2012-10-11 | ICPT | 0.045% | 1.7% | 2014 |
| MBI@2004-01-02 | MBI | -0.045% | -1.7% | 2517 |
| GME@2004-01-02 | GME | 0.040% | 1.5% | 2285 |
| CVM@2004-01-02 | CVM | 0.040% | 1.5% | 469 |
| TROX@2012-06-18 | TROX | -0.039% | -1.4% | 1658 |
| INSM@2004-01-02 | INSM | 0.037% | 1.4% | 2055 |
| ALNY@2004-05-28 | ALNY | -0.035% | -1.3% | 2517 |
| SFIX@2017-11-17 | SFIX | 0.032% | 1.2% | 796 |
| STRP@2013-08-01 |  | -0.032% | -1.2% | 565 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00159 | 281.1% | 0.4465% | 1.7% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | 0.00631 | -41.2% | -0.2601% | -1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00161 | 151.2% | -0.2435% | -0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00134 | 171.6% | 0.2296% | 0.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00203 | 103.9% | 0.2111% | 0.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00172 | 119.6% | 0.2063% | 0.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00127 | 146.0% | 0.1858% | 0.7% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00263 | -64.0% | -0.1682% | -0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00119 | 140.1% | 0.1673% | 0.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00083 | 199.7% | 0.1654% | 0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.28

- Top 1% of name-days: 40% of the gross P&L (13% of the absolute contributions); top 10 names: -33%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.81% against 0.74%).
- Against the market: long side 0.30% a year (Sharpe 0.17), short side 0.45% (Sharpe 0.30; positive = its names lagged the market); long share 40%. Raw: long 8.18%, short -7.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 97% | 0.72% | 0.58 | 0.35 |
| mid | 26% | 0.19% | 0.15 | 0.34 |
| high | -22% | -0.17% | -0.15 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MBI@2004-01-02 | MBI | -0.044% | -5.9% | 2517 |
| ASPS@2009-08-10 | ASPS | -0.044% | -5.9% | 2185 |
| OMER@2009-10-08 | OMER | -0.043% | -5.8% | 1742 |
| GES@2004-01-02 | GES | 0.042% | 5.6% | 2517 |
| CWEI@2004-01-02 |  | -0.042% | -5.6% | 1336 |
| NVAX@2004-01-02 | NVAX | -0.040% | -5.4% | 985 |
| ZFGN@2014-06-19 | ZFGN | -0.040% | -5.4% | 251 |
| STRP@2013-08-01 |  | -0.039% | -5.2% | 564 |
| AVII@2004-01-02 | SRPT | 0.036% | 4.8% | 2327 |
| WRLD@2004-01-02 | WRLD | -0.034% | -4.5% | 2480 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00118 | 281.1% | 0.3313% | 4.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00127 | 230.9% | -0.2926% | -3.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00111 | 199.7% | 0.2211% | 3.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00121 | 171.6% | -0.2074% | -2.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00110 | 170.8% | -0.1876% | -2.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00121 | 151.2% | -0.1834% | -2.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00107 | 168.1% | -0.1791% | -2.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00150 | 108.0% | 0.1617% | 2.2% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00167 | 92.4% | -0.1545% | -2.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00120 | 124.5% | 0.1493% | 2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.06 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **77,506**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
