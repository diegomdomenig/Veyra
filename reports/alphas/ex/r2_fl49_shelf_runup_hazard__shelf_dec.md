# r2_fl49_shelf_runup_hazard__shelf_dec

FL49 shelf filer, freshness-weighted: minus the sum over the firm's non-automatic shelves known in the last 252 sessions of 0.5^(age / 63) (kernel cut at 252); z transform, so fresh shelves are shorted harder.

Family FL, catalogue idea FL49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.71 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.93 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -106% / 34% / -53% |
| rank IC (1 session ahead), mean | -0.0065 |
| IC information ratio, annualised | -0.84 |
| IC t-stat (Newey-West, 10 lags) | -2.71 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0022 / -0.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.06 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.47 |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | 0.04 |
| annual return, net of 5 bps | 1.78% |
| daily turnover | 3.2% |
| cost-model cost a year | 2.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.28% / 2.16% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.49 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.63 | 0.48 |
| residual Sharpe after momentum and reversal | 0.71 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.73 |
| rank IC x 100 | -0.65 | -0.02 |
| IC t-stat | -2.71 | -0.12 |
| P&L t-stat, gross, unsmoothed | 2.06 | 1.48 |
| Sharpe, gross, best-net half-life | 0.65 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 | 0.38 |
| best-net half-life | 5 | 2 |
| style R² | 0.19 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.65 | **0.71** | -0.16 | 0.03 | 0.04 |
| unsmoothed (h0) | 0.63 | 0.66 | -0.15 | 0.05 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.06 | -0.28 | 0.09 | 0.03 | -0.19 | -0.21 | -0.04 | -0.05 | 0.08 | 0.07 | 0.14 | 0.33 | 0.18 | -0.09 | 0.19 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.43 | 0.63 | 1.65% | 0.50% | 4.0% |
| 2 | 0.46 | 0.64 | 1.77% | 0.43% | 3.4% |
| 5 | 0.47 | 0.65 | 1.78% | 0.41% | 3.2% |
| 10 | 0.47 | 0.64 | 1.76% | 0.40% | 3.1% |
| 20 | 0.47 | 0.64 | 1.72% | 0.39% | 3.1% |
| 40 | 0.46 | 0.64 | 1.64% | 0.38% | 3.0% |
| 60 | 0.45 | 0.63 | 1.56% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.65 | -0.64 | -0.64 | -0.64 | -0.64 | -0.64 | -0.62 | -0.61 | -0.60 | -0.61 | -0.62 | -0.62 | -0.62 | -0.62 | -0.61 | -0.60 | -0.59 | -0.61 | -0.61 | -0.61 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.05 | 1.07 | 0.83 | 1.21 | 0.93 | 1.07 | 0.83 |
| 2013 | -0.13 | 0.44 | 0.22 | 0.45 | 0.20 | 0.44 | 0.22 |
| 2014 | -1.14 | -0.97 | -1.11 | -0.81 | -0.97 | -0.97 | -1.11 |
| 2015 | -1.10 | 1.65 | 1.47 | 1.49 | 1.27 | 1.65 | 1.47 |
| 2016 | 0.09 | 1.77 | 1.56 | 1.51 | 1.28 | 1.77 | 1.56 |
| 2017 | -0.72 | 0.39 | 0.21 | 0.46 | 0.25 | 0.39 | 0.21 |
| 2018 | -0.29 | 1.37 | 1.19 | 1.43 | 1.22 | 1.37 | 1.19 |
| 2019 | -0.39 | 0.44 | 0.28 | 0.42 | 0.25 | 0.44 | 0.28 |
| 2020 | -0.28 | -0.20 | -0.36 | -0.23 | -0.41 | -0.20 | -0.36 |
| 2021 | -1.48 | 1.33 | 1.18 | 1.22 | 1.04 | 1.33 | 1.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.65

