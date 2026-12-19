# r2_nw71_busy_day_distraction__tot

As main, B from the universe total of non-LIST article links of session k over its mean over the 63 sessions before (variant b).

Family NW, catalogue idea NW71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.61 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.32 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 107% / 44% / -8% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.25 |
| IC t-stat (Newey-West, 10 lags) | 0.76 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.82 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.53 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.92 |
| annual return, net of 5 bps | -0.69% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.16% / 0.28% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.39 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.26 | 0.34 |
| residual Sharpe after momentum and reversal | 0.61 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 0.32 | 0.35 |
| rank IC x 100 | 0.04 | 0.05 |
| IC t-stat | 0.76 | 0.91 |
| P&L t-stat, gross, unsmoothed | 0.82 | 1.03 |
| Sharpe, gross, best-net half-life | 0.06 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 | -0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.35 | **0.61** | 0.03 | -0.33 | 0.10 |
| unsmoothed (h0) | 0.26 | 0.55 | 0.02 | -0.45 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.18 | -0.03 | 0.10 | -0.05 | -0.03 | 0.33 | 0.05 | 0.12 | 0.14 | -0.14 | -0.13 | -0.06 | -0.05 | 0.09 | 0.15 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.96 | 0.26 | -4.83% | 5.91% | 46.9% |
| 2 | -0.53 | 0.35 | -2.15% | 3.32% | 26.3% |
| 5 | -0.53 | 0.21 | -1.72% | 2.16% | 17.1% |
| 10 | -0.60 | 0.03 | -1.61% | 1.44% | 11.4% |
| 20 | -0.56 | -0.03 | -1.27% | 0.94% | 7.5% |
| 40 | -0.39 | 0.05 | -0.81% | 0.66% | 5.2% |
| 60 | -0.34 | 0.06 | -0.69% | 0.56% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.03 | 0.04 | 0.02 | 0.07 | 0.05 | 0.08 | 0.04 | 0.01 | -0.04 | 0.00 | -0.01 | 0.02 | -0.04 | 0.02 | 0.01 | 0.05 | 0.02 | 0.08 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | -0.31 | -1.61 | -0.33 | -1.88 | -0.07 | -0.54 |
| 2013 | 0.04 | 0.02 | -1.23 | 0.11 | -1.70 | 0.38 | -0.13 |
| 2014 | -0.31 | -1.37 | -2.72 | -0.88 | -2.75 | -0.90 | -1.32 |
| 2015 | 0.03 | 0.06 | -0.97 | -0.42 | -1.78 | -0.29 | -0.75 |
| 2016 | -0.13 | 0.33 | -0.57 | -0.04 | -1.31 | 0.18 | -0.26 |
| 2017 | 0.10 | 1.28 | 0.34 | 1.82 | 0.48 | 2.20 | 1.76 |
| 2018 | 0.18 | -0.53 | -1.40 | -1.04 | -2.34 | 0.75 | 0.36 |
| 2019 | 0.00 | 0.07 | -0.72 | -0.13 | -1.23 | -0.11 | -0.50 |
| 2020 | 0.26 | 1.55 | 0.98 | 1.39 | 0.58 | -1.01 | -1.32 |
| 2021 | 0.19 | 0.91 | 0.15 | 0.95 | -0.06 | 0.20 | -0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.35

- Top 1% of name-days: 107% of the gross P&L (44% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 1.24% against 1.42%).
- Against the market: long side -0.56% a year (Sharpe -0.17), short side 1.97% (Sharpe 0.57; positive = its names lagged the market); long share -39%. Raw: long 7.32%, short -5.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 91% | 1.29% | 0.56 | 0.24 |
| mid | 84% | 1.19% | 0.43 | 0.31 |
| high | -75% | -1.06% | -0.48 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.342% | 24.1% | 822 |
| PTIE@2004-01-02 | SAVA | -0.157% | -11.1% | 133 |
| TLRY@2018-07-19 | TLRY | -0.156% | -10.9% | 503 |
| FSLR@2006-11-17 | FSLR | -0.151% | -10.7% | 2405 |
| ATNX@2017-06-14 | ATNX | -0.141% | -9.9% | 420 |
| AER@2006-11-21 | AER | 0.140% | 9.9% | 1992 |
| SSYS@2004-01-02 | SSYS | 0.133% | 9.3% | 2309 |
| ALNY@2004-05-28 | ALNY | -0.129% | -9.1% | 2517 |
| MNK@2013-07-01 | MNK | 0.128% | 9.0% | 1257 |
| TSRO@2012-06-28 |  | -0.126% | -8.9% | 1284 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.01333 | 121.7% | 1.6216% | 11.4% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.02324 | 57.0% | 1.3245% | 9.3% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.02188 | 51.7% | -1.1311% | -8.0% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.02604 | -40.7% | 1.0591% | 7.5% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00944 | 103.9% | 0.9806% | 6.9% |  |
| 2021-02-12 | PRTA@2012-12-21 | PRTA | 0.02055 | 45.5% | 0.9358% | 6.6% |  |
| 2017-06-30 | CARA@2014-01-31 | CARA | 0.02315 | -39.7% | -0.9184% | -6.5% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.01454 | -61.9% | 0.9008% | 6.3% |  |
| 2020-02-10 | ENR@2004-01-02 | EPC | 0.03176 | 27.5% | 0.8743% | 6.2% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00955 | 83.9% | -0.8008% | -5.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.26

- Top 1% of name-days: 20% of the gross P&L (17% of the absolute contributions); top 10 names: -32%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 1.22% against 1.33%).
- Against the market: long side -0.61% a year (Sharpe -0.15), short side 1.95% (Sharpe 0.48; positive = its names lagged the market); long share -45%. Raw: long 7.26%, short -5.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 104% | 1.38% | 0.48 | 0.24 |
| mid | 113% | 1.51% | 0.43 | 0.31 |
| high | -117% | -1.56% | -0.57 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.558% | 41.9% | 106 |
| PTIE@2004-01-02 | SAVA | -0.226% | -16.9% | 57 |
| AVII@2004-01-02 | SRPT | -0.200% | -15.0% | 649 |
| RVNC@2014-02-06 | RVNC | -0.195% | -14.6% | 231 |
| LJPC@2004-01-02 | LJPC | -0.176% | -13.2% | 89 |
| VVUS@2004-01-02 | VVUS | -0.176% | -13.2% | 233 |
| ZFGN@2014-06-19 | ZFGN | -0.169% | -12.6% | 40 |
| ATNX@2017-06-14 | ATNX | -0.165% | -12.4% | 83 |
| SSYS@2004-01-02 | SSYS | 0.162% | 12.1% | 242 |
| ARIA@2004-01-02 | ARIA | 0.161% | 12.1% | 494 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.05167 | 57.0% | 2.9451% | 22.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.01812 | 121.7% | 2.2038% | 16.6% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.02863 | -61.9% | 1.7735% | 13.3% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.02169 | 77.5% | -1.6821% | -12.6% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.02734 | -50.7% | -1.3867% | -10.4% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.02333 | 57.0% | -1.3290% | -10.0% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.01547 | 83.4% | 1.2902% | 9.7% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.02622 | -40.7% | 1.0661% | 8.0% |  |
| 2021-10-18 | RVNC@2014-02-06 | RVNC | 0.02441 | -39.2% | -0.9568% | -7.2% |  |
| 2017-06-08 | NLNK@2011-11-11 | NLNK | -0.02310 | -41.2% | 0.9525% | 7.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.03 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **80,880**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
