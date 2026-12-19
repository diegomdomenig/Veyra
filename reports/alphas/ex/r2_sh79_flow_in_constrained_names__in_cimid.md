# r2_sh79_flow_in_constrained_names__in_cimid

SH79: abnormal short flow says more where shorting is costly; raw = -M_w(a) * (xr(CI) + 1), a = Z_63(q*) the abnormal FINRA short ratio (SH12; files through t-1), CI = SH77's constraint index known at t (weight 0.5 in the least to 1.5 in the most constrained stock); w = 10 unless stated; -M_10(a) inside CI's middle third only (gated; doubt test).

Family SH, catalogue idea SH79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.12** |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.10 / -0.02 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.35 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 8% / 17% / -126% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.43 |
| IC t-stat (Newey-West, 10 lags) | -1.38 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0012 / -1.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.17 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.47 |
| Sharpe, net, traded one session later | -0.48 |
| Sharpe, net of the cost model ($100M) | -1.14 |
| annual return, net of 5 bps | -0.72% |
| daily turnover | 5.2% |
| cost-model cost a year | 1.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.63% / -0.43% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | 0.03 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.05 | 0.03 |
| residual Sharpe after momentum and reversal | 0.10 | -0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.17 |
| rank IC x 100 | -0.06 | -0.07 |
| IC t-stat | -1.38 | -1.66 |
| P&L t-stat, gross, unsmoothed | 0.17 | 0.08 |
| Sharpe, gross, best-net half-life | 0.12 | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 | -0.50 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.12 | **0.10** | 0.00 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.05 | -0.02 | 0.02 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.14 | -0.07 | -0.01 | 0.05 | -0.12 | 0.01 | -0.04 | -0.07 | 0.07 | 0.03 | -0.02 | 0.01 | -0.04 | -0.03 | 0.05 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.39 | 0.05 | -3.55% | 3.38% | 26.8% |
| 2 | -1.67 | -0.08 | -2.45% | 2.08% | 16.5% |
| 5 | -1.35 | -0.07 | -1.93% | 1.57% | 12.5% |
| 10 | -1.08 | -0.04 | -1.53% | 1.23% | 9.7% |
| 20 | -0.85 | -0.00 | -1.20% | 0.95% | 7.5% |
| 40 | -0.61 | 0.07 | -0.89% | 0.74% | 5.9% |
| 60 | -0.47 | 0.12 | -0.72% | 0.65% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.05 | -0.07 | -0.08 | -0.13 | -0.09 | -0.07 | -0.05 | -0.07 | -0.04 | -0.03 | -0.02 | -0.00 | -0.01 | 0.00 | 0.03 | 0.05 | 0.02 | 0.03 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 0.17 | -0.62 | -0.87 | -3.77 | 0.17 | -0.62 |
| 2013 | 0.14 | -1.25 | -2.20 | 0.27 | -2.64 | -1.25 | -2.20 |
| 2014 | 0.25 | -0.46 | -0.81 | 1.57 | -1.17 | -0.46 | -0.81 |
| 2015 | 0.11 | 0.65 | -0.10 | 0.99 | -1.62 | 0.65 | -0.10 |
| 2016 | -0.25 | 0.07 | -0.62 | -0.10 | -2.50 | 0.07 | -0.62 |
| 2017 | -0.07 | 0.78 | 0.02 | 0.66 | -2.02 | 0.78 | 0.02 |
| 2018 | -0.26 | 0.56 | -0.10 | 0.21 | -2.38 | 0.56 | -0.10 |
| 2019 | -0.31 | 1.17 | 0.49 | -0.60 | -2.92 | 1.17 | 0.49 |
| 2020 | -0.07 | 0.14 | -0.35 | -0.93 | -2.71 | 0.14 | -0.35 |
| 2021 | -0.04 | -0.21 | -0.83 | -0.10 | -2.27 | -0.21 | -0.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.12

