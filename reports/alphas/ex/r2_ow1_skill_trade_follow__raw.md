# r2_ow1_skill_trade_follow__raw

13F trades of active filers (10-500 positions) weighted by point-in-time trade skill (SKT: buys minus sells, sector-relative return over the quarter after disclosure); control: net buying of all active filers, no skill.

Family OW, catalogue idea OW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.37** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.30 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.31 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 69% / 17% / 76% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.29 |
| IC t-stat (Newey-West, 10 lags) | 0.85 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | 0.06% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.66% / 0.08% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.44 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.37 | 0.44 |
| residual Sharpe after momentum and reversal | 0.30 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.37 |
| rank IC x 100 | 0.05 | 0.01 |
| IC t-stat | 0.85 | 0.23 |
| P&L t-stat, gross, unsmoothed | 1.10 | 1.27 |
| Sharpe, gross, best-net half-life | 0.35 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | 0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.36 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.37 | **0.30** | 0.10 | -0.01 | 0.08 |
| unsmoothed (h0) | 0.37 | 0.30 | 0.10 | -0.01 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.08 | 0.31 | -0.00 | -0.05 | 0.18 | 0.36 | 0.00 | 0.33 | 0.04 | -0.26 | -0.26 | -0.38 | -0.28 | 0.33 | 0.36 | 0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | 0.37 | -0.51% | 0.87% | 6.9% |
| 2 | -0.22 | 0.32 | -0.36% | 0.64% | 5.0% |
| 5 | -0.16 | 0.32 | -0.27% | 0.55% | 4.4% |
| 10 | -0.09 | 0.35 | -0.15% | 0.49% | 3.9% |
| 20 | -0.05 | 0.35 | -0.09% | 0.44% | 3.5% |
| 40 | -0.01 | 0.34 | -0.02% | 0.40% | 3.1% |
| 60 | 0.03 | 0.35 | 0.06% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.04 | 0.03 | 0.04 | 0.03 | 0.01 | 0.03 | 0.01 | 0.02 | 0.02 | 0.04 | 0.05 | 0.04 | 0.05 | 0.07 | 0.07 | 0.06 | 0.05 | 0.05 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | -0.73 | -1.67 | -0.73 | -1.67 | -0.78 | -1.23 |
| 2013 | -0.00 | 0.41 | -0.47 | 0.41 | -0.47 | -0.41 | -0.85 |
| 2014 | -0.05 | 0.61 | -0.33 | 0.61 | -0.33 | -0.32 | -0.76 |
| 2015 | 0.16 | 0.53 | -0.27 | 0.53 | -0.27 | -0.16 | -0.55 |
| 2016 | -0.06 | -0.39 | -1.04 | -0.39 | -1.04 | -0.35 | -0.69 |
| 2017 | -0.15 | -0.31 | -1.07 | -0.31 | -1.07 | 0.27 | -0.12 |
| 2018 | -0.00 | 1.71 | 0.96 | 1.71 | 0.96 | 2.76 | 2.38 |
| 2019 | 0.28 | 0.61 | -0.03 | 0.61 | -0.03 | 1.42 | 1.09 |
| 2020 | 0.49 | 0.99 | 0.51 | 0.99 | 0.51 | 1.23 | 1.01 |
| 2021 | -0.17 | 0.10 | -0.48 | 0.10 | -0.48 | -0.78 | -1.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.37

- Top 1% of name-days: 69% of the gross P&L (17% of the absolute contributions); top 10 names: 76%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.48% against 0.61%).
- Against the market: long side 0.34% a year (Sharpe 0.22), short side 0.30% (Sharpe 0.22; positive = its names lagged the market); long share 53%. Raw: long 8.17%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 0.35% | 0.33 | 0.34 |
| mid | 76% | 0.46% | 0.44 | 0.37 |
| high | -33% | -0.20% | -0.25 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GPAC@2015-10-29 | PRPL | 0.055% | 9.1% | 442 |
| CSIQ@2006-11-09 | CSIQ | 0.052% | 8.6% | 2142 |
| AERI@2013-10-25 | AERI | 0.050% | 8.3% | 1723 |
| EROS@2013-11-13 | EROS | 0.047% | 7.8% | 963 |
| DNJR@2018-03-20 | BTBT | 0.045% | 7.5% | 190 |
| WLL@2004-01-02 | WLL | 0.043% | 7.1% | 2077 |
| CONN@2004-01-02 | CONN | 0.043% | 7.1% | 1970 |
| CRC@2014-12-01 | CRC | 0.042% | 7.0% | 943 |
| GME@2004-01-02 | GME | 0.041% | 6.7% | 2285 |
| RUBI@2014-04-02 | MGNI | 0.040% | 6.6% | 944 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00222 | 134.8% | 0.2999% | 4.9% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00229 | 109.7% | 0.2516% | 4.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00168 | 145.0% | 0.2432% | 4.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00180 | 130.0% | -0.2344% | -3.9% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00245 | 92.5% | -0.2270% | -3.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00218 | 103.9% | -0.2269% | -3.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00233 | 96.0% | -0.2240% | -3.7% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00230 | -91.8% | -0.2115% | -3.5% | yes |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00225 | 92.7% | 0.2082% | 3.4% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00206 | 85.8% | 0.1768% | 2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.09 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **16,200**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
