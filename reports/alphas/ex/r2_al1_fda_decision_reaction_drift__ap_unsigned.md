# r2_al1_fda_decision_reaction_drift__ap_unsigned

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; control: approvals only, x = +1 whatever the reaction, decayed over 20.

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.07** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.17 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.12 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 977% / 20% / 891% |
| rank IC (1 session ahead), mean | -0.0035 |
| IC information ratio, annualised | -0.47 |
| IC t-stat (Newey-West, 10 lags) | -1.43 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0315 / -1.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.19 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.14 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | -0.39% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / -0.62% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 9% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.39.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.07 | -0.06 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.06 | -0.12 |
| residual Sharpe after momentum and reversal | 0.17 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.12 | 0.09 |
| rank IC x 100 | -0.35 | 1.35 |
| IC t-stat | -1.43 | 3.33 |
| P&L t-stat, gross, unsmoothed | 0.19 | -0.40 |
| Sharpe, gross, best-net half-life | 0.06 | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.15 |
| best-net half-life | 60 | 5 |
| style R² | 0.09 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.07 | **0.17** | -0.16 | -0.07 | 0.02 |
| unsmoothed (h0) | 0.06 | 0.13 | -0.16 | -0.02 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.07 | -0.11 | -0.10 | 0.16 | -0.10 | -0.14 | 0.11 | -0.15 | 0.01 | 0.10 | 0.04 | 0.05 | 0.06 | -0.14 | 0.09 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 0.06 | -1.36% | 1.44% | 11.4% |
| 2 | -0.24 | 0.01 | -1.17% | 0.97% | 7.7% |
| 5 | -0.14 | 0.07 | -0.67% | 0.76% | 6.0% |
| 10 | -0.19 | 0.01 | -0.84% | 0.63% | 5.0% |
| 20 | -0.17 | -0.00 | -0.74% | 0.48% | 3.8% |
| 40 | -0.10 | 0.06 | -0.41% | 0.40% | 3.2% |
| 60 | -0.10 | 0.06 | -0.39% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.35 | -0.38 | -0.40 | -0.43 | -0.39 | -0.47 | -0.55 | -0.51 | -0.54 | -0.60 | -0.52 | -0.57 | -0.62 | -0.61 | -0.60 | -0.69 | -0.65 | -0.66 | -0.68 | -0.68 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 0.16 | -0.10 | -0.11 | -0.51 | -0.00 | -0.16 |
| 2013 | -1.08 | 0.43 | 0.17 | 0.22 | -0.18 | -0.90 | -1.09 |
| 2014 | -1.67 | -1.26 | -1.47 | -1.38 | -1.73 | 0.01 | -0.14 |
| 2015 | -0.30 | 0.74 | 0.51 | 0.78 | 0.37 | 0.70 | 0.53 |
| 2016 | 0.68 | 1.64 | 1.45 | 2.02 | 1.72 | 0.57 | 0.42 |
| 2017 | 0.07 | -0.44 | -0.66 | -0.15 | -0.53 | 0.55 | 0.37 |
| 2018 | -0.02 | 0.27 | 0.05 | -0.13 | -0.46 | 1.67 | 1.51 |
| 2019 | -0.32 | 0.43 | 0.24 | 0.83 | 0.54 | -0.21 | -0.37 |
| 2020 | -0.59 | -1.85 | -2.03 | -1.84 | -2.13 | -1.78 | -1.92 |
| 2021 | -0.41 | 0.87 | 0.69 | 0.51 | 0.21 | 0.29 | 0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.07

