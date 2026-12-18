# r2_ea71_runup_reversal_into_release__hiav

EA71: minus the industry-relative move over the last k sessions over its 63-session std, only in the expected window W(w) of the next release (X - w .. X + 10 until a release is known; X: the next fiscal quarter's release date a year earlier + 364 days); k = 3, W(2), regular reporters, JR weight, only where the dollar volume of t-3 .. t-1 is above its 60-session mean before; ranked.

Family EA, catalogue idea EA71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.25** |
| Sharpe, gross, unsmoothed | -0.48 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.20 / -0.53 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.26 / -0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 62% / 20% / -19% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.14 |
| IC t-stat (Newey-West, 10 lags) | 0.24 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.54 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.16 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -0.99 |
| annual return, net of 5 bps | -0.36% |
| daily turnover | 5.8% |
| cost-model cost a year | 2.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.65% / -0.09% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 31% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.25 | 0.02 |
| best-gross half-life | 20 | 0 |
| Sharpe, gross, unsmoothed | -0.48 | 0.02 |
| residual Sharpe after momentum and reversal | 0.20 | -0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.26 | 0.04 |
| rank IC x 100 | 0.02 | 0.03 |
| IC t-stat | 0.24 | 0.31 |
| P&L t-stat, gross, unsmoothed | -1.54 | 0.05 |
| Sharpe, gross, best-net half-life | 0.25 | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.40 |
| best-net half-life | 20 | 20 |
| style R² | 0.05 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.25 | **0.20** | -0.07 | 0.08 | 0.04 |
| unsmoothed (h0) | -0.48 | -0.53 | -0.02 | 0.17 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.08 | -0.01 | 0.01 | -0.01 | 0.08 | -0.11 | -0.10 | -0.04 | -0.10 | 0.08 | 0.10 | 0.03 | 0.09 | -0.03 | 0.05 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.03 | -0.48 | -8.72% | 4.63% | 36.8% |
| 2 | -0.66 | -0.19 | -3.46% | 2.34% | 18.6% |
| 5 | -0.68 | -0.16 | -2.35% | 1.67% | 13.3% |
| 10 | -0.60 | -0.08 | -1.79% | 1.40% | 11.1% |
| 20 | -0.16 | 0.25 | -0.36% | 0.73% | 5.8% |
| 40 | -0.44 | -0.10 | -0.78% | 0.40% | 3.2% |
| 60 | -0.54 | -0.22 | -0.93% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.19 | 0.15 | -0.03 | -0.04 | 0.01 | -0.02 | -0.15 | 0.04 | 0.03 | 0.05 | 0.05 | 0.02 | 0.04 | 0.12 | 0.05 | -0.02 | -0.05 | 0.07 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 0.42 | 0.22 | -0.18 | 0.58 | -0.23 | 0.22 | -0.18 |
| 2015 | -0.05 | 0.32 | -0.24 | -1.52 | -2.26 | 0.32 | -0.24 |
| 2016 | 0.09 | 0.76 | 0.21 | -0.05 | -1.11 | 0.76 | 0.21 |
| 2017 | 0.16 | -0.45 | -0.94 | 0.03 | -0.54 | -0.45 | -0.94 |
| 2018 | -0.22 | -0.76 | -1.26 | -1.08 | -1.96 | -0.76 | -1.26 |
| 2019 | -0.09 | 0.79 | 0.36 | -1.52 | -1.87 | 0.79 | 0.36 |
| 2020 | -0.08 | 0.61 | 0.17 | -0.67 | -1.46 | 0.61 | 0.17 |
| 2021 | 0.13 | 0.36 | -0.01 | 0.80 | 0.16 | 0.36 | -0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.25

- Top 1% of name-days: 62% of the gross P&L (20% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.56% against 0.56%).
- Against the market: long side 0.65% a year (Sharpe 0.35), short side -0.09% (Sharpe -0.05; positive = its names lagged the market); long share 115%. Raw: long 6.17%, short -5.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -65% | -0.36% | -0.28 | 0.22 |
| mid | -2% | -0.01% | -0.01 | 0.26 |
| high | 167% | 0.94% | 0.73 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MMSI@2004-01-02 | MMSI | -0.100% | -17.8% | 1418 |
| EGOV@2004-01-02 |  | -0.097% | -17.4% | 664 |
| OZRK@2004-01-02 | OZK | -0.096% | -17.1% | 1477 |
| FLDM@2011-02-10 | FLDM | -0.094% | -16.8% | 324 |
| AVII@2004-01-02 | SRPT | -0.093% | -16.6% | 152 |
| WLL@2004-01-02 | WLL | 0.077% | 13.7% | 862 |
| PBYI@2012-10-19 | PBYI | 0.076% | 13.6% | 839 |
| WSO@2004-01-02 | WSO | 0.076% | 13.5% | 1020 |
| SPWRA@2008-09-30 | SPWR | 0.074% | 13.3% | 586 |
| FLIR@2004-01-02 |  | 0.073% | 13.0% | 1225 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-02-02 | EGOV@2004-01-02 | EGOV | 0.10630 | -9.0% | -0.9522% | -17.0% |  |
| 2014-04-16 | ADTN@2004-01-02 | ADTN | 0.09203 | -9.0% | -0.8244% | -14.8% |  |
| 2014-07-17 | WSO@2004-01-02 | WSO | -0.15027 | -4.8% | 0.7275% | 13.0% |  |
| 2014-07-17 | SNDK@2004-01-02 | SNDK | -0.04931 | -13.6% | 0.6685% | 12.0% |  |
| 2015-11-04 | MXL@2010-03-24 | MXL | 0.01933 | 27.9% | 0.5389% | 9.6% |  |
| 2019-10-17 | AA@2016-11-01 | AA | 0.08719 | 5.9% | 0.5188% | 9.3% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00588 | -86.4% | 0.5078% | 9.1% | yes |
| 2019-08-06 | WKHS@2016-01-07 | WKHS | 0.02442 | -20.6% | -0.5018% | -9.0% |  |
| 2014-04-25 | AWAY@2011-06-29 | AWAY | -0.04968 | -9.8% | 0.4869% | 8.7% |  |
| 2014-08-07 | THOR@2004-01-02 | THOR | -0.01440 | -30.2% | 0.4346% | 7.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.48

- Top 1% of name-days: 104% of the gross P&L (18% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe -0.43 (return a year -3.35% against -4.02%).
- Against the market: long side -0.68% a year (Sharpe -0.10), short side -3.35% (Sharpe -0.65; positive = its names lagged the market); long share 17%. Raw: long 2.49%, short -6.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | -1.54% | -0.33 | 0.08 |
| mid | 41% | -1.65% | -0.34 | 0.09 |
| high | 21% | -0.83% | -0.21 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRAY@2016-03-31 | VRAY | -0.570% | 14.2% | 5 |
| TSAI@2004-01-02 | ACIW | 0.471% | -11.7% | 13 |
| STMP@2004-01-02 | STMP | -0.438% | 10.9% | 28 |
| NTNX@2016-09-30 | NTNX | -0.427% | 10.6% | 2 |
| PBYI@2012-10-19 | PBYI | -0.345% | 8.6% | 16 |
| DXC@2017-04-03 | DXC | -0.339% | 8.4% | 10 |
| EBIX@2004-01-02 | EBIX | -0.318% | 7.9% | 22 |
| ENR@2015-07-01 | ENR | 0.312% | -7.8% | 16 |
| VSAT@2004-01-02 | VSAT | 0.310% | -7.7% | 25 |
| GWRE@2012-01-25 | GWRE | -0.297% | 7.4% | 9 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.10202 | -54.0% | -5.5096% | 13.7% |  |
| 2019-03-01 | PBYI@2012-10-19 | PBYI | -0.12221 | 40.0% | -4.8868% | 12.2% |  |
| 2017-03-02 | TSAI@2004-01-02 | ACIW | 0.28845 | 15.7% | 4.5367% | -11.3% |  |
| 2019-03-01 | NTNX@2016-09-30 | NTNX | 0.12836 | -32.7% | -4.2002% | 10.5% |  |
| 2019-08-09 | DXC@2017-04-03 | DXC | 0.13093 | -30.5% | -3.9899% | 9.9% |  |
| 2017-02-10 | SWIR@2004-01-02 | SWIR | -0.11602 | 31.1% | -3.6082% | 9.0% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.05389 | 65.5% | -3.5302% | 8.8% |  |
| 2017-03-01 | PANW@2012-07-20 | PANW | 0.12085 | -24.2% | -2.9189% | 7.3% |  |
| 2019-08-09 | NKTR@2004-01-02 | NKTR | 0.08204 | -29.3% | -2.3998% | 6.0% |  |
| 2019-11-13 | ENR@2015-07-01 | ENR | 0.15383 | 15.2% | 2.3368% | -5.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | -0.10 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **68,840**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
