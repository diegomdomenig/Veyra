# r2_fl49_shelf_runup_hazard__open

FL49 decomposition, the open shelf alone: -Open (the firm's latest non-automatic shelf known in the last 252 sessions, no offering since), whatever the run-up; others 0.

Family FL, catalogue idea FL49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.47 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.72 / 0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -191% / 37% / -49% |
| rank IC (1 session ahead), mean | -0.0078 |
| IC information ratio, annualised | -1.01 |
| IC t-stat (Newey-West, 10 lags) | -3.26 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0204 / -5.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.42 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | -0.15 |
| annual return, net of 5 bps | 1.08% |
| daily turnover | 3.2% |
| cost-model cost a year | 2.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.06% / 1.67% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.42 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.43 | 0.38 |
| residual Sharpe after momentum and reversal | 0.47 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.66 |
| rank IC x 100 | -0.78 | -0.13 |
| IC t-stat | -3.26 | -0.95 |
| P&L t-stat, gross, unsmoothed | 1.42 | 1.25 |
| Sharpe, gross, best-net half-life | 0.48 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.30 |
| best-net half-life | 10 | 10 |
| style R² | 0.09 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.48 | **0.47** | -0.08 | 0.06 | 0.01 |
| unsmoothed (h0) | 0.43 | 0.40 | -0.07 | 0.08 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.02 | -0.19 | 0.07 | 0.03 | -0.06 | -0.11 | -0.06 | -0.03 | 0.07 | 0.04 | 0.08 | 0.24 | 0.12 | -0.08 | 0.09 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.22 | 0.43 | 0.82% | 0.54% | 4.3% |
| 2 | 0.25 | 0.44 | 0.92% | 0.45% | 3.5% |
| 5 | 0.28 | 0.46 | 1.02% | 0.42% | 3.3% |
| 10 | 0.30 | 0.48 | 1.08% | 0.40% | 3.2% |
| 20 | 0.29 | 0.47 | 1.05% | 0.38% | 3.1% |
| 40 | 0.27 | 0.45 | 0.93% | 0.37% | 2.9% |
| 60 | 0.25 | 0.43 | 0.81% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.78 | -0.76 | -0.76 | -0.76 | -0.77 | -0.76 | -0.74 | -0.72 | -0.71 | -0.71 | -0.72 | -0.72 | -0.73 | -0.73 | -0.71 | -0.71 | -0.70 | -0.73 | -0.73 | -0.71 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.97 | -0.33 | -0.58 | 0.08 | -0.23 | -0.33 | -0.58 |
| 2013 | -0.27 | -0.06 | -0.31 | 0.25 | -0.05 | -0.06 | -0.31 |
| 2014 | -1.12 | -0.81 | -0.95 | -0.58 | -0.74 | -0.81 | -0.95 |
| 2015 | -1.17 | 0.93 | 0.74 | 0.48 | 0.27 | 0.93 | 0.74 |
| 2016 | -0.02 | 1.84 | 1.64 | 1.38 | 1.14 | 1.84 | 1.64 |
| 2017 | -0.78 | 0.25 | 0.06 | 0.56 | 0.33 | 0.25 | 0.06 |
| 2018 | -0.62 | 0.32 | 0.14 | 0.06 | -0.15 | 0.32 | 0.14 |
| 2019 | -0.52 | 0.42 | 0.28 | 0.26 | 0.09 | 0.42 | 0.28 |
| 2020 | -0.75 | 0.58 | 0.40 | 0.59 | 0.37 | 0.58 | 0.40 |
| 2021 | -1.54 | 1.60 | 1.42 | 1.46 | 1.24 | 1.60 | 1.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.48

- Top 1% of name-days: -191% of the gross P&L (37% of the absolute contributions); top 10 names: -49%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 2.27% against 1.73%).
- Against the market: long side 0.06% a year (Sharpe 0.03), short side 1.67% (Sharpe 0.40; positive = its names lagged the market); long share 4%. Raw: long 7.92%, short -6.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 84% | 1.45% | 0.41 | 0.52 |
| mid | 26% | 0.45% | 0.16 | 0.28 |
| high | -9% | -0.16% | -0.14 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.245% | -14.1% | 1909 |
| STRP@2013-08-01 |  | -0.233% | -13.5% | 523 |
| ITCI@2014-01-31 | ITCI | -0.185% | -10.7% | 1553 |
| ENPH@2012-03-30 | ENPH | -0.182% | -10.5% | 947 |
| RCAP@2013-06-05 | RCAP | 0.176% | 10.2% | 210 |
| REGI@2012-01-19 | REGI | -0.167% | -9.6% | 2056 |
| SN@2011-12-14 | SN | -0.149% | -8.6% | 1074 |
| NTN@2004-01-02 | BTX | 0.135% | 7.8% | 85 |
| FNKO@2017-11-02 | FNKO | 0.134% | 7.7% | 312 |
| MRVL@2004-01-02 | MRVL | -0.133% | -7.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.01111 | 295.4% | -3.2812% | -19.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00975 | 193.5% | -1.8861% | -10.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00987 | 151.2% | -1.4931% | -8.6% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.01109 | 84.4% | -0.9353% | -5.4% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00974 | 92.5% | -0.9007% | -5.2% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.01013 | 79.9% | -0.8096% | -4.7% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | -0.01057 | -74.4% | 0.7862% | 4.5% |  |
| 2018-09-20 | CRBP@2015-04-16 | CRBP | -0.01450 | 53.6% | -0.7774% | -4.5% |  |
| 2014-11-07 | ZONA@2004-01-02 | RPRX | -0.01279 | 56.9% | -0.7276% | -4.2% |  |
| 2018-12-27 | WATT@2014-03-28 | WATT | -0.01296 | 53.7% | -0.6960% | -4.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.43

