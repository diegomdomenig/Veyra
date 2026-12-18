# r2_ow23_forced_vs_chosen_selling__mf_h21_chosen

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); mutual-fund advisers, live 21 sessions, chosen leg alone.

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.72 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.69 / 0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -53% / 32% / 6% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.27 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 76% |
| event IC (scored names only), mean / t-stat | 0.0046 / 1.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.14 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.38 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | -0.27% |
| daily turnover | 5.2% |
| cost-model cost a year | 1.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.27% / 0.91% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.88 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.67 | 0.88 |
| residual Sharpe after momentum and reversal | 0.72 | 0.91 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.88 |
| rank IC x 100 | 0.05 | 0.14 |
| IC t-stat | 0.27 | 1.11 |
| P&L t-stat, gross, unsmoothed | 2.14 | 2.79 |
| Sharpe, gross, best-net half-life | 0.37 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | 0.12 |
| best-net half-life | 10 | 10 |
| style R² | 0.05 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.67 | **0.72** | -0.01 | -0.03 | 0.00 |
| unsmoothed (h0) | 0.67 | 0.72 | -0.01 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.05 | -0.08 | -0.05 | 0.06 | -0.08 | -0.03 | 0.01 | -0.14 | -0.00 | 0.11 | 0.08 | 0.05 | 0.07 | -0.09 | 0.05 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | 0.67 | -0.96% | 2.42% | 19.2% |
| 2 | -0.24 | 0.52 | -0.58% | 1.61% | 12.7% |
| 5 | -0.24 | 0.42 | -0.54% | 1.24% | 9.9% |
| 10 | -0.16 | 0.37 | -0.27% | 0.66% | 5.2% |
| 20 | -0.19 | 0.28 | -0.30% | 0.50% | 3.9% |
| 40 | -0.23 | 0.20 | -0.34% | 0.40% | 3.2% |
| 60 | -0.21 | 0.20 | -0.31% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.02 | -0.06 | -0.03 | -0.06 | -0.09 | -0.07 | 0.13 | -0.03 | 0.01 | 0.06 | -0.02 | -0.14 | -0.11 | -0.15 | 0.01 | -0.07 | -0.11 | -0.15 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | -0.22 | -1.18 | -0.22 | -1.18 | 0.04 | -0.57 |
| 2013 | 0.37 | 0.19 | -1.45 | 0.19 | -1.45 | 1.33 | 0.66 |
| 2014 | -0.47 | 0.56 | -0.72 | 0.56 | -0.72 | 0.19 | -0.43 |
| 2015 | 0.74 | 0.18 | -0.80 | 0.18 | -0.80 | 0.02 | -0.62 |
| 2016 | -0.33 | 2.15 | 1.10 | 2.15 | 1.10 | -0.00 | -0.62 |
| 2017 | 0.48 | 2.32 | 1.27 | 2.32 | 1.27 | 0.47 | -0.10 |
| 2018 | 0.75 | 0.21 | -0.90 | 0.21 | -0.90 | 0.98 | 0.34 |
| 2019 | 0.00 | 1.17 | -0.22 | 1.17 | -0.22 | 0.26 | -0.27 |
| 2020 | -0.06 | -0.31 | -1.12 | -0.31 | -1.12 | -0.06 | -0.48 |
| 2021 | -1.16 | 0.82 | -0.03 | 0.82 | -0.03 | 0.76 | 0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.67

- Top 1% of name-days: -53% of the gross P&L (32% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 1.68% against 1.67%).
- Against the market: long side -0.33% a year (Sharpe -0.22), short side 2.03% (Sharpe 0.70; positive = its names lagged the market); long share -19%. Raw: long 5.96%, short -4.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.46% | 0.29 | 0.26 |
| mid | 65% | 1.08% | 0.59 | 0.28 |
| high | 8% | 0.13% | 0.08 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HLEX@2004-01-02 |  | -0.203% | -12.2% | 107 |
| CCJ@2004-01-02 | CCJ | -0.179% | -10.7% | 2052 |
| CTSH@2004-01-02 | CTSH | 0.172% | 10.3% | 2052 |
| OII@2004-01-02 | OII | 0.124% | 7.4% | 1693 |
| SVMK@2018-09-26 | MNTV | -0.122% | -7.3% | 469 |
| VCG@2005-02-09 | WIN | 0.111% | 6.6% | 1082 |
| AIMT@2015-08-06 |  | -0.105% | -6.3% | 768 |
| FRAN@2011-07-22 | FRAN | 0.101% | 6.0% | 1170 |
| RUBI@2014-04-02 | MGNI | 0.101% | 6.0% | 776 |
| EEQ@2004-01-02 |  | 0.100% | 6.0% | 1431 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-18 | HLEX@2004-01-02 | CHSI | -0.04960 | 34.1% | -1.6931% | -10.1% |  |
| 2020-03-19 | CCJ@2004-01-02 | CCJ | -0.13863 | 9.8% | -1.3611% | -8.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00629 | 171.6% | -1.0793% | -6.5% |  |
| 2018-09-18 | SPWRA@2008-09-30 | SPWR | -0.06817 | 14.7% | -1.0050% | -6.0% |  |
| 2017-01-27 | EEQ@2004-01-02 | EEQ | -0.04360 | -21.6% | 0.9402% | 5.6% |  |
| 2016-06-27 | AXE@2004-01-02 | AXE | -0.12622 | -6.4% | 0.8066% | 4.8% |  |
| 2020-03-23 | CTSH@2004-01-02 | CTSH | -0.13914 | -5.6% | 0.7856% | 4.7% |  |
| 2015-10-06 | SDRL@2010-04-15 | SDRL | -0.06593 | 11.4% | -0.7537% | -4.5% |  |
| 2020-03-20 | CTSH@2004-01-02 | CTSH | -0.13864 | -5.1% | 0.7127% | 4.3% |  |
| 2018-01-30 | SMG@2004-01-02 | SMG | -0.04352 | -14.2% | 0.6176% | 3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.00 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **27,484**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
