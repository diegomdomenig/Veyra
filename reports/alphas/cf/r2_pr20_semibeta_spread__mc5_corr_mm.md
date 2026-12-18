# r2_pr20_semibeta_spread__mc5_corr_mm

As __mc_corr_mm, formed every 5 sessions (weekly) instead of 21.

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.01** |
| Sharpe, gross, unsmoothed | -0.16 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.01 / -0.16 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.09 / -0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1955% / 11% / -2056% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.11 |
| IC t-stat (Newey-West, 10 lags) | 0.17 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.26 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.44 |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -0.84 |
| annual return, net of 5 bps | -0.65% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.00% / 0.07% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.28.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.01 | -0.27 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | -0.16 | -0.31 |
| residual Sharpe after momentum and reversal | -0.01 | -0.43 |
| Sharpe, gross, returns clipped at ±30% | -0.09 | -0.35 |
| rank IC x 100 | 0.02 | -0.48 |
| IC t-stat | 0.17 | -1.73 |
| P&L t-stat, gross, unsmoothed | -0.26 | -0.51 |
| Sharpe, gross, best-net half-life | -0.01 | -0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 | -0.44 |
| best-net half-life | 10 | 20 |
| style R² | 0.23 | 0.86 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.01 | **-0.01** | -0.02 | 0.02 | 0.01 |
| unsmoothed (h0) | -0.16 | -0.16 | -0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.29 | -0.14 | -0.03 | 0.01 | 0.10 | 0.10 | -0.08 | -0.07 | -0.02 | 0.06 | -0.02 | -0.05 | 0.02 | -0.02 | -0.08 | 0.23 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.73 | -0.16 | -1.12% | 0.63% | 5.0% |
| 2 | -0.58 | -0.09 | -0.87% | 0.49% | 3.9% |
| 5 | -0.51 | -0.06 | -0.76% | 0.42% | 3.3% |
| 10 | -0.44 | -0.01 | -0.65% | 0.38% | 3.0% |
| 20 | -0.45 | -0.04 | -0.65% | 0.35% | 2.8% |
| 40 | -0.62 | -0.21 | -0.88% | 0.33% | 2.6% |
| 60 | -0.68 | -0.28 | -0.96% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.03 | 0.03 | 0.02 | 0.02 | 0.05 | 0.02 | -0.00 | 0.01 | -0.02 | -0.00 | -0.01 | -0.04 | -0.02 | -0.05 | -0.04 | -0.06 | -0.02 | -0.02 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.00 | -0.14 | -0.57 | 0.02 | -0.54 | -0.14 | -0.57 |
| 2023 | 0.04 | 0.13 | -0.31 | -0.35 | -0.94 | 0.13 | -0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.01

- Top 1% of name-days: 1955% of the gross P&L (11% of the absolute contributions); top 10 names: -2056%.
- Returns clipped at ±30%: gross Sharpe -0.09 (return a year -0.13% against -0.02%).
- Against the market: long side -0.00% a year (Sharpe -0.00), short side 0.07% (Sharpe 0.08; positive = its names lagged the market); long share -3%. Raw: long 0.83%, short -0.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -70% | 0.02% | 0.02 | 0.34 |
| mid | -2442% | 0.53% | 0.60 | 0.34 |
| high | 2612% | -0.57% | -0.68 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | 0.137% | -633.4% | 439 |
| PSAC@2020-09-02 | FFIE | 0.119% | -549.9% | 20 |
| HMST@2012-02-10 | HMST | 0.104% | -477.9% | 461 |
| SNTA@2007-02-06 | MDGL | -0.092% | 423.0% | 501 |
| OM@2020-09-15 | OM | 0.091% | -417.5% | 147 |
| CTRN@2005-05-18 | CTRN | 0.089% | -408.7% | 501 |
| APPY@2007-08-28 | RIOT | -0.087% | 400.2% | 421 |
| RNG@2013-09-27 | RNG | 0.082% | -379.1% | 501 |
| MRVI@2020-11-20 | MRVI | 0.082% | -378.0% | 501 |
| FRC@2010-12-09 |  | -0.079% | 365.4% | 333 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00068 | 268.1% | -0.1832% | 424.4% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00072 | 198.9% | 0.1425% | -330.2% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00054 | 259.7% | -0.1397% | 323.8% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00080 | 135.8% | -0.1091% | 252.9% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00090 | 109.2% | 0.0981% | -227.4% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00114 | 82.8% | 0.0944% | -218.7% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | -0.00104 | 82.0% | -0.0854% | 198.0% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00101 | 82.5% | -0.0833% | 193.1% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00079 | 97.0% | -0.0763% | 176.9% |  |
| 2023-04-17 | RXDX@2021-03-12 | RXDX | 0.00109 | 69.7% | 0.0762% | -176.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.16

- Top 1% of name-days: 305% of the gross P&L (11% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe -0.12 (return a year -0.18% against -0.24%).
- Against the market: long side 0.00% a year (Sharpe 0.00), short side -0.13% (Sharpe -0.13; positive = its names lagged the market); long share -2%. Raw: long 0.83%, short -1.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | -0.10% | -0.12 | 0.34 |
| mid | -140% | 0.34% | 0.37 | 0.34 |
| high | 196% | -0.47% | -0.58 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.136% | 56.5% | 501 |
| RETA@2016-05-26 |  | 0.125% | -52.0% | 439 |
| PRVB@2018-07-24 |  | -0.122% | 50.7% | 81 |
| PSAC@2020-09-02 | FFIE | 0.117% | -48.5% | 20 |
| FRC@2010-12-09 |  | -0.096% | 39.8% | 333 |
| APPY@2007-08-28 | RIOT | -0.093% | 38.6% | 421 |
| HMST@2012-02-10 | HMST | 0.092% | -38.3% | 461 |
| OM@2020-09-15 | OM | 0.089% | -37.0% | 147 |
| CUTR@2004-03-31 | CUTR | -0.086% | 35.9% | 461 |
| BLI@2004-01-02 | BIG | 0.084% | -35.0% | 461 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00104 | 268.1% | -0.2775% | 58.1% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00101 | 259.7% | -0.2614% | 54.7% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00059 | 198.9% | 0.1181% | -24.7% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00078 | 135.8% | -0.1057% | 22.1% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00085 | 109.2% | 0.0931% | -19.5% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | -0.00112 | 82.0% | -0.0916% | 19.2% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.00136 | 66.5% | -0.0905% | 18.9% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00104 | 82.8% | 0.0860% | -18.0% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.00099 | 79.2% | 0.0786% | -16.4% |  |
| 2023-04-17 | RXDX@2021-03-12 | RXDX | 0.00109 | 69.7% | 0.0758% | -15.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.22 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **2,962**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
