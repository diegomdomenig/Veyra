# r2_ps31_ats_signed_move__odd

Trade-size split from the tick summary: g = -3 R(odd-lot volume share shock) (moves made in odd lots faded; odd lots on the tape from 2013-12-09 only).

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.03** |
| Sharpe, gross, unsmoothed | -0.38 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.18 / -0.10 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.02 / -0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1076% / 14% / -393% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.25 |
| IC t-stat (Newey-West, 10 lags) | -0.79 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.09 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.98 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.98 |
| Sharpe, net, traded one session later | -0.97 |
| Sharpe, net of the cost model ($100M) | -2.34 |
| annual return, net of 5 bps | -1.73% |
| daily turnover | 11.4% |
| cost-model cost a year | 3.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.29% / -0.34% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.03 | -0.01 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.38 | -0.27 |
| residual Sharpe after momentum and reversal | -0.18 | 0.05 |
| Sharpe, gross, returns clipped at ±30% | -0.02 | 0.00 |
| rank IC x 100 | -0.05 | -0.03 |
| IC t-stat | -0.79 | -0.45 |
| P&L t-stat, gross, unsmoothed | -1.09 | -0.82 |
| Sharpe, gross, best-net half-life | -0.03 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.98 | -0.81 |
| best-net half-life | 60 | 60 |
| style R² | 0.41 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.03 | **-0.18** | 0.23 | -0.06 | 0.37 |
| unsmoothed (h0) | -0.38 | -0.10 | 0.02 | -0.13 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.21 | 0.05 | 0.04 | 0.03 | -0.16 | 0.54 | 0.08 | 0.25 | 0.19 | -0.29 | -0.26 | -0.21 | -0.24 | 0.18 | 0.41 | -1.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.38 | -0.38 | -11.65% | 10.93% | 86.7% |
| 2 | -5.29 | -0.64 | -7.37% | 6.23% | 49.4% |
| 5 | -3.78 | -0.63 | -5.46% | 4.30% | 34.1% |
| 10 | -2.84 | -0.55 | -4.20% | 3.15% | 25.0% |
| 20 | -2.02 | -0.38 | -3.13% | 2.28% | 18.1% |
| 40 | -1.31 | -0.16 | -2.20% | 1.68% | 13.3% |
| 60 | -0.98 | -0.03 | -1.73% | 1.43% | 11.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.10 | -0.05 | -0.08 | -0.05 | -0.09 | -0.03 | -0.01 | -0.08 | 0.05 | 0.01 | 0.04 | 0.06 | 0.13 | 0.10 | 0.00 | 0.03 | -0.01 | 0.02 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | 1.21 | -0.23 | -0.85 | -7.24 | 1.21 | -0.23 |
| 2013 | 0.39 | -0.57 | -1.98 | 1.05 | -8.58 | -0.57 | -1.98 |
| 2014 | -0.03 | 1.66 | 0.44 | 1.26 | -11.19 | 1.66 | 0.44 |
| 2015 | 0.01 | 0.34 | -0.55 | 0.72 | -9.54 | 0.34 | -0.55 |
| 2016 | 0.06 | -0.78 | -1.81 | 0.36 | -10.81 | -0.78 | -1.81 |
| 2017 | -0.26 | 0.48 | -0.69 | -0.31 | -12.92 | 0.48 | -0.69 |
| 2018 | -0.30 | -0.11 | -1.19 | -2.30 | -14.04 | -0.11 | -1.19 |
| 2019 | -0.15 | -0.17 | -1.30 | -1.28 | -11.98 | -0.17 | -1.30 |
| 2020 | -0.02 | -1.00 | -1.59 | -1.37 | -7.40 | -1.00 | -1.59 |
| 2021 | -0.11 | -0.11 | -0.83 | -0.38 | -9.07 | -0.11 | -0.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.03

