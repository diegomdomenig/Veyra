# r2_fc34_tenq_news_composite__z_h2

__h2 with a winsorised z-score instead of rank.

Family FU-C, catalogue idea FC34; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.75 / 0.75 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.19 / 1.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -6% / 14% / -69% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 2.69 |
| IC t-stat (Newey-West, 10 lags) | 1.75 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0171 / 1.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.97 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.74 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | -0.27% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.34% / 0.73% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 21% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.75 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.76 | 0.75 |
| residual Sharpe after momentum and reversal | 0.75 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 1.19 | 0.91 |
| rank IC x 100 | 0.38 | 0.34 |
| IC t-stat | 1.75 | 1.67 |
| P&L t-stat, gross, unsmoothed | 0.97 | 0.88 |
| Sharpe, gross, best-net half-life | 0.18 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | 0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.33 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.76 | **0.75** | 0.05 | -0.02 | 0.01 |
| unsmoothed (h0) | 0.76 | 0.75 | 0.05 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.25 | -0.08 | -0.10 | -0.04 | -0.11 | 0.38 | -0.06 | -0.07 | 0.17 | 0.16 | 0.38 | 0.19 | 0.32 | 0.08 | 0.33 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.74 | 0.76 | -1.90% | 3.80% | 30.2% |
| 2 | -0.96 | 0.01 | -2.01% | 1.96% | 15.5% |
| 5 | -0.96 | -0.16 | -2.07% | 1.63% | 13.0% |
| 10 | -0.64 | 0.12 | -1.43% | 1.55% | 12.3% |
| 20 | -0.64 | 0.00 | -1.54% | 1.33% | 10.5% |
| 40 | -0.44 | -0.21 | -1.30% | 0.43% | 3.4% |
| 60 | -0.12 | 0.18 | -0.27% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.19 | 0.11 | 0.33 | -0.05 | -0.08 | 0.16 | 0.27 | 0.18 | -0.13 | 0.28 | 0.28 | 0.02 | 0.15 | 0.42 | 0.32 | 0.07 | 0.25 | 0.30 | 0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.71 | 2.41 | 0.74 | 2.41 | 0.74 | 0.74 | 0.43 |
| 2023 | 0.07 | -0.47 | -1.82 | -0.47 | -1.82 | -0.40 | -0.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.76

- Top 1% of name-days: -6% of the gross P&L (14% of the absolute contributions); top 10 names: -69%.
- Returns clipped at ±30%: gross Sharpe 1.19 (return a year 2.67% against 1.96%).
- Against the market: long side 0.97% a year (Sharpe 0.53), short side 1.07% (Sharpe 0.45; positive = its names lagged the market); long share 47%. Raw: long 4.43%, short -2.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 79% | 1.56% | 0.80 | 0.06 |
| mid | -7% | -0.14% | -0.09 | 0.07 |
| high | 28% | 0.54% | 0.41 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMGN@2004-01-02 | IMGN | -0.914% | -46.6% | 8 |
| ALB@2004-01-02 | ALB | -0.328% | -16.7% | 16 |
| PLUG@2004-01-02 | PLUG | -0.310% | -15.8% | 16 |
| FCBP@2004-01-02 | PACW | 0.269% | 13.7% | 11 |
| TMCI@2021-04-23 | TMCI | -0.260% | -13.3% | 2 |
| WDC@2004-01-02 | WDC | -0.256% | -13.0% | 11 |
| LPSN@2004-01-02 | LPSN | -0.241% | -12.3% | 8 |
| AMBC@2013-05-01 | AMBC | 0.240% | 12.2% | 15 |
| BE@2018-07-25 | BE | 0.224% | 11.4% | 16 |
| PACB@2010-10-27 | PACB | 0.215% | 11.0% | 14 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.01237 | 135.8% | -1.6793% | -43.1% |  |
| 2023-11-14 | TMCI@2021-04-23 | TMCI | -0.02674 | 20.9% | -0.5588% | -14.3% |  |
| 2023-02-17 | ALB@2004-01-02 | ALB | 0.04945 | -9.7% | -0.4780% | -12.3% |  |
| 2022-11-10 | CHRS@2014-11-06 | CHRS | -0.03019 | 11.7% | -0.3531% | -9.1% |  |
| 2023-11-14 | PLUG@2004-01-02 | PLUG | -0.01593 | 21.9% | -0.3489% | -8.9% |  |
| 2022-05-13 | RNG@2013-09-27 | RNG | -0.02894 | 11.8% | -0.3423% | -8.8% |  |
| 2023-07-28 | AR@2013-10-10 | AR | -0.06485 | 5.0% | -0.3268% | -8.4% |  |
| 2023-02-09 | MBUU@2014-01-31 | MBUU | -0.07158 | -4.3% | 0.3107% | 8.0% |  |
| 2022-02-11 | TWST@2018-10-31 | TWST | -0.03386 | -9.2% | 0.3104% | 8.0% |  |
| 2022-11-03 | CDLX@2018-02-09 | CDLX | 0.01227 | 24.6% | 0.3020% | 7.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.28 | 0.57 |

## Trials

Trials in this window, every evaluation counted: **6,308**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
