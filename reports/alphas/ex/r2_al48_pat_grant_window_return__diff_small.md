# r2_al48_pat_grant_window_return__diff_small

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; grant weeks against non-grant Tuesdays over 26 weeks; E_pat names in the lower half of the universe by dollar volume only.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.15** |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.16 / 0.16 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.06 / 0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 131% / 11% / 120% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.25 |
| IC t-stat (Newey-West, 10 lags) | -0.83 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 9% |
| event IC (scored names only), mean / t-stat | -0.0010 / -0.87 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.50 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.27 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | -0.61% |
| daily turnover | 3.8% |
| cost-model cost a year | 2.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.69% / -1.56% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 14% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.16 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.15 | 0.16 |
| residual Sharpe after momentum and reversal | 0.16 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.06 | 0.07 |
| rank IC x 100 | -0.09 | -0.09 |
| IC t-stat | -0.83 | -0.79 |
| P&L t-stat, gross, unsmoothed | 0.50 | 0.50 |
| Sharpe, gross, best-net half-life | 0.04 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.15 |
| best-net half-life | 20 | 20 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.15 | **0.16** | -0.04 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.15 | 0.16 | -0.04 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.04 | -0.05 | -0.00 | 0.04 | -0.04 | -0.06 | 0.01 | -0.04 | -0.02 | 0.05 | 0.05 | 0.03 | 0.02 | -0.03 | 0.01 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 0.15 | -0.83% | 1.06% | 8.4% |
| 2 | -0.28 | 0.04 | -0.86% | 0.74% | 5.9% |
| 5 | -0.30 | -0.02 | -0.91% | 0.61% | 4.8% |
| 10 | -0.22 | 0.04 | -0.67% | 0.53% | 4.2% |
| 20 | -0.20 | 0.04 | -0.61% | 0.48% | 3.8% |
| 40 | -0.23 | -0.00 | -0.69% | 0.43% | 3.4% |
| 60 | -0.33 | -0.11 | -0.99% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.12 | -0.13 | -0.14 | -0.16 | -0.19 | -0.18 | -0.17 | -0.17 | -0.19 | -0.19 | -0.20 | -0.16 | -0.15 | -0.18 | -0.14 | -0.15 | -0.12 | -0.11 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.14 | -0.38 | -0.88 | -0.38 | -0.88 | 0.22 | -0.04 |
| 2013 | 0.05 | 0.88 | 0.36 | 0.88 | 0.36 | 1.09 | 0.83 |
| 2014 | -0.12 | 0.72 | 0.21 | 0.72 | 0.21 | 0.05 | -0.23 |
| 2015 | -0.40 | -0.98 | -1.44 | -0.98 | -1.44 | -0.69 | -0.96 |
| 2016 | 0.19 | 1.16 | 0.70 | 1.16 | 0.70 | 1.73 | 1.45 |
| 2017 | -0.10 | -1.31 | -1.71 | -1.31 | -1.71 | -1.45 | -1.66 |
| 2018 | 0.15 | 0.24 | -0.14 | 0.24 | -0.14 | -0.07 | -0.29 |
| 2019 | 0.70 | 2.28 | 1.89 | 2.28 | 1.89 | 2.23 | 2.00 |
| 2020 | -0.57 | -0.17 | -0.51 | -0.17 | -0.51 | -0.99 | -1.20 |
| 2021 | -0.70 | -0.89 | -1.32 | -0.89 | -1.32 | -1.08 | -1.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.15

- Top 1% of name-days: 131% of the gross P&L (11% of the absolute contributions); top 10 names: 120%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.17% against 0.48%).
- Against the market: long side 1.76% a year (Sharpe 0.50), short side -1.28% (Sharpe -0.36; positive = its names lagged the market); long share 367%. Raw: long 9.63%, short -9.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 149% | 0.71% | 0.27 | 0.63 |
| mid | -49% | -0.23% | -0.12 | 0.37 |
| high | -1% | -0.00% | -0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | -0.199% | -41.9% | 1782 |
| CPS@2013-10-17 | CPS | 0.189% | 39.8% | 1421 |
| ZONA@2004-01-02 | RPRX | 0.167% | 35.2% | 667 |
| MMSI@2004-01-02 | MMSI | 0.154% | 32.3% | 2473 |
| PRTA@2012-12-21 | PRTA | 0.151% | 31.8% | 1330 |
| ARM@2004-01-02 | MTOR | -0.140% | -29.4% | 2090 |
| QUAD@2010-07-06 | QUAD | 0.127% | 26.7% | 1678 |
| MCFT@2015-07-17 | MCFT | -0.121% | -25.4% | 755 |
| AMRS@2010-09-28 | AMRS | 0.120% | 25.2% | 85 |
| AFFY@2006-12-15 | AFFY | 0.119% | 25.1% | 224 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00496 | 230.9% | -1.1451% | -24.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00638 | 130.4% | 0.8325% | 17.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00489 | 168.1% | -0.8221% | -17.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00646 | 119.6% | -0.7727% | -16.3% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00942 | 76.3% | 0.7193% | 15.2% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00854 | 84.2% | 0.7189% | 15.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00420 | 170.8% | 0.7167% | 15.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00530 | 130.0% | 0.6894% | 14.5% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00793 | -85.4% | 0.6771% | 14.3% | yes |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00555 | 120.1% | 0.6663% | 14.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | -0.29 | nan |

## Trials

Trials in this window, every evaluation counted: **44,536**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