- Top 1% of name-days: -106% of the gross P&L (34% of the absolute contributions); top 10 names: -53%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 3.09% against 2.44%).
- Against the market: long side 0.28% a year (Sharpe 0.12), short side 2.16% (Sharpe 0.46; positive = its names lagged the market); long share 11%. Raw: long 8.14%, short -5.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 1.85% | 0.57 | 0.49 |
| mid | 39% | 0.96% | 0.38 | 0.29 |
| high | -15% | -0.37% | -0.27 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.215% | -8.8% | 1909 |
| MGNX@2013-10-10 | MGNX | -0.202% | -8.3% | 1700 |
| STRP@2013-08-01 |  | -0.182% | -7.5% | 523 |
| NVAX@2004-01-02 | NVAX | -0.174% | -7.1% | 985 |
| RCAP@2013-06-05 | RCAP | 0.150% | 6.2% | 210 |
| AMC@2013-12-18 | AMC | -0.142% | -5.8% | 1449 |
| TMSTw@2014-06-19 | TMST | -0.133% | -5.4% | 1132 |
| ENPH@2012-03-30 | ENPH | -0.133% | -5.4% | 947 |
| RCPT@2013-05-09 |  | -0.131% | -5.4% | 295 |
| OMI@2004-01-02 | OMI | -0.122% | -5.0% | 2367 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00939 | 295.4% | -2.7750% | -11.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00855 | 230.9% | -1.9752% | -8.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00866 | 193.5% | -1.6752% | -6.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00799 | 151.2% | -1.2077% | -5.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00523 | 170.8% | -0.8933% | -3.7% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00904 | 84.4% | -0.7629% | -3.1% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00719 | 95.9% | -0.6897% | -2.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00719 | 95.2% | -0.6850% | -2.8% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.01084 | -62.9% | 0.6820% | 2.8% |  |
| 2019-08-05 | GLYC@2014-01-10 | GLYC | -0.00966 | -69.3% | 0.6696% | 2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.63

- Top 1% of name-days: -109% of the gross P&L (34% of the absolute contributions); top 10 names: -43%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 3.05% against 2.40%).
- Against the market: long side 0.26% a year (Sharpe 0.11), short side 2.14% (Sharpe 0.45; positive = its names lagged the market); long share 11%. Raw: long 8.13%, short -5.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 73% | 1.76% | 0.54 | 0.50 |
| mid | 44% | 1.05% | 0.41 | 0.29 |
| high | -17% | -0.41% | -0.29 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.213% | -8.9% | 1909 |
| MGNX@2013-10-10 | MGNX | -0.196% | -8.2% | 1700 |
| STRP@2013-08-01 |  | -0.179% | -7.4% | 523 |
| NVAX@2004-01-02 | NVAX | -0.171% | -7.1% | 985 |
| TMSTw@2014-06-19 | TMST | -0.158% | -6.6% | 1132 |
| RCAP@2013-06-05 | RCAP | 0.152% | 6.3% | 210 |
| AMC@2013-12-18 | AMC | -0.144% | -6.0% | 1449 |
| ESPR@2013-06-26 | ESPR | 0.133% | 5.5% | 1720 |
| FLGT@2016-09-29 | FLGT | -0.131% | -5.5% | 400 |
| RCPT@2013-05-09 |  | -0.130% | -5.4% | 295 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00956 | 295.4% | -2.8242% | -11.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00861 | 230.9% | -1.9881% | -8.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00881 | 193.5% | -1.7037% | -7.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00801 | 151.2% | -1.2111% | -5.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00511 | 170.8% | -0.8724% | -3.6% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00909 | 84.4% | -0.7666% | -3.2% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00992 | 75.0% | -0.7433% | -3.1% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.01111 | -62.9% | 0.6989% | 2.9% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00712 | 95.9% | -0.6833% | -2.9% |  |
| 2019-08-05 | GLYC@2014-01-10 | GLYC | -0.00978 | -69.3% | 0.6780% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.31 | -0.55 | -0.79 |

## Trials

Trials in this window, every evaluation counted: **50,808**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
