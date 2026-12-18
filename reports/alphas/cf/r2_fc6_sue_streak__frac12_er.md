# r2_fc6_sue_streak__frac12_er

Mean of the centred ranks of the EPS and revenue 12-quarter track records (both state).

Family FU-C, catalogue idea FC6; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.22** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.22 / -0.08 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.48 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -112% / 11% / -51% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 0.90 |
| IC t-stat (Newey-West, 10 lags) | 1.18 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 1.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.08 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.03 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | -0.07% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.30% / 0.13% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.30 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.06 | 0.08 |
| residual Sharpe after momentum and reversal | 0.22 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.55 |
| rank IC x 100 | 0.31 | 0.59 |
| IC t-stat | 1.18 | 2.05 |
| P&L t-stat, gross, unsmoothed | -0.08 | 0.11 |
| Sharpe, gross, best-net half-life | 0.22 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | 0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.51 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.22 | **0.22** | -0.02 | 0.00 | 0.00 |
| unsmoothed (h0) | -0.06 | -0.08 | 0.01 | 0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.08 | 0.05 | 0.15 | 0.04 | -0.03 | -0.08 | 0.04 | 0.40 | -0.09 | -0.33 | -0.51 | 0.05 | -0.40 | 0.23 | 0.51 | 0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | -0.06 | -0.74% | 0.37% | 2.9% |
| 2 | -0.29 | -0.03 | -0.64% | 0.32% | 2.5% |
| 5 | -0.27 | -0.02 | -0.59% | 0.31% | 2.4% |
| 10 | -0.25 | 0.01 | -0.53% | 0.30% | 2.4% |
| 20 | -0.20 | 0.05 | -0.43% | 0.29% | 2.3% |
| 40 | -0.11 | 0.13 | -0.25% | 0.29% | 2.3% |
| 60 | -0.03 | 0.22 | -0.07% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.35 | 0.38 | 0.37 | 0.40 | 0.38 | 0.39 | 0.40 | 0.43 | 0.45 | 0.46 | 0.44 | 0.43 | 0.43 | 0.40 | 0.43 | 0.45 | 0.45 | 0.41 | 0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.06 | -0.11 | -0.34 | -0.33 | -0.58 | -0.11 | -0.34 |
| 2023 | 0.67 | 0.69 | 0.40 | 0.34 | -0.01 | 0.69 | 0.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.22

- Top 1% of name-days: -112% of the gross P&L (11% of the absolute contributions); top 10 names: -51%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 1.01% against 0.46%).
- Against the market: long side 0.30% a year (Sharpe 0.22), short side 0.13% (Sharpe 0.10; positive = its names lagged the market); long share 69%. Raw: long 1.22%, short -0.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 348% | 1.62% | 1.80 | 0.34 |
| mid | -164% | -0.76% | -0.75 | 0.32 |
| high | -84% | -0.39% | -0.32 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SI@2019-11-07 | SI | -0.223% | -47.9% | 314 |
| RETA@2016-05-26 |  | -0.173% | -37.2% | 439 |
| SNTA@2007-02-06 | MDGL | -0.147% | -31.6% | 501 |
| ELF@2016-09-22 | ELF | 0.124% | 26.7% | 501 |
| SMCI@2007-03-29 | SMCI | 0.100% | 21.5% | 376 |
| HMST@2012-02-10 | HMST | -0.094% | -20.3% | 461 |
| INGN@2014-02-14 | INGN | 0.090% | 19.3% | 461 |
| NVAX@2004-01-02 | NVAX | 0.087% | 18.8% | 501 |
| BBIO@2019-06-27 | BBIO | -0.086% | -18.6% | 501 |
| UIS@2004-01-02 | UIS | 0.085% | 18.3% | 231 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00104 | 268.1% | -0.2783% | -30.1% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00098 | 198.9% | -0.1946% | -21.1% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00062 | 259.7% | -0.1600% | -17.3% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | 0.00170 | -74.6% | -0.1267% | -13.7% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00104 | 109.2% | -0.1132% | -12.3% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.00136 | 79.2% | 0.1078% | 11.7% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00095 | 97.0% | -0.0925% | -10.0% |  |
| 2023-03-02 | SI@2019-11-07 | SI | 0.00160 | -57.7% | -0.0923% | -10.0% |  |
| 2023-08-04 | USM@2004-01-02 | USM | -0.00099 | 92.9% | -0.0915% | -9.9% |  |
| 2023-03-24 | SI@2019-11-07 | SI | 0.00161 | 52.2% | 0.0842% | 9.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.06

- Top 1% of name-days: 706% of the gross P&L (10% of the absolute contributions); top 10 names: 152%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.46% against -0.13%).
- Against the market: long side 0.03% a year (Sharpe 0.02), short side -0.19% (Sharpe -0.14; positive = its names lagged the market); long share -22%. Raw: long 0.95%, short -1.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1086% | 1.36% | 1.51 | 0.34 |
| mid | 656% | -0.82% | -0.81 | 0.32 |
| high | 529% | -0.66% | -0.57 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SI@2019-11-07 | SI | -0.217% | 173.4% | 314 |
| RETA@2016-05-26 |  | -0.154% | 122.7% | 439 |
| SNTA@2007-02-06 | MDGL | -0.131% | 104.5% | 501 |
| ELF@2016-09-22 | ELF | 0.125% | -99.5% | 501 |
| SMCI@2007-03-29 | SMCI | 0.091% | -72.8% | 376 |
| GSAH@2018-07-30 | VRT | 0.088% | -70.2% | 501 |
| AERI@2013-10-25 |  | 0.086% | -69.0% | 231 |
| NVAX@2004-01-02 | NVAX | 0.081% | -65.0% | 501 |
| ATRA@2014-10-16 | ATRA | -0.081% | 64.3% | 145 |
| KRTX@2019-06-28 | KRTX | -0.080% | 63.5% | 480 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00092 | 268.1% | -0.2465% | 99.0% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00087 | 198.9% | -0.1721% | 69.1% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00060 | 259.7% | -0.1560% | 62.7% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | 0.00157 | -74.6% | -0.1172% | 47.1% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00087 | 124.8% | -0.1084% | 43.5% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00098 | 109.2% | -0.1067% | 42.8% |  |
| 2023-03-02 | SI@2019-11-07 | SI | 0.00172 | -57.7% | -0.0992% | 39.8% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.00107 | 79.2% | 0.0847% | -34.0% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00086 | 97.0% | -0.0831% | 33.4% |  |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | -0.00110 | 71.8% | -0.0787% | 31.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.87 | -0.08 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **2,164**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
