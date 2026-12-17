# r2_ps3_rev_open_to_open__v2o_vol

__v2o sized by volatility (scale='vol').

Family PS, catalogue idea PS3; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.90** |
| Sharpe, gross, unsmoothed | -0.17 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.83 / -0.23 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.94 / -0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 91% / 11% / -16% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.34 |
| IC t-stat (Newey-West, 10 lags) | 0.43 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 0.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | 0.59% |
| daily turnover | 15.4% |
| cost-model cost a year | 4.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.72% / 1.03% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.90 | 0.82 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | -0.17 | 0.82 |
| residual Sharpe after momentum and reversal | 1.83 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.81 |
| rank IC x 100 | 0.14 | 0.46 |
| IC t-stat | 0.43 | 0.78 |
| P&L t-stat, gross, unsmoothed | -0.23 | 1.03 |
| Sharpe, gross, best-net half-life | 0.90 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.71 | 0.88 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.90 | **1.83** | -0.45 | 0.20 | 0.68 |
| unsmoothed (h0) | -0.17 | -0.23 | 0.04 | 0.19 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.42 | 0.39 | -0.05 | 0.09 | -0.01 | 0.38 | -0.72 | -0.33 | -0.01 | -0.45 | -0.01 | -0.02 | -0.05 | 0.00 | -0.00 | 0.71 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.99 | -0.17 | -17.75% | 17.07% | 135.5% |
| 2 | -3.56 | 0.04 | -10.20% | 10.05% | 79.8% |
| 5 | -2.23 | 0.10 | -6.72% | 6.77% | 53.8% |
| 10 | -1.23 | 0.45 | -3.75% | 4.87% | 38.7% |
| 20 | -0.42 | 0.78 | -1.28% | 3.44% | 27.3% |
| 40 | -0.02 | 0.82 | -0.06% | 2.39% | 19.0% |
| 60 | 0.19 | 0.90 | 0.59% | 1.94% | 15.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.42 | -0.28 | -0.37 | -0.59 | 0.25 | -0.17 | -0.22 | -0.29 | 0.09 | -0.11 | 0.13 | -0.20 | 0.18 | 0.20 | 0.02 | 0.32 | -0.31 | -0.82 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.04 | 0.41 | -0.15 | -0.79 | -6.67 | 0.41 | -0.15 |
| 2023 | 0.32 | 1.80 | 0.78 | 0.71 | -7.68 | 1.80 | 0.78 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.90

- Top 1% of name-days: 91% of the gross P&L (11% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 2.89% against 2.78%).
- Against the market: long side 1.72% a year (Sharpe 1.17), short side 1.03% (Sharpe 0.36; positive = its names lagged the market); long share 63%. Raw: long 2.56%, short 0.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.03% | 0.03 | 0.34 |
| mid | 45% | 1.24% | 0.87 | 0.32 |
| high | 54% | 1.51% | 1.15 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRC@2010-12-09 |  | -0.091% | -3.3% | 333 |
| COIN@2021-04-14 | COIN | -0.080% | -2.9% | 438 |
| PSAC@2020-09-02 | FFIE | -0.075% | -2.7% | 20 |
| LPG@2014-05-08 | LPG | -0.069% | -2.5% | 501 |
| TGTX@2013-05-30 | TGTX | -0.065% | -2.3% | 416 |
| UFPT@2004-01-02 | UFPT | 0.065% | 2.3% | 125 |
| OMCL@2004-01-02 | OMCL | -0.060% | -2.2% | 501 |
| SNTA@2007-02-06 | MDGL | -0.060% | -2.2% | 501 |
| CNM@2021-07-23 | CNM | -0.060% | -2.2% | 270 |
| FERG@2021-03-08 | FERG | 0.059% | 2.1% | 418 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00045 | 259.7% | 0.1162% | 2.1% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00043 | 268.1% | -0.1141% | -2.1% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00082 | 135.8% | -0.1119% | -2.0% |  |
| 2022-11-03 | KD@2021-11-04 | KD | -0.00736 | -12.5% | 0.0922% | 1.7% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00054 | 165.7% | 0.0902% | 1.6% |  |
| 2022-02-15 | TSEM@2004-01-02 | TSEM | -0.00200 | 42.1% | -0.0841% | -1.5% |  |
| 2023-03-13 | FRC@2010-12-09 | FRC | 0.00135 | -61.8% | -0.0837% | -1.5% |  |
| 2023-11-24 | IRBT@2005-11-09 | IRBT | 0.00211 | 39.1% | 0.0823% | 1.5% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.00120 | 66.5% | -0.0800% | -1.4% |  |
| 2022-10-19 | OLPX@2021-09-30 | OLPX | -0.00124 | -56.7% | 0.0704% | 1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.17

- Top 1% of name-days: 289% of the gross P&L (9% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe -0.17 (return a year -0.42% against -0.43%).
- Against the market: long side 0.85% a year (Sharpe 0.39), short side -1.27% (Sharpe -0.56; positive = its names lagged the market); long share -205%. Raw: long 1.70%, short -2.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | 0.00% | 0.00 | 0.32 |
| mid | 59% | -0.25% | -0.21 | 0.33 |
| high | 42% | -0.18% | -0.14 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.105% | 24.7% | 501 |
| SRG@2015-07-06 | SRG | -0.086% | 20.1% | 501 |
| CUTR@2004-03-31 | CUTR | -0.068% | 16.0% | 461 |
| HCCHW@2018-07-18 | RDBX | 0.068% | -15.9% | 41 |
| ASO@2020-10-02 | ASO | 0.059% | -13.8% | 501 |
| NUS@2004-01-02 | NUS | 0.058% | -13.7% | 501 |
| NVCR@2015-10-02 | NVCR | 0.058% | -13.6% | 501 |
| EVA@2015-04-29 | EVA | 0.058% | -13.6% | 378 |
| Q@2013-05-09 | IQV | -0.057% | 13.4% | 501 |
| BBBY@2004-01-02 | BBBY | -0.056% | 13.2% | 190 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00065 | 268.1% | -0.1755% | 20.7% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00092 | 87.5% | 0.0803% | -9.5% |  |
| 2023-08-15 | HE@2004-01-02 | HE | 0.00244 | -31.1% | -0.0758% | 9.0% |  |
| 2022-02-24 | SJI@2004-01-02 | SJI | -0.00186 | 39.9% | -0.0740% | 8.7% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | -0.00085 | 81.8% | -0.0694% | 8.2% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00097 | 67.7% | 0.0659% | -7.8% |  |
| 2023-03-10 | PACW@2008-05-14 | PACW | 0.00173 | -37.9% | -0.0657% | 7.8% |  |
| 2022-10-17 | NGM@2019-04-04 | NGM | -0.00084 | -70.5% | 0.0592% | -7.0% |  |
| 2023-03-10 | SIVB@2004-01-02 |  | 0.00105 | -55.0% | -0.0579% | 6.8% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00041 | 135.8% | -0.0557% | 6.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | 0.17 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **134**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
