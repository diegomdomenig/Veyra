# r2_al1_fda_decision_reaction_drift__ap_z

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, decayed over 20, z-scored (the size of the reaction sets the weight).

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.28** |
| Sharpe, gross, unsmoothed | -0.29 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.25 / -0.35 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.27 / -0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 31% / 128% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.34 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.91 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 1.16% |
| daily turnover | 4.3% |
| cost-model cost a year | 2.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.44% / 1.48% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 3% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.28 | 0.21 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.29 | -0.23 |
| residual Sharpe after momentum and reversal | 0.25 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.19 |
| rank IC x 100 | 0.18 | -0.82 |
| IC t-stat | 0.34 | -1.24 |
| P&L t-stat, gross, unsmoothed | -0.91 | -0.74 |
| Sharpe, gross, best-net half-life | 0.28 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.14 |
| best-net half-life | 40 | 40 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.28 | **0.25** | 0.09 | 0.01 | 0.00 |
| unsmoothed (h0) | -0.29 | -0.35 | 0.06 | 0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.01 | -0.07 | 0.04 | -0.00 | -0.07 | 0.05 | -0.00 | 0.00 | 0.04 | -0.00 | -0.02 | 0.04 | 0.01 | -0.01 | 0.02 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.53 | -0.29 | -2.76% | 1.15% | 9.1% |
| 2 | -0.47 | -0.28 | -2.65% | 0.95% | 7.5% |
| 5 | -0.52 | -0.36 | -3.20% | 0.82% | 6.5% |
| 10 | -0.27 | -0.14 | -1.75% | 0.71% | 5.6% |
| 20 | 0.12 | 0.24 | 0.83% | 0.60% | 4.8% |
| 40 | 0.17 | 0.28 | 1.16% | 0.54% | 4.3% |
| 60 | 0.03 | 0.14 | 0.22% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.48 | 0.36 | -0.13 | 0.47 | 0.61 | 0.59 | 0.64 | 0.19 | 0.27 | 0.41 | 0.47 | 0.68 | 0.70 | 1.30 | 1.13 | 1.01 | 1.29 | 1.33 | 0.97 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 7.31 | 0.89 | 0.78 | 1.19 | 0.96 | 0.89 | 0.78 |
| 2013 | -2.18 | -0.89 | -1.02 | -0.23 | -0.48 | -0.89 | -1.02 |
| 2014 | -4.05 | -0.93 | -1.04 | -0.80 | -1.04 | -0.93 | -1.04 |
| 2015 | 0.04 | 0.60 | 0.48 | -0.09 | -0.45 | 0.60 | 0.48 |
| 2016 | 3.81 | 1.45 | 1.34 | 2.49 | 2.31 | 1.45 | 1.34 |
| 2017 | 0.33 | 0.34 | 0.22 | -1.09 | -1.34 | 0.34 | 0.22 |
| 2018 | 1.31 | -1.34 | -1.46 | -0.72 | -1.01 | -1.34 | -1.46 |
| 2019 | -0.03 | 0.16 | 0.06 | 0.75 | 0.35 | 0.16 | 0.06 |
| 2020 | -0.20 | 1.05 | 0.94 | -0.88 | -1.08 | 1.05 | 0.94 |
| 2021 | -0.06 | 0.19 | 0.08 | -0.76 | -1.02 | 0.19 | 0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.28

