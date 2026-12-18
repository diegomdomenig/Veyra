# r2_ow67_13d_first_fast__small

First 13D of a stake (non-index holder, pct >= 5, no pure deal 13D), v = 1 + clip((pct - 5) / 5, 0, 2) held H sessions from the entry row; less liquid half at K-1 (63-session $ volume).

Family OW, catalogue idea OW67; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.16** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.20 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.16 / 0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 217% / 54% / 17% |
| rank IC (1 session ahead), mean | 0.0052 |
| IC information ratio, annualised | 0.74 |
| IC t-stat (Newey-West, 10 lags) | 1.69 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.48 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.27 |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -5.50 |
| annual return, net of 5 bps | -2.24% |
| daily turnover | 27.1% |
| cost-model cost a year | 64.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.08% / 0.28% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.16 | 0.13 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.16 | 0.13 |
| residual Sharpe after momentum and reversal | 0.20 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.16 | 0.13 |
| rank IC x 100 | 0.52 | -0.15 |
| IC t-stat | 1.69 | -0.74 |
| P&L t-stat, gross, unsmoothed | 0.48 | 0.40 |
| Sharpe, gross, best-net half-life | 0.16 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | -0.14 |
| best-net half-life | 0 | 0 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.16 | **0.20** | -0.06 | -0.10 | 0.00 |
| unsmoothed (h0) | 0.16 | 0.20 | -0.06 | -0.10 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.03 | 0.02 | 0.02 | 0.00 | -0.01 | -0.03 | 0.01 | -0.02 | -0.00 | 0.01 | -0.01 | -0.02 | -0.02 | 0.02 | 0.01 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 0.16 | -2.24% | 3.42% | 27.1% |
| 2 | -0.59 | -0.29 | -5.15% | 2.43% | 19.3% |
| 5 | -0.73 | -0.50 | -5.91% | 1.62% | 12.9% |
| 10 | -0.74 | -0.54 | -4.79% | 1.05% | 8.3% |
| 20 | -0.62 | -0.44 | -3.06% | 0.67% | 5.3% |
| 40 | -0.52 | -0.34 | -2.28% | 0.53% | 4.2% |
| 60 | -0.48 | -0.31 | -2.02% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.52 | 0.59 | 0.40 | 0.38 | 0.25 | 0.20 | 0.04 | 0.30 | 0.66 | 0.47 | 0.46 | 0.58 | 0.73 | 0.89 | 0.92 | 0.88 | 0.78 | 0.94 | 0.78 | 0.88 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | -1.33 | -1.75 | -1.33 | -1.75 | -1.33 | -1.75 |
| 2013 | -0.08 | 1.12 | 0.55 | 1.12 | 0.55 | 1.12 | 0.55 |
| 2014 | 1.25 | -1.11 | -1.75 | -1.11 | -1.75 | -1.11 | -1.75 |
| 2015 | 0.65 | 0.55 | 0.06 | 0.55 | 0.06 | 0.55 | 0.06 |
| 2016 | 0.60 | 0.42 | -0.08 | 0.42 | -0.08 | 0.42 | -0.08 |
| 2017 | -0.31 | 0.82 | 0.42 | 0.82 | 0.42 | 0.82 | 0.42 |
| 2018 | -0.88 | 1.45 | 0.92 | 1.45 | 0.92 | 1.45 | 0.92 |
| 2019 | 0.08 | -0.55 | -1.09 | -0.55 | -1.09 | -0.55 | -1.09 |
| 2020 | 0.77 | -0.83 | -1.07 | -0.83 | -1.07 | -0.83 | -1.07 |
| 2021 | 3.49 | 1.13 | 0.76 | 1.13 | 0.76 | 1.13 | 0.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.16

- Top 1% of name-days: 217% of the gross P&L (54% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 1.38% against 1.32%).
- Against the market: long side 1.08% a year (Sharpe 0.12), short side 0.28% (Sharpe 0.10; positive = its names lagged the market); long share 79%. Raw: long 5.84%, short -4.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.08% | 0.01 | 0.25 |
| mid | 57% | 0.75% | 0.14 | 0.19 |
| high | 37% | 0.49% | 0.32 | 0.14 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PDX@2004-01-02 | MD | -1.110% | -84.1% | 1443 |
| CUTR@2004-03-31 | CUTR | 0.598% | 45.3% | 570 |
| BNFT@2013-09-18 | BNFT | -0.532% | -40.3% | 824 |
| GEF@2004-01-02 | GEF | -0.513% | -38.8% | 1443 |
| CRSP@2016-10-19 | CRSP | 0.491% | 37.1% | 539 |
| KNL@2004-12-14 |  | 0.464% | 35.1% | 1380 |
| LXU@2004-01-02 | LXU | 0.436% | 33.1% | 931 |
| MGLN@2004-01-06 | MGLN | -0.433% | -32.8% | 1443 |
| AXON@2015-06-11 | AXON | 0.423% | 32.0% | 126 |
| STAY@2013-11-13 |  | 0.404% | 30.6% | 978 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-02-20 | PDX@2004-01-02 | MD | 0.35214 | -21.2% | -7.4561% | -56.5% |  |
| 2020-06-11 | BNFT@2013-09-18 | BNFT | 0.29357 | -19.4% | -5.6906% | -43.1% |  |
| 2020-11-16 | GMS@2016-05-26 | GMS | 0.32374 | 17.3% | 5.5942% | 42.4% |  |
| 2017-05-16 | VRTU@2007-08-03 | VRTU | 0.35796 | -15.5% | -5.5572% | -42.1% |  |
| 2020-04-24 | GTT@2013-06-17 | GTT | 0.28646 | 15.3% | 4.3773% | 33.2% |  |
| 2021-02-23 | CDXS@2010-04-22 | CDXS | 0.36702 | -11.6% | -4.2585% | -32.3% |  |
| 2015-12-18 | LXU@2004-01-02 | LXU | 0.25561 | 15.5% | 3.9515% | 30.0% |  |
| 2012-08-01 | DRIV@2004-01-02 | DRIV | 0.17424 | -20.1% | -3.4966% | -26.5% |  |
| 2017-03-01 | TRCO@2014-12-05 | TRCO | 0.40349 | 8.3% | 3.3429% | 25.3% |  |
| 2017-04-25 | STRP@2013-08-01 | STRP | 0.20374 | 16.3% | 3.3200% | 25.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.15 | 0.49 |

## Trials

Trials in this window, every evaluation counted: **53,314**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
