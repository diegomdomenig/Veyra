# r2_sh13_long_seller_selloff_rebound__large

SH13: a fall that short sellers did not join reverses; raw = dn * max(-A, 0), dn = max(-RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (as SH12); 0 where RR_w >= 0 or A >= 0; FINRA files and bars through t-1; w = 3, traded in the more liquid half only (mirror).

Family SH, catalogue idea SH13; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.30** |
| Sharpe, gross, unsmoothed | 1.30 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.03 / 1.03 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.30 / 1.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 106% / 19% / 5% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.27 |
| IC t-stat (Newey-West, 10 lags) | -0.90 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 73% |
| event IC (scored names only), mean / t-stat | 0.0016 / 1.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.70 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.32 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.03% |
| daily turnover | 8.4% |
| cost-model cost a year | 1.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.94% / 0.41% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.30 | 1.02 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.30 | 1.02 |
| residual Sharpe after momentum and reversal | 1.03 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 1.30 | 1.02 |
| rank IC x 100 | -0.11 | 0.00 |
| IC t-stat | -0.90 | 0.02 |
| P&L t-stat, gross, unsmoothed | 3.70 | 3.40 |
| Sharpe, gross, best-net half-life | 0.58 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | 0.07 |
| best-net half-life | 40 | 60 |
| style R² | 0.42 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.30 | **1.03** | 0.02 | 0.53 | 0.49 |
| unsmoothed (h0) | 1.30 | 1.03 | 0.02 | 0.53 | 0.49 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.24 | 0.02 | -0.13 | 0.08 | 0.16 | -0.39 | -0.45 | -0.15 | -0.15 | 0.17 | 0.26 | 0.21 | 0.18 | -0.10 | 0.42 | -0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.32 | 1.30 | -6.57% | 9.99% | 79.3% |
| 2 | -0.93 | 1.02 | -2.37% | 4.71% | 37.4% |
| 5 | -0.38 | 0.95 | -0.89% | 2.89% | 22.9% |
| 10 | -0.10 | 0.89 | -0.23% | 1.99% | 15.8% |
| 20 | -0.00 | 0.74 | -0.00% | 1.42% | 11.3% |
| 40 | 0.01 | 0.58 | 0.03% | 1.06% | 8.4% |
| 60 | 0.00 | 0.49 | 0.01% | 0.91% | 7.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.17 | -0.22 | -0.16 | -0.15 | -0.14 | -0.19 | -0.17 | -0.19 | -0.13 | -0.16 | -0.29 | -0.33 | -0.22 | -0.21 | -0.23 | -0.26 | -0.26 | -0.32 | -0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 2.64 | -2.02 | 2.64 | -2.02 | 2.32 | 1.61 |
| 2013 | 0.63 | 4.60 | -2.12 | 4.60 | -2.12 | 2.19 | 1.19 |
| 2014 | -0.67 | 0.65 | -4.24 | 0.65 | -4.24 | -0.38 | -1.08 |
| 2015 | 0.03 | 0.63 | -3.83 | 0.63 | -3.83 | -1.25 | -1.76 |
| 2016 | 0.36 | 1.39 | -3.18 | 1.39 | -3.18 | 1.57 | 0.85 |
| 2017 | -0.34 | 1.60 | -4.64 | 1.60 | -4.64 | 0.36 | -0.48 |
| 2018 | -0.27 | 1.55 | -3.28 | 1.55 | -3.28 | -0.22 | -0.97 |
| 2019 | -0.49 | -0.34 | -4.90 | -0.34 | -4.90 | 2.41 | 1.59 |
| 2020 | -0.43 | 1.99 | 0.19 | 1.99 | 0.19 | 0.25 | -0.05 |
| 2021 | 0.01 | 0.44 | -2.42 | 0.44 | -2.42 | 0.73 | 0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.30

- Top 1% of name-days: 106% of the gross P&L (19% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.30 (return a year 3.57% against 3.67%).
- Against the market: long side 3.08% a year (Sharpe 0.92), short side 0.59% (Sharpe 0.28; positive = its names lagged the market); long share 84%. Raw: long 10.96%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | -0.01% | -0.30 | 0.00 |
| mid | 35% | 1.30% | 0.89 | 0.34 |
| high | 65% | 2.37% | 1.09 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SLCA@2012-02-01 | SLCA | 0.077% | 2.1% | 1477 |
| INHX@2004-06-04 |  | 0.076% | 2.1% | 28 |
| TRGP@2010-12-07 | TRGP | 0.075% | 2.0% | 1912 |
| VRX@2004-01-02 | BHC | 0.073% | 2.0% | 2517 |
| IMMU@2004-01-02 |  | 0.064% | 1.7% | 745 |
| AA@2016-11-01 | AA | -0.062% | -1.7% | 1045 |
| TCK@2006-06-29 | TECK | 0.059% | 1.6% | 2428 |
| CVEw@2009-11-17 | CVE | -0.059% | -1.6% | 2138 |
| APLS@2017-11-09 | APLS | -0.058% | -1.6% | 193 |
| HAL@2004-01-02 | HAL | -0.057% | -1.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00540 | 140.1% | 0.7563% | 2.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00729 | 99.8% | 0.7274% | 2.0% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00654 | 77.5% | 0.5072% | 1.4% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | 0.00885 | -48.0% | -0.4250% | -1.2% |  |
| 2020-03-10 | CY@2004-01-02 | CY | 0.00792 | 48.9% | 0.3871% | 1.1% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00482 | 73.1% | 0.3520% | 1.0% |  |
| 2015-01-16 | ASPS@2009-08-10 | ASPS | 0.00682 | 50.6% | 0.3449% | 0.9% |  |
| 2020-03-09 | CVEw@2009-11-17 | CVE | 0.00640 | -52.5% | -0.3356% | -0.9% |  |
| 2014-06-24 | VRTX@2004-01-02 | VRTX | 0.00751 | 40.4% | 0.3033% | 0.8% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | 0.00704 | 43.1% | 0.3032% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -1.23 | 0.13 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **42,758**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
