# r2_ea71_runup_reversal_into_release__large

EA71: minus the industry-relative move over the last k sessions over its 63-session std, only in the expected window W(w) of the next release (X - w .. X + 10 until a release is known; X: the next fiscal quarter's release date a year earlier + 364 days); k = 3, W(2), regular reporters, JR weight, more liquid half (63-session dollar volume rank through t-1); ranked.

Family EA, catalogue idea EA71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.32** |
| Sharpe, gross, unsmoothed | -0.22 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.39 / -0.27 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.33 / -0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 74% / 19% / 61% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.62 |
| IC t-stat (Newey-West, 10 lags) | -1.17 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0072 / -1.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.69 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | -0.16% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.48% / 0.16% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 36% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.45 |
| best-gross half-life | 20 | 0 |
| Sharpe, gross, unsmoothed | -0.22 | 0.45 |
| residual Sharpe after momentum and reversal | 0.39 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.48 |
| rank IC x 100 | -0.10 | 0.02 |
| IC t-stat | -1.17 | 0.20 |
| P&L t-stat, gross, unsmoothed | -0.69 | 1.40 |
| Sharpe, gross, best-net half-life | 0.32 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | 0.03 |
| best-net half-life | 20 | 20 |
| style R² | 0.15 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.32 | **0.39** | -0.16 | 0.07 | 0.14 |
| unsmoothed (h0) | -0.22 | -0.27 | -0.15 | 0.20 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.16 | -0.06 | -0.01 | 0.02 | 0.03 | -0.32 | -0.09 | -0.20 | -0.08 | 0.17 | 0.19 | 0.13 | 0.12 | -0.15 | 0.15 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.99 | -0.22 | -6.58% | 5.06% | 40.1% |
| 2 | -0.41 | 0.15 | -1.98% | 2.59% | 20.5% |
| 5 | -0.50 | 0.10 | -1.61% | 1.79% | 14.2% |
| 10 | -0.37 | 0.21 | -1.11% | 1.57% | 12.5% |
| 20 | -0.08 | 0.32 | -0.16% | 0.61% | 4.8% |
| 40 | -0.11 | 0.23 | -0.21% | 0.44% | 3.5% |
| 60 | -0.20 | 0.12 | -0.36% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | 0.17 | 0.10 | 0.01 | 0.08 | 0.05 | -0.03 | -0.02 | -0.05 | 0.11 | 0.01 | 0.00 | 0.01 | -0.06 | -0.12 | -0.09 | -0.10 | 0.05 | -0.01 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | -0.23 | -0.41 | -0.97 | 0.49 | -0.47 | -0.41 | -0.97 |
| 2015 | -0.42 | -0.51 | -0.96 | -1.93 | -2.76 | -0.51 | -0.96 |
| 2016 | 0.01 | 2.15 | 1.67 | -1.05 | -2.01 | 2.15 | 1.67 |
| 2017 | -0.03 | 0.37 | -0.10 | -0.33 | -1.58 | 0.37 | -0.10 |
| 2018 | 0.34 | 0.42 | -0.10 | 1.78 | 0.90 | 0.42 | -0.10 |
| 2019 | -0.41 | -0.20 | -0.67 | -0.49 | -1.30 | -0.20 | -0.67 |
| 2020 | 0.09 | 1.17 | 0.79 | 0.09 | -0.57 | 1.17 | 0.79 |
| 2021 | -0.28 | -0.24 | -0.59 | -0.63 | -1.71 | -0.24 | -0.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.32

- Top 1% of name-days: 74% of the gross P&L (19% of the absolute contributions); top 10 names: 61%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.66% against 0.65%).
- Against the market: long side 0.48% a year (Sharpe 0.23), short side 0.16% (Sharpe 0.07; positive = its names lagged the market); long share 76%. Raw: long 5.93%, short -5.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.03% | -0.28 | 0.00 |
| mid | -18% | -0.12% | -0.10 | 0.26 |
| high | 123% | 0.80% | 0.51 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WLL@2004-01-02 | WLL | 0.142% | 21.8% | 1331 |
| SNDK@2004-01-02 |  | 0.114% | 17.6% | 533 |
| WFR@2004-01-02 | SUNE | -0.093% | -14.4% | 354 |
| SCH@2004-01-02 | SCHW | 0.079% | 12.2% | 1940 |
| GPRO@2014-06-26 | GPRO | 0.079% | 12.2% | 231 |
| NVAX@2004-01-02 | NVAX | 0.077% | 11.9% | 424 |
| QEPw@2010-06-16 | QEP | 0.077% | 11.9% | 1312 |
| CRK@2004-01-02 | CRK | -0.074% | -11.4% | 154 |
| GDP@2004-01-02 | GDP | -0.070% | -10.9% | 152 |
| EVBG@2016-09-16 | EVBG | 0.067% | 10.3% | 610 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-05 | GPRO@2014-06-26 | GPRO | -0.04388 | -19.1% | 0.8399% | 13.0% |  |
| 2014-07-17 | SNDK@2004-01-02 | SNDK | -0.05603 | -13.6% | 0.7596% | 11.7% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | 0.00754 | -52.5% | -0.3961% | -6.1% |  |
| 2014-04-15 | CLB@2004-01-02 | CLB | -0.15445 | 2.5% | -0.3796% | -5.9% |  |
| 2014-04-17 | SNDK@2004-01-02 | SNDK | 0.03713 | 9.4% | 0.3495% | 5.4% |  |
| 2014-11-06 | GNW@2004-05-25 | GNW | -0.00841 | -38.5% | 0.3234% | 5.0% |  |
| 2014-04-22 | CNC@2004-01-02 | CNC | 0.02504 | 12.2% | 0.3060% | 4.7% |  |
| 2014-07-16 | YHOO@2004-01-02 | YHOO | -0.05820 | -5.1% | 0.2974% | 4.6% |  |
| 2019-08-01 | WLL@2004-01-02 | WLL | -0.00767 | -38.7% | 0.2968% | 4.6% |  |
| 2019-09-16 | WLL@2004-01-02 | WLL | -0.00604 | 48.9% | -0.2956% | -4.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.22

