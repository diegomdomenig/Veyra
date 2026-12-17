# r2_pm2_resid_mom_pca

T-stat of the OOS 15-factor PCA residual over t-252..t-22, z (catalogue main).

Family PM, catalogue idea PM2; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.08** |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.76 / -0.76 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.20 / -0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 295% / 12% / -226% |
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 0.69 |
| IC t-stat (Newey-West, 10 lags) | 0.99 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0041 / 0.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.12 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.42 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | -1.18% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.71% / 0.22% |
| beta to the equal-weighted market | -0.06 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.08 | -0.00 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.08 | -0.00 |
| residual Sharpe after momentum and reversal | -0.76 | -0.60 |
| Sharpe, gross, returns clipped at ±30% | -0.20 | -0.07 |
| rank IC x 100 | 0.41 | 0.69 |
| IC t-stat | 0.99 | 1.49 |
| P&L t-stat, gross, unsmoothed | -0.12 | -0.01 |
| Sharpe, gross, best-net half-life | -0.12 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 | -0.20 |
| best-net half-life | 10 | 2 |
| style R² | 0.91 | 0.91 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.08 | **-0.76** | 0.78 | 0.01 | 0.85 |
| unsmoothed (h0) | -0.08 | -0.76 | 0.78 | 0.01 | 0.85 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.33 | -0.21 | 0.20 | 0.05 | 0.01 | -0.19 | 0.87 | 0.10 | 0.11 | 0.23 | -0.20 | -0.26 | -0.10 | -0.21 | 0.22 | 0.91 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | -0.08 | -1.84% | 1.22% | 9.7% |
| 2 | -0.29 | -0.09 | -1.25% | 0.62% | 4.9% |
| 5 | -0.28 | -0.11 | -1.21% | 0.48% | 3.8% |
| 10 | -0.28 | -0.12 | -1.18% | 0.41% | 3.2% |
| 20 | -0.29 | -0.14 | -1.20% | 0.37% | 2.9% |
| 40 | -0.38 | -0.23 | -1.50% | 0.35% | 2.8% |
| 60 | -0.48 | -0.32 | -1.83% | 0.35% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.45 | 0.49 | 0.49 | 0.54 | 0.55 | 0.53 | 0.50 | 0.52 | 0.57 | 0.57 | 0.58 | 0.58 | 0.56 | 0.56 | 0.59 | 0.57 | 0.58 | 0.56 | 0.56 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.50 | -0.08 | -0.40 | -0.08 | -0.40 | -0.24 | -0.39 |
| 2023 | 0.31 | -0.08 | -0.45 | -0.08 | -0.45 | 0.02 | -0.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.08

- Top 1% of name-days: 295% of the gross P&L (12% of the absolute contributions); top 10 names: -226%.
- Returns clipped at ±30%: gross Sharpe -0.20 (return a year -0.85% against -0.36%).
- Against the market: long side -0.58% a year (Sharpe -0.25), short side 0.25% (Sharpe 0.12; positive = its names lagged the market); long share 176%. Raw: long 0.23%, short -0.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | -0.02% | -0.01 | 0.32 |
| mid | 56% | -0.20% | -0.13 | 0.33 |
| high | 37% | -0.13% | -0.07 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRC@2010-12-09 |  | 0.136% | -37.5% | 333 |
| CVNA@2017-04-28 | CVNA | 0.122% | -33.5% | 481 |
| SMCI@2007-03-29 | SMCI | 0.118% | -32.4% | 376 |
| ELF@2016-09-22 | ELF | 0.098% | -27.1% | 501 |
| PRTA@2012-12-21 | PRTA | -0.098% | 27.0% | 501 |
| RDFN@2017-07-28 | RDFN | 0.098% | -26.9% | 420 |
| EHTH@2006-10-13 | EHTH | 0.091% | -25.1% | 189 |
| HSAC@2019-06-21 | IMVT | 0.090% | -24.9% | 249 |
| PRVB@2018-07-24 |  | 0.082% | -22.7% | 81 |
| DKNG@2020-04-24 | DKNG | 0.082% | -22.5% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-10-06 | GCP@2016-02-04 | AMV | 0.00201 | 95.5% | 0.1920% | -26.6% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00071 | 259.7% | 0.1839% | -25.5% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | 0.00155 | 97.0% | 0.1500% | -20.8% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00172 | 68.5% | 0.1178% | -16.3% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00057 | 198.9% | 0.1132% | -15.7% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00121 | 87.5% | -0.1057% | 14.6% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00116 | 82.8% | 0.0960% | -13.3% |  |
| 2022-03-18 | STNE@2018-10-25 | STNE | -0.00197 | 42.0% | -0.0827% | 11.4% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | 0.00121 | 68.4% | 0.0826% | -11.4% |  |
| 2023-03-13 | SBNY@2004-03-23 |  | -0.00148 | -55.0% | 0.0815% | -11.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.08 | 0.71 |

## Trials

Trials in this window, every evaluation counted: **400**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