- Top 1% of name-days: 8% of the gross P&L (17% of the absolute contributions); top 10 names: -126%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.46% against 0.18%).
- Against the market: long side 0.63% a year (Sharpe 0.61), short side -0.43% (Sharpe -0.34; positive = its names lagged the market); long share 320%. Raw: long 8.49%, short -8.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | 0.13% | 0.14 | 0.34 |
| mid | -100% | -0.18% | -0.16 | 0.34 |
| high | 128% | 0.24% | 0.32 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.244% | -133.2% | 2014 |
| APA@2004-01-02 | APA | -0.054% | -29.3% | 2496 |
| TUP@2004-01-02 | TUP | 0.045% | 24.5% | 2053 |
| CUTR@2004-03-31 | CUTR | -0.045% | -24.4% | 1000 |
| CLR@2007-05-15 | CLR | -0.043% | -23.4% | 2517 |
| TROX@2012-06-18 | TROX | -0.042% | -23.0% | 1380 |
| BRY@2018-07-26 | BRY | 0.040% | 21.7% | 41 |
| OSK@2004-01-02 | OSK | 0.039% | 21.5% | 2517 |
| DERM@2014-10-03 |  | 0.037% | 19.9% | 755 |
| CENX@2004-01-02 | CENX | 0.035% | 19.3% | 1972 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00746 | 281.1% | -2.0973% | -114.6% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | -0.00726 | 61.6% | -0.4470% | -24.4% |  |
| 2017-10-18 | SPPI@2004-01-02 | SPPI | -0.00902 | 36.0% | -0.3251% | -17.8% |  |
| 2021-02-08 | CLNE@2007-05-25 | CLNE | 0.00769 | 37.8% | 0.2904% | 15.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00198 | 121.7% | -0.2404% | -13.1% |  |
| 2014-01-14 | ICPT@2012-10-11 | ICPT | -0.00710 | -30.0% | 0.2130% | 11.6% |  |
| 2016-11-03 | ERII@2008-07-02 | ERII | -0.00908 | -22.6% | 0.2047% | 11.2% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00200 | 84.4% | 0.1683% | 9.2% |  |
| 2021-02-03 | CLNE@2007-05-25 | CLNE | 0.00745 | 22.5% | 0.1679% | 9.2% |  |
| 2013-03-04 | FOE@2004-01-02 | FOE | -0.00537 | 30.8% | -0.1652% | -9.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.05

- Top 1% of name-days: -139% of the gross P&L (11% of the absolute contributions); top 10 names: -452%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.27% against 0.08%).
- Against the market: long side 0.64% a year (Sharpe 0.52), short side -0.56% (Sharpe -0.45; positive = its names lagged the market); long share 849%. Raw: long 8.51%, short -8.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -529% | -0.42% | -0.38 | 0.35 |
| mid | -44% | -0.03% | -0.04 | 0.34 |
| high | 673% | 0.54% | 0.67 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.074% | -93.0% | 1122 |
| FLR@2004-01-02 | FLR | -0.063% | -79.6% | 1192 |
| CHGO@2004-01-02 | BJRI | -0.062% | -78.5% | 1162 |
| ICPT@2012-10-11 | ICPT | -0.058% | -73.6% | 10 |
| APA@2004-01-02 | APA | -0.052% | -64.9% | 1565 |
| INSM@2004-01-02 | INSM | -0.050% | -62.3% | 917 |
| EVR@2006-08-11 | EVR | 0.049% | 61.5% | 1442 |
| TCBI@2004-01-02 | TCBI | -0.048% | -61.0% | 1553 |
| YELL@2004-01-02 | YRCW | -0.047% | -59.4% | 525 |
| NFX@2004-01-02 |  | 0.047% | 58.7% | 1154 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00328 | 230.9% | -0.7579% | -95.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00409 | 146.0% | -0.5965% | -75.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00191 | 281.1% | -0.5376% | -67.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00327 | 119.6% | -0.3907% | -49.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00338 | 112.2% | -0.3791% | -47.8% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00348 | 101.1% | 0.3518% | 44.3% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.00392 | 61.9% | 0.2426% | 30.6% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00242 | -89.9% | -0.2179% | -27.5% | yes |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00343 | -61.9% | -0.2127% | -26.8% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | 0.00319 | 59.8% | 0.1909% | 24.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | -0.08 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **81,909**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