- Top 1% of name-days: 118% of the gross P&L (21% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe -0.14 (return a year -0.90% against -1.44%).
- Against the market: long side -0.75% a year (Sharpe -0.15), short side -0.69% (Sharpe -0.12; positive = its names lagged the market); long share 52%. Raw: long 2.73%, short -4.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | 0.00% | n/a | 0.00 |
| mid | 59% | -0.85% | -0.19 | 0.10 |
| high | 41% | -0.59% | -0.11 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 | STMP | -0.563% | 39.0% | 59 |
| KSS@2004-01-02 | KSS | 0.455% | -31.5% | 34 |
| DKS@2004-01-02 | DKS | -0.434% | 30.1% | 9 |
| ISIS@2004-01-02 | IONS | -0.398% | 27.6% | 81 |
| PBYI@2012-10-19 | PBYI | 0.392% | -27.2% | 28 |
| Z@2011-07-20 | Z | 0.369% | -25.6% | 76 |
| DSW@2005-06-29 | DSW | -0.365% | 25.3% | 10 |
| DLTR@2004-01-02 | DLTR | 0.309% | -21.4% | 42 |
| TGT@2004-01-02 | TGT | 0.308% | -21.3% | 44 |
| NTAP@2004-01-02 | NTAP | -0.268% | 18.5% | 56 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.06191 | 65.5% | -4.0555% | 28.1% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.05257 | 62.5% | -3.2872% | 22.8% |  |
| 2016-08-18 | NTAP@2004-01-02 | NTAP | -0.18419 | 17.4% | -3.2113% | 22.3% |  |
| 2016-08-11 | KSS@2004-01-02 | KSS | 0.16620 | 16.2% | 2.6870% | -18.6% |  |
| 2018-05-30 | DKS@2004-01-02 | DKS | -0.09988 | 25.8% | -2.5789% | 17.9% |  |
| 2016-08-10 | MYGN@2004-01-02 | MYGN | 0.07305 | -33.1% | -2.4203% | 16.8% |  |
| 2015-10-14 | CPHD@2004-01-02 | CPHD | 0.11119 | -21.6% | -2.4029% | 16.7% |  |
| 2020-05-14 | WIX@2013-11-06 | WIX | -0.16129 | 14.1% | -2.2699% | 15.7% |  |
| 2017-05-25 | BBY@2004-01-02 | BBY | -0.09613 | 21.5% | -2.0648% | 14.3% |  |
| 2020-08-11 | GEB@2004-01-02 | INO | -0.08850 | -23.0% | 2.0366% | -14.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | -0.18 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **68,658**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
