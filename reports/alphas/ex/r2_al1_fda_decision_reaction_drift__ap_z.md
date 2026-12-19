# r2_al1_fda_decision_reaction_drift__ap_z

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, decayed over 20, z-scored (the size of the reaction sets the weight).

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.24** |
| Sharpe, gross, unsmoothed | -0.38 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.22 / -0.44 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.25 / -0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 81% / 31% / 153% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 0.67 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.19 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.90% |
| daily turnover | 4.5% |
| cost-model cost a year | 2.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.12% / 1.57% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 4% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.24 | 0.15 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.38 | -0.34 |
| residual Sharpe after momentum and reversal | 0.22 | 0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | 0.14 |
| rank IC x 100 | 0.36 | -0.90 |
| IC t-stat | 0.67 | -1.35 |
| P&L t-stat, gross, unsmoothed | -1.19 | -1.07 |
| Sharpe, gross, best-net half-life | 0.24 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.08 |
| best-net half-life | 40 | 40 |
| style R² | 0.02 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.24 | **0.22** | 0.08 | 0.01 | 0.00 |
| unsmoothed (h0) | -0.38 | -0.44 | 0.05 | 0.07 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.00 | -0.08 | 0.05 | -0.01 | -0.07 | 0.04 | -0.00 | -0.01 | 0.05 | -0.00 | -0.02 | 0.06 | 0.02 | -0.01 | 0.02 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.62 | -0.38 | -3.29% | 1.16% | 9.2% |
| 2 | -0.49 | -0.31 | -2.87% | 0.96% | 7.6% |
| 5 | -0.60 | -0.44 | -3.74% | 0.84% | 6.7% |
| 10 | -0.40 | -0.26 | -2.62% | 0.74% | 5.9% |
| 20 | -0.08 | 0.04 | -0.56% | 0.62% | 4.9% |
| 40 | 0.13 | 0.24 | 0.90% | 0.56% | 4.5% |
| 60 | 0.08 | 0.19 | 0.50% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.61 | 0.36 | -0.15 | 0.34 | 0.40 | 0.31 | 0.38 | 0.04 | 0.20 | 0.40 | 0.54 | 0.68 | 0.77 | 1.29 | 1.20 | 1.04 | 1.44 | 1.53 | 1.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 7.31 | 0.89 | 0.78 | 1.19 | 0.96 | 0.89 | 0.78 |
| 2013 | -1.26 | -0.84 | -0.98 | -0.19 | -0.43 | -0.84 | -0.98 |
| 2014 | -4.11 | -0.64 | -0.75 | -1.52 | -1.72 | -0.64 | -0.75 |
| 2015 | 0.31 | 0.58 | 0.46 | -0.04 | -0.33 | 0.58 | 0.46 |
| 2016 | 3.81 | 1.40 | 1.29 | 2.49 | 2.31 | 1.40 | 1.29 |
| 2017 | 0.52 | 0.07 | -0.06 | -1.44 | -1.69 | 0.07 | -0.06 |
| 2018 | 1.40 | -1.24 | -1.36 | -0.54 | -0.83 | -1.24 | -1.36 |
| 2019 | 0.43 | 0.08 | -0.03 | 1.01 | 0.61 | 0.08 | -0.03 |
| 2020 | -0.20 | 1.21 | 1.11 | -0.88 | -1.08 | 1.21 | 1.11 |
| 2021 | 0.34 | 0.03 | -0.09 | -0.94 | -1.20 | 0.03 | -0.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.24