- Top 1% of name-days: 70% of the gross P&L (31% of the absolute contributions); top 10 names: 128%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 1.78% against 1.93%).
- Against the market: long side 0.44% a year (Sharpe 0.05), short side 1.48% (Sharpe 0.19; positive = its names lagged the market); long share 23%. Raw: long 7.25%, short -5.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 0.90% | 0.28 | 0.13 |
| mid | 10% | 0.19% | 0.04 | 0.17 |
| high | 44% | 0.84% | 0.16 | 0.59 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EOLS@2018-02-08 | EOLS | -0.703% | -36.5% | 274 |
| VRTX@2004-01-02 | VRTX | 0.687% | 35.7% | 2255 |
| REGN@2004-01-02 | REGN | 0.683% | 35.5% | 2255 |
| SGEN@2004-01-02 | SGEN | 0.679% | 35.3% | 2255 |
| BMRN@2004-01-02 | BMRN | -0.655% | -34.0% | 2255 |
| KERX@2004-01-02 | KERX | 0.609% | 31.6% | 789 |
| EXEL@2004-01-02 | EXEL | 0.589% | 30.6% | 1604 |
| ABBVw@2012-12-10 | ABBV | 0.542% | 28.1% | 1923 |
| VNDA@2006-04-12 | VNDA | 0.495% | 25.7% | 1923 |
| VRX@2004-01-02 | BHC | -0.461% | -23.9% | 2255 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.08135 | 55.4% | 4.5033% | 23.4% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | 0.09028 | -44.4% | -4.0112% | -20.9% |  |
| 2019-03-25 | EOLS@2018-02-08 | EOLS | 0.19501 | -12.0% | -2.3310% | -12.1% |  |
| 2019-03-19 | EOLS@2018-02-08 | EOLS | 0.19224 | 11.4% | 2.1924% | 11.4% |  |
| 2019-05-16 | EOLS@2018-02-08 | EOLS | 0.12559 | -17.4% | -2.1881% | -11.4% |  |
| 2012-08-08 | HZNP@2011-07-28 | HZNP | -0.18360 | -11.0% | 2.0243% | 10.5% |  |
| 2019-06-05 | EOLS@2018-02-08 | EOLS | 0.12069 | 16.2% | 1.9557% | 10.2% |  |
| 2019-06-25 | ABBVw@2012-12-10 | ABBV | -0.12024 | -16.3% | 1.9542% | 10.2% |  |
| 2016-08-04 | EXEL@2004-01-02 | EXEL | 0.10521 | 17.9% | 1.8824% | 9.8% |  |
| 2016-03-18 | EGRX@2014-02-12 | EGRX | 0.09145 | -19.0% | -1.7342% | -9.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.29

- Top 1% of name-days: 4% of the gross P&L (39% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe -0.28 (return a year -1.43% against -1.52%).
- Against the market: long side -0.44% a year (Sharpe -0.08), short side -1.08% (Sharpe -0.20; positive = its names lagged the market); long share 29%. Raw: long 2.56%, short -4.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -30% | 0.46% | 0.16 | 0.06 |
| mid | 88% | -1.34% | -0.42 | 0.06 |
| high | 43% | -0.65% | -0.16 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDUS@2014-06-06 | RDUS | -0.540% | 35.5% | 738 |
| VRX@2004-01-02 | BHC | -0.526% | 34.6% | 880 |
| BIIB@2004-01-02 | BIIB | -0.525% | 34.5% | 880 |
| PFE@2004-01-02 | PFE | 0.447% | -29.3% | 880 |
| REGN@2004-01-02 | REGN | -0.368% | 24.2% | 880 |
| VRTX@2004-01-02 | VRTX | 0.343% | -22.5% | 880 |
| APLS@2017-11-09 | APLS | 0.343% | -22.5% | 401 |
| PBYI@2012-10-19 | PBYI | 0.312% | -20.5% | 790 |
| AMGN@2004-01-02 | AMGN | -0.304% | 20.0% | 880 |
| GBT@2015-08-12 | GBT | 0.266% | -17.5% | 667 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-07 | VRX@2004-01-02 | VRX | -0.19284 | 17.1% | -3.2994% | 21.7% |  |
| 2021-04-13 | SUPN@2012-05-01 | SUPN | 0.23361 | 11.9% | 2.7729% | -18.2% |  |
| 2016-06-28 | ICPT@2012-10-11 | ICPT | 0.17824 | 14.3% | 2.5507% | -16.8% |  |
| 2018-11-07 | JAZZ@2007-06-01 | JAZZ | 0.16647 | -14.6% | -2.4301% | 16.0% |  |
| 2020-04-17 | GILD@2004-01-02 | GILD | -0.23227 | 9.7% | -2.2608% | 14.9% |  |
| 2021-05-27 | APLS@2017-11-09 | APLS | 0.22353 | 10.1% | 2.2491% | -14.8% |  |
| 2020-08-05 | JAZZ@2007-06-01 | JAZZ | 0.19694 | 10.6% | 2.0963% | -13.8% |  |
| 2021-11-05 | MRK@2004-01-02 | MRK | -0.19722 | -9.9% | 1.9452% | -12.8% |  |
| 2018-10-30 | INSM@2004-01-02 | INSM | -0.23059 | -8.1% | 1.8611% | -12.2% |  |
| 2018-10-25 | INSM@2004-01-02 | INSM | -0.24168 | 7.6% | -1.8321% | 12.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.76 | -0.30 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **17,670**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