- Top 1% of name-days: 977% of the gross P&L (20% of the absolute contributions); top 10 names: 891%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.56% against 0.34%).
- Against the market: long side 0.41% a year (Sharpe 0.06), short side -0.06% (Sharpe -0.01; positive = its names lagged the market); long share 118%. Raw: long 7.84%, short -7.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 259% | 0.87% | 0.31 | 0.14 |
| mid | -53% | -0.18% | -0.06 | 0.17 |
| high | -106% | -0.36% | -0.09 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BMY@2004-01-02 | BMY | 0.759% | 225.7% | 2449 |
| VNDA@2006-04-12 | VNDA | 0.504% | 149.9% | 2090 |
| ABBVw@2012-12-10 | ABBV | 0.504% | 149.8% | 2035 |
| ARRY@2004-01-02 |  | 0.428% | 127.4% | 1015 |
| PFE@2004-01-02 | PFE | 0.413% | 122.8% | 2449 |
| GILD@2004-01-02 | GILD | 0.402% | 119.6% | 2449 |
| PBYI@2012-10-19 | PBYI | -0.398% | -118.3% | 1951 |
| JNJ@2004-01-02 | JNJ | 0.394% | 117.2% | 2449 |
| AVII@2004-01-02 | SRPT | -0.370% | -110.2% | 2312 |
| MRK@2004-01-02 | MRK | 0.361% | 107.5% | 2449 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.05264 | 56.9% | 2.9974% | 89.3% |  |
| 2016-08-09 | VRX@2004-01-02 | VRX | 0.07250 | 25.4% | 1.8440% | 54.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00620 | 295.4% | -1.8320% | -54.6% |  |
| 2017-09-19 | SUPN@2012-05-01 | SUPN | 0.07408 | -23.4% | -1.7308% | -51.6% |  |
| 2014-11-07 | SLXP@2004-01-02 | SLXP | 0.05091 | -34.0% | -1.7299% | -51.5% |  |
| 2016-05-11 | RMTI@2004-01-02 | RMTI | 0.08839 | 15.4% | 1.3645% | 40.6% |  |
| 2013-05-10 | WPI@2004-01-02 | ACT | 0.09814 | 12.2% | 1.1991% | 35.7% |  |
| 2020-03-16 | ESPR@2013-06-26 | ESPR | 0.05838 | -20.3% | -1.1853% | -35.3% |  |
| 2020-03-24 | PBYI@2012-10-19 | PBYI | 0.06333 | 17.3% | 1.0984% | 32.7% |  |
| 2020-03-19 | PBYI@2012-10-19 | PBYI | 0.06258 | 17.5% | 1.0982% | 32.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.06

- Top 1% of name-days: 745% of the gross P&L (23% of the absolute contributions); top 10 names: 838%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.46% against 0.31%).
- Against the market: long side -0.36% a year (Sharpe -0.05), short side 0.67% (Sharpe 0.11; positive = its names lagged the market); long share -114%. Raw: long 7.32%, short -7.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 200% | 0.62% | 0.22 | 0.13 |
| mid | -270% | -0.84% | -0.29 | 0.16 |
| high | 170% | 0.53% | 0.13 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BMY@2004-01-02 | BMY | 0.645% | 206.1% | 2344 |
| PBYI@2012-10-19 | PBYI | -0.586% | -187.4% | 1903 |
| ARRY@2004-01-02 |  | 0.574% | 183.3% | 975 |
| VNDA@2006-04-12 | VNDA | 0.504% | 161.1% | 2039 |
| VRTX@2004-01-02 | VRTX | -0.478% | -152.8% | 2344 |
| GILD@2004-01-02 | GILD | 0.447% | 142.7% | 2344 |
| ABBVw@2012-12-10 | ABBV | 0.423% | 135.3% | 1984 |
| AMGN@2004-01-02 | AMGN | 0.403% | 128.6% | 2344 |
| MRK@2004-01-02 | MRK | 0.347% | 111.0% | 2344 |
| WPI@2004-01-02 |  | 0.345% | 110.1% | 1948 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.05846 | 56.9% | 3.3292% | 106.5% |  |
| 2016-08-09 | VRX@2004-01-02 | VRX | 0.07567 | 25.4% | 1.9245% | 61.6% |  |
| 2017-09-19 | SUPN@2012-05-01 | SUPN | 0.06944 | -23.4% | -1.6223% | -51.9% |  |
| 2019-10-08 | PBYI@2012-10-19 | PBYI | 0.07294 | -21.9% | -1.6008% | -51.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00528 | 295.4% | -1.5614% | -50.0% |  |
| 2020-03-12 | PBYI@2012-10-19 | PBYI | 0.07550 | -20.3% | -1.5311% | -49.0% |  |
| 2016-05-11 | RMTI@2004-01-02 | RMTI | 0.09294 | 15.4% | 1.4347% | 45.9% |  |
| 2020-03-12 | ESPR@2013-06-26 | ESPR | 0.07383 | -18.5% | -1.3672% | -43.7% |  |
| 2014-02-07 | VNDA@2006-04-12 | VNDA | 0.16021 | 8.2% | 1.3122% | 42.0% |  |
| 2020-03-16 | ESPR@2013-06-26 | ESPR | 0.06284 | -20.3% | -1.2758% | -40.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | 0.32 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **17,530**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