- Top 1% of name-days: 81% of the gross P&L (31% of the absolute contributions); top 10 names: 153%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 1.73% against 1.70%).
- Against the market: long side 0.12% a year (Sharpe 0.01), short side 1.57% (Sharpe 0.20; positive = its names lagged the market); long share 7%. Raw: long 6.94%, short -5.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.61% | 0.19 | 0.13 |
| mid | 8% | 0.13% | 0.03 | 0.18 |
| high | 56% | 0.95% | 0.17 | 0.62 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EOLS@2018-02-08 | EOLS | -0.686% | -40.5% | 274 |
| VRTX@2004-01-02 | VRTX | 0.669% | 39.4% | 2338 |
| SGEN@2004-01-02 | SGEN | 0.661% | 39.0% | 2338 |
| EXEL@2004-01-02 | EXEL | 0.641% | 37.8% | 1604 |
| ABBVw@2012-12-10 | ABBV | 0.628% | 37.0% | 2006 |
| REGN@2004-01-02 | REGN | 0.603% | 35.6% | 2338 |
| KERX@2004-01-02 | KERX | 0.597% | 35.2% | 872 |
| BMRN@2004-01-02 | BMRN | -0.539% | -31.8% | 2338 |
| VNDA@2006-04-12 | VNDA | 0.484% | 28.5% | 2006 |
| VRX@2004-01-02 | BHC | -0.458% | -27.0% | 2338 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.08136 | 55.4% | 4.5042% | 26.6% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | 0.08815 | -44.4% | -3.9167% | -23.1% |  |
| 2019-03-25 | EOLS@2018-02-08 | EOLS | 0.19312 | -12.0% | -2.3084% | -13.6% |  |
| 2019-03-19 | EOLS@2018-02-08 | EOLS | 0.19017 | 11.4% | 2.1688% | 12.8% |  |
| 2019-05-16 | EOLS@2018-02-08 | EOLS | 0.12364 | -17.4% | -2.1542% | -12.7% |  |
| 2012-08-08 | HZNP@2011-07-28 | HZNP | -0.18364 | -11.0% | 2.0246% | 12.0% |  |
| 2016-08-04 | EXEL@2004-01-02 | EXEL | 0.10871 | 17.9% | 1.9449% | 11.5% |  |
| 2019-06-05 | EOLS@2018-02-08 | EOLS | 0.11887 | 16.2% | 1.9263% | 11.4% |  |
| 2019-06-25 | ABBVw@2012-12-10 | ABBV | -0.11752 | -16.3% | 1.9099% | 11.3% |  |
| 2018-03-22 | ABBVw@2012-12-10 | ABBV | 0.13889 | -12.8% | -1.7724% | -10.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.38

- Top 1% of name-days: 25% of the gross P&L (39% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe -0.36 (return a year -1.87% against -2.03%).
- Against the market: long side -0.57% a year (Sharpe -0.10), short side -1.45% (Sharpe -0.26; positive = its names lagged the market); long share 28%. Raw: long 2.82%, short -4.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -28% | 0.56% | 0.19 | 0.06 |
| mid | 81% | -1.65% | -0.50 | 0.07 |
| high | 46% | -0.94% | -0.23 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDUS@2014-06-06 | RDUS | -0.543% | 26.7% | 765 |
| BIIB@2004-01-02 | BIIB | -0.534% | 26.3% | 917 |
| VRX@2004-01-02 | BHC | -0.526% | 25.9% | 917 |
| PFE@2004-01-02 | PFE | 0.434% | -21.4% | 917 |
| REGN@2004-01-02 | REGN | -0.375% | 18.4% | 917 |
| APLS@2017-11-09 | APLS | 0.339% | -16.7% | 414 |
| PBYI@2012-10-19 | PBYI | 0.300% | -14.8% | 822 |
| VRTX@2004-01-02 | VRTX | 0.295% | -14.5% | 917 |
| AMGN@2004-01-02 | AMGN | -0.291% | 14.3% | 917 |
| GBT@2015-08-12 | GBT | 0.268% | -13.2% | 689 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-07 | VRX@2004-01-02 | VRX | -0.19284 | 17.1% | -3.2994% | 16.3% |  |
| 2016-06-28 | ICPT@2012-10-11 | ICPT | 0.17824 | 14.3% | 2.5507% | -12.6% |  |
| 2018-11-07 | JAZZ@2007-06-01 | JAZZ | 0.16647 | -14.6% | -2.4301% | 12.0% |  |
| 2020-04-17 | GILD@2004-01-02 | GILD | -0.23227 | 9.7% | -2.2608% | 11.1% |  |
| 2021-05-27 | APLS@2017-11-09 | APLS | 0.22353 | 10.1% | 2.2491% | -11.1% |  |
| 2021-04-13 | SUPN@2012-05-01 | SUPN | 0.18596 | 11.9% | 2.2073% | -10.9% |  |
| 2020-08-05 | JAZZ@2007-06-01 | JAZZ | 0.19694 | 10.6% | 2.0963% | -10.3% |  |
| 2021-11-05 | MRK@2004-01-02 | MRK | -0.19722 | -9.9% | 1.9452% | -9.6% |  |
| 2018-10-30 | INSM@2004-01-02 | INSM | -0.23059 | -8.1% | 1.8611% | -9.2% |  |
| 2018-10-25 | INSM@2004-01-02 | INSM | -0.24168 | 7.6% | -1.8321% | 9.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.82 | -0.22 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **76,092**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
