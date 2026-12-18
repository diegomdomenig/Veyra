# r2_pm59_seasonality_resid__hit_y2to4

Hit rate over years 2-4 (enow).

Family PM, catalogue idea PM59; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **-0.09** |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | -0.03 / -0.06 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.06 / -0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 442% / 11% / 55% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.06 |
| IC t-stat (Newey-West, 10 lags) | -0.08 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.15 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.65 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.50 |
| Sharpe, net, traded one session later | -0.70 |
| Sharpe, net of the cost model ($100M) | -1.02 |
| annual return, net of 5 bps | -1.79% |
| daily turnover | 5.4% |
| cost-model cost a year | 1.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.25% / -0.59% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.09 | 0.24 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | -0.11 | 0.24 |
| residual Sharpe after momentum and reversal | -0.03 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.06 | 0.32 |
| rank IC x 100 | -0.02 | 0.29 |
| IC t-stat | -0.08 | 1.28 |
| P&L t-stat, gross, unsmoothed | -0.15 | 0.39 |
| Sharpe, gross, best-net half-life | -0.31 | -0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.65 | -0.48 |
| best-net half-life | 60 | 60 |
| style R² | 0.52 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | -0.09 | **-0.03** | -0.09 | -0.03 | 0.05 |
| unsmoothed (h0) | -0.11 | -0.06 | -0.07 | -0.01 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.24 | 0.10 | 0.18 | 0.03 | 0.06 | -0.28 | -0.06 | 0.36 | -0.22 | -0.36 | -0.52 | -0.23 | -0.39 | 0.16 | 0.52 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.43 | -0.11 | -6.27% | 5.81% | 46.1% |
| 2 | -1.50 | -0.09 | -3.09% | 2.65% | 21.1% |
| 5 | -1.11 | -0.21 | -2.46% | 1.74% | 13.8% |
| 10 | -1.02 | -0.37 | -2.42% | 1.30% | 10.3% |
| 20 | -0.95 | -0.46 | -2.43% | 1.00% | 7.9% |
| 40 | -0.88 | -0.50 | -2.37% | 0.78% | 6.2% |
| 60 | -0.65 | -0.31 | -1.79% | 0.68% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | 0.07 | 0.14 | 0.14 | 0.16 | 0.06 | 0.03 | 0.10 | 0.20 | 0.10 | 0.09 | -0.01 | 0.05 | 0.07 | 0.04 | 0.20 | -0.00 | 0.04 | -0.09 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.14 | -0.65 | -1.88 | -0.44 | -3.41 | -0.78 | -1.04 |
| 2023 | 0.11 | 0.71 | -1.02 | 0.31 | -3.52 | 0.57 | 0.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe -0.09

- Top 1% of name-days: 442% of the gross P&L (11% of the absolute contributions); top 10 names: 55%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.12% against -0.19%).
- Against the market: long side 0.36% a year (Sharpe 0.35), short side -0.55% (Sharpe -0.37; positive = its names lagged the market); long share -182%. Raw: long 1.27%, short -1.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -456% | 0.86% | 0.95 | 0.34 |
| mid | 220% | -0.42% | -0.43 | 0.32 |
| high | 336% | -0.64% | -0.58 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAND@2017-11-10 | BAND | -0.148% | 78.0% | 501 |
| SNTA@2007-02-06 | MDGL | -0.147% | 77.9% | 501 |
| GME@2004-01-02 | GME | -0.113% | 59.8% | 501 |
| ARVN@2018-09-27 | ARVN | 0.109% | -57.6% | 501 |
| CVNA@2017-04-28 | CVNA | 0.102% | -53.7% | 481 |
| SBNY@2004-03-23 |  | 0.094% | -49.8% | 314 |
| PRVB@2018-07-24 |  | -0.094% | 49.5% | 81 |
| NTNX@2016-09-30 | NTNX | 0.092% | -48.7% | 501 |
| AMC@2013-12-18 | AMC | 0.090% | -47.7% | 417 |
| TNDM@2013-11-14 | TNDM | -0.090% | 47.3% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00090 | 268.1% | -0.2424% | 64.4% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00079 | 259.7% | -0.2064% | 54.8% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00128 | 82.8% | 0.1057% | -28.1% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00049 | 198.9% | -0.0971% | 25.8% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00106 | 87.5% | 0.0929% | -24.7% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00066 | 135.8% | -0.0895% | 23.8% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | 0.00127 | 68.4% | 0.0867% | -23.0% |  |
| 2023-03-13 | SBNY@2004-03-23 |  | -0.00156 | -55.0% | 0.0856% | -22.7% |  |
| 2022-10-17 | NGM@2019-04-04 | NGM | 0.00119 | -70.5% | -0.0837% | 22.2% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00108 | 75.9% | -0.0818% | 21.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.11

- Top 1% of name-days: -0% of the gross P&L (11% of the absolute contributions); top 10 names: -102%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.10% against -0.20%).
- Against the market: long side 0.21% a year (Sharpe 0.22), short side -0.43% (Sharpe -0.30; positive = its names lagged the market); long share -97%. Raw: long 1.12%, short -1.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -514% | 1.05% | 1.25 | 0.34 |
| mid | 270% | -0.55% | -0.66 | 0.32 |
| high | 344% | -0.70% | -0.70 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.147% | -71.8% | 481 |
| BAND@2017-11-10 | BAND | -0.125% | 61.2% | 501 |
| SNTA@2007-02-06 | MDGL | -0.121% | 59.2% | 501 |
| FTCH@2018-09-21 | FTCH | 0.118% | -57.9% | 318 |
| SBNY@2004-03-23 |  | 0.102% | -49.9% | 314 |
| ARCT@2017-11-16 | ARCT | 0.097% | -47.5% | 501 |
| GME@2004-01-02 | GME | -0.091% | 44.6% | 501 |
| ARVN@2018-09-27 | ARVN | 0.085% | -41.6% | 501 |
| LPSN@2004-01-02 | LPSN | -0.081% | 39.7% | 314 |
| CHRS@2014-11-06 | CHRS | 0.078% | -38.2% | 375 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00057 | 268.1% | -0.1534% | 37.7% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00112 | 87.5% | 0.0983% | -24.2% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00125 | 75.9% | -0.0948% | 23.3% |  |
| 2023-03-13 | SBNY@2004-03-23 |  | -0.00166 | -55.0% | 0.0915% | -22.5% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00104 | 82.8% | 0.0857% | -21.1% |  |
| 2022-03-28 | PLT@2004-01-02 | POLY | 0.00144 | 52.6% | 0.0757% | -18.6% |  |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | 0.00114 | 66.3% | 0.0754% | -18.5% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00055 | 135.8% | -0.0746% | 18.4% |  |
| 2022-10-17 | NGM@2019-04-04 | NGM | 0.00100 | -70.5% | -0.0705% | 17.3% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | 0.00103 | 68.4% | 0.0703% | -17.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | -0.20 | -0.43 |

## Trials

Trials in this window, every evaluation counted: **3,550**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