- Top 1% of name-days: -208% of the gross P&L (38% of the absolute contributions); top 10 names: -88%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 2.23% against 1.60%).
- Against the market: long side 0.01% a year (Sharpe 0.01), short side 1.59% (Sharpe 0.37; positive = its names lagged the market); long share 1%. Raw: long 7.88%, short -6.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | 1.33% | 0.37 | 0.52 |
| mid | 31% | 0.50% | 0.18 | 0.28 |
| high | -14% | -0.22% | -0.18 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.233% | -14.5% | 1909 |
| STRP@2013-08-01 |  | -0.224% | -14.0% | 523 |
| ITCI@2014-01-31 | ITCI | -0.194% | -12.1% | 1553 |
| REGI@2012-01-19 | REGI | -0.187% | -11.7% | 2056 |
| RCAP@2013-06-05 | RCAP | 0.177% | 11.1% | 210 |
| MRVL@2004-01-02 | MRVL | -0.160% | -10.0% | 2517 |
| KNDI@2008-03-18 | KNDI | -0.160% | -10.0% | 985 |
| TMSTw@2014-06-19 | TMST | -0.147% | -9.2% | 1132 |
| SN@2011-12-14 | SN | -0.146% | -9.1% | 1074 |
| ENPH@2012-03-30 | ENPH | -0.143% | -8.9% | 947 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.01140 | 295.4% | -3.3677% | -21.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00962 | 193.5% | -1.8611% | -11.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00976 | 151.2% | -1.4755% | -9.2% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.01179 | 84.4% | -0.9945% | -6.2% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.01219 | 75.0% | -0.9136% | -5.7% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00924 | 92.5% | -0.8545% | -5.3% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.01019 | 79.9% | -0.8146% | -5.1% |  |
| 2014-11-07 | ZONA@2004-01-02 | RPRX | -0.01348 | 56.9% | -0.7668% | -4.8% |  |
| 2018-09-20 | CRBP@2015-04-16 | CRBP | -0.01379 | 53.6% | -0.7397% | -4.6% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | -0.00982 | -74.4% | 0.7304% | 4.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.57 | -0.68 | -0.80 |

## Trials

Trials in this window, every evaluation counted: **49,772**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