- Top 1% of name-days: 1076% of the gross P&L (14% of the absolute contributions); top 10 names: -393%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.04% against -0.05%).
- Against the market: long side 0.29% a year (Sharpe 0.27), short side -0.34% (Sharpe -0.34; positive = its names lagged the market); long share -526%. Raw: long 8.15%, short -8.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1326% | 0.72% | 0.69 | 0.34 |
| mid | 968% | -0.52% | -0.56 | 0.34 |
| high | 458% | -0.25% | -0.26 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FPRX@2013-09-18 | FPRX | 0.046% | -84.3% | 1011 |
| BCEI@2011-12-15 |  | 0.044% | -81.2% | 1516 |
| HRTX@2014-01-23 | HRTX | -0.043% | 79.5% | 1579 |
| KNDI@2008-03-18 | KNDI | 0.036% | -66.8% | 911 |
| PENN@2004-01-02 | PENN | 0.033% | -61.4% | 2517 |
| ADPT@2014-06-25 | ADPT | 0.033% | -61.3% | 405 |
| ENPH@2012-03-30 | ENPH | 0.033% | -60.5% | 873 |
| RDN@2004-01-02 | RDN | 0.032% | -58.7% | 2229 |
| ASPS@2009-08-10 | ASPS | -0.031% | 57.5% | 2186 |
| MNK@2013-07-01 | MNK | 0.030% | -56.0% | 1265 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-10-15 | FPRX@2013-09-18 | FPRX | 0.00553 | 65.2% | 0.3605% | -66.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00187 | 146.0% | -0.2732% | 50.4% |  |
| 2020-03-10 | TNK@2007-12-13 | TNK | 0.00570 | 35.6% | 0.2031% | -37.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00116 | 171.6% | -0.1987% | 36.7% |  |
| 2021-08-27 | MWK@2019-06-12 | ATER | -0.00411 | 47.2% | -0.1940% | 35.8% |  |
| 2013-12-27 | KNDI@2008-03-18 | KNDI | 0.00718 | 25.9% | 0.1864% | -34.4% |  |
| 2015-09-28 | HRTX@2014-01-23 | HRTX | 0.00789 | -23.5% | -0.1853% | 34.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00062 | 295.4% | -0.1833% | 33.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00148 | 109.7% | -0.1627% | 30.0% |  |
| 2014-08-08 | TKMR@2010-11-15 | TKMR | -0.00359 | 45.1% | -0.1620% | 29.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.38

- Top 1% of name-days: 113% of the gross P&L (11% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe -0.43 (return a year -0.51% against -0.47%).
- Against the market: long side -0.07% a year (Sharpe -0.10), short side -0.41% (Sharpe -0.54; positive = its names lagged the market); long share 15%. Raw: long 7.81%, short -8.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | -0.14% | -0.17 | 0.34 |
| mid | 75% | -0.35% | -0.47 | 0.34 |
| high | -3% | 0.02% | 0.03 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SEB@2004-01-02 | SEB | -0.063% | 13.3% | 445 |
| GME@2004-01-02 | GME | -0.042% | 8.7% | 2211 |
| RRGB@2004-01-02 | RRGB | 0.035% | -7.3% | 2517 |
| XONE@2013-02-07 |  | 0.029% | -6.1% | 1056 |
| CIR@2004-01-02 | CIR | -0.027% | 5.8% | 2454 |
| AIMT@2015-08-06 |  | -0.024% | 5.1% | 894 |
| RETA@2016-05-26 | RETA | 0.024% | -5.1% | 800 |
| WATT@2014-03-28 | WATT | -0.024% | 5.1% | 632 |
| CLB@2004-01-02 | CLB | 0.024% | -5.0% | 2517 |
| CHRS@2014-11-06 | CHRS | -0.024% | 5.0% | 1454 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-17 | SEB@2004-01-02 | SEB | -0.17475 | 2.5% | -0.4365% | 9.2% |  |
| 2012-01-23 | SEB@2004-01-02 | SEB | -0.19179 | 1.1% | -0.2030% | 4.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00100 | 193.5% | -0.1939% | 4.1% |  |
| 2012-01-17 | SNS@2004-01-02 | BH | 0.17055 | -1.0% | -0.1769% | 3.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00123 | 134.8% | -0.1655% | 3.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00095 | 171.6% | -0.1628% | 3.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00069 | 230.9% | 0.1595% | -3.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00105 | 146.0% | -0.1538% | 3.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00098 | 145.0% | -0.1427% | 3.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00138 | 92.7% | -0.1277% | 2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.01 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **27,288**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
