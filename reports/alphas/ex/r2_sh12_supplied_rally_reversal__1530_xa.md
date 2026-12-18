# r2_sh12_supplied_rally_reversal__1530_xa

SH12: a rise that short sellers leaned against reverses; raw = -up * A, up = max(RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (q* = logit SV/TV minus its daily median, against the stock's previous 63 sessions); 0 where RR_w <= 0; FINRA files and bars through t-1; 15:30 form, the pure interaction: raw residual (cross-sectional OLS among members, inputs winsorised) on a of d, max(z1530, 0), z1530, RR_5 / sigma and RR_21 / sigma (through t-1).

Family SH, catalogue idea SH12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.05** |
| Sharpe, gross, unsmoothed | 1.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.11 / 1.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.02 / 1.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 54% / 16% / 4% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 1.15 |
| IC t-stat (Newey-West, 10 lags) | 3.46 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 3.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.08 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | -13.99 |
| Sharpe, net, traded one session later | -1.52 |
| Sharpe, net of the cost model ($100M) | -4.10 |
| annual return, net of 5 bps | -1.88% |
| daily turnover | 14.8% |
| cost-model cost a year | 5.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.11% / 0.10% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.05 | 0.99 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.05 | 0.99 |
| residual Sharpe after momentum and reversal | 1.11 | 1.02 |
| Sharpe, gross, returns clipped at ±30% | 1.02 | 0.96 |
| rank IC x 100 | 0.16 | 0.16 |
| IC t-stat | 3.46 | 3.39 |
| P&L t-stat, gross, unsmoothed | 3.08 | 3.00 |
| Sharpe, gross, best-net half-life | 0.17 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.42 | -1.33 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.05 | **1.11** | 0.00 | -0.02 | 0.01 |
| unsmoothed (h0) | 1.05 | 1.11 | 0.00 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.09 | -0.05 | 0.06 | -0.02 | -0.05 | 0.17 | -0.03 | 0.05 | 0.03 | -0.05 | -0.02 | 0.10 | 0.05 | -0.01 | 0.10 | -1.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -13.99 | 1.05 | -17.36% | 18.42% | 146.2% |
| 2 | -7.58 | 0.48 | -8.61% | 8.91% | 70.7% |
| 5 | -5.22 | 0.20 | -5.71% | 5.67% | 45.0% |
| 10 | -3.71 | 0.20 | -4.06% | 4.03% | 32.0% |
| 20 | -2.59 | 0.19 | -2.95% | 2.91% | 23.1% |
| 40 | -1.77 | 0.17 | -2.20% | 2.17% | 17.2% |
| 60 | -1.42 | 0.17 | -1.88% | 1.86% | 14.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | -0.00 | 0.05 | -0.03 | 0.03 | 0.05 | 0.01 | 0.08 | 0.02 | -0.00 | 0.00 | -0.04 | -0.01 | -0.01 | 0.04 | 0.01 | -0.02 | 0.08 | 0.12 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 2.01 | -15.81 | 2.01 | -15.81 | -0.05 | -1.92 |
| 2013 | 0.31 | 1.11 | -16.76 | 1.11 | -16.76 | 0.36 | -1.73 |
| 2014 | 0.38 | 3.03 | -14.09 | 3.03 | -14.09 | 0.59 | -1.38 |
| 2015 | -0.28 | -0.19 | -16.02 | -0.19 | -16.02 | 1.10 | -0.63 |
| 2016 | 0.01 | 0.07 | -16.26 | 0.07 | -16.26 | -0.05 | -1.85 |
| 2017 | 0.07 | 0.74 | -16.91 | 0.74 | -16.91 | -0.30 | -2.32 |
| 2018 | 0.13 | 1.11 | -15.71 | 1.11 | -15.71 | -0.79 | -2.39 |
| 2019 | 0.29 | 0.92 | -15.38 | 0.92 | -15.38 | 0.90 | -0.61 |
| 2020 | 0.27 | 1.26 | -8.89 | 1.26 | -8.89 | -0.31 | -1.45 |
| 2021 | 0.20 | 0.80 | -11.39 | 0.80 | -11.39 | 0.44 | -0.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.05

- Top 1% of name-days: 54% of the gross P&L (16% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 1.21% against 1.31%).
- Against the market: long side 0.74% a year (Sharpe 0.70), short side 0.56% (Sharpe 0.52; positive = its names lagged the market); long share 57%. Raw: long 8.63%, short -7.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 79% | 1.03% | 1.18 | 0.32 |
| mid | 38% | 0.50% | 0.61 | 0.34 |
| high | -17% | -0.23% | -0.33 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SAVE@2011-05-26 | SAVE | -0.050% | -3.9% | 2391 |
| ASPS@2009-08-10 | ASPS | -0.042% | -3.2% | 2132 |
| UNFI@2004-01-02 | UNFI | 0.040% | 3.0% | 2517 |
| OMI@2004-01-02 | OMI | 0.039% | 3.0% | 2346 |
| STRP@2013-08-01 |  | -0.037% | -2.9% | 538 |
| OMER@2009-10-08 | OMER | 0.036% | 2.8% | 1721 |
| UIS@2004-01-02 | UIS | 0.032% | 2.5% | 2517 |
| SIG@2004-11-16 | SIG | 0.031% | 2.4% | 2517 |
| SCSS@2004-01-02 | SNBR | 0.031% | 2.4% | 2517 |
| GWRE@2012-01-25 | GWRE | -0.030% | -2.3% | 2224 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00150 | 168.1% | -0.2516% | -1.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00166 | 151.2% | -0.2506% | -1.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00175 | 134.8% | 0.2362% | 1.8% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00260 | -86.4% | 0.2246% | 1.7% | yes |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00245 | 87.7% | 0.2148% | 1.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00148 | 145.0% | 0.2138% | 1.6% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.00251 | 72.0% | 0.1809% | 1.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00191 | 92.7% | 0.1775% | 1.4% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | 0.00234 | 72.4% | 0.1693% | 1.3% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00187 | -89.9% | -0.1685% | -1.3% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.14 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **35,212**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
