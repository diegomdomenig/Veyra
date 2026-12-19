# r2_ma56_slope_x_bank_slope_beta__bank

Slope x bank slope beta: within financials (SIC2 60-67), the stock's joint exposure to daily changes of the ten-year minus three-month Treasury slope (with the ten-year level; both purged of SPY, 700 sessions, through t-6) times the slope's state (its 126-session change over the deviation of such changes plus half its z-score, over 720 sessions, from yields known by t): banks only (SIC2 60).

Family MA, catalogue idea MA56; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **1.34** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 1.35 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 1.30 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 79% / 10% / 51% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.44 |
| IC t-stat (Newey-West, 10 lags) | 0.62 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 0.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.59 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.08 |
| Sharpe, net, traded one session later | 1.07 |
| Sharpe, net of the cost model ($100M) | 0.56 |
| annual return, net of 5 bps | 3.11% |
| daily turnover | 4.1% |
| cost-model cost a year | 2.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.10% / 3.79% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.56.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.34 | 1.23 |
| best-gross half-life | 20 | 60 |
| Sharpe, gross, unsmoothed | 0.35 | 0.49 |
| residual Sharpe after momentum and reversal | 1.35 | 1.33 |
| Sharpe, gross, returns clipped at ±30% | 1.30 | 1.17 |
| rank IC x 100 | 0.05 | 0.07 |
| IC t-stat | 0.62 | 0.70 |
| P&L t-stat, gross, unsmoothed | 0.59 | 0.58 |
| Sharpe, gross, best-net half-life | 1.34 | 1.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.08 | 1.10 |
| best-net half-life | 20 | 60 |
| style R² | 0.05 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 1.34 | **1.35** | 0.01 | -0.05 | 0.00 |
| unsmoothed (h0) | 0.35 | 0.36 | 0.02 | -0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.10 | -0.00 | -0.13 | 0.03 | -0.03 | 0.03 | 0.12 | 0.05 | -0.02 | 0.10 | -0.03 | -0.02 | -0.04 | -0.02 | 0.05 | 1.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.04 | 0.35 | 0.11% | 0.69% | 5.5% |
| 2 | 0.06 | 0.37 | 0.18% | 0.68% | 5.4% |
| 5 | 0.22 | 0.53 | 0.67% | 0.68% | 5.4% |
| 10 | 0.76 | 1.02 | 2.27% | 0.54% | 4.3% |
| 20 | 1.08 | 1.34 | 3.11% | 0.52% | 4.1% |
| 40 | 1.02 | 1.26 | 2.94% | 0.42% | 3.4% |
| 60 | 1.07 | 1.30 | 3.12% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.05 | 0.04 | 0.02 | 0.03 | 0.02 | 0.06 | 0.09 | 0.09 | 0.11 | 0.14 | 0.14 | 0.15 | 0.15 | 0.15 | 0.12 | 0.09 | 0.08 | 0.09 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.07 | 1.14 | 0.89 | 0.36 | 0.08 | 1.14 | 0.89 |
| 2023 | 0.03 | 1.51 | 1.24 | 0.35 | 0.01 | 1.51 | 1.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 1.34

- Top 1% of name-days: 79% of the gross P&L (10% of the absolute contributions); top 10 names: 51%.
- Returns clipped at ±30%: gross Sharpe 1.30 (return a year 3.52% against 3.88%).
- Against the market: long side -0.10% a year (Sharpe -0.01), short side 3.79% (Sharpe 0.39; positive = its names lagged the market); long share -3%. Raw: long 1.03%, short 2.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 93% | 3.61% | 1.44 | 0.53 |
| mid | -6% | -0.25% | -0.13 | 0.29 |
| high | 13% | 0.52% | 0.27 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SI@2019-11-07 | SI | -1.347% | -34.7% | 80 |
| LOB@2015-07-23 | LOB | 0.954% | 24.6% | 57 |
| HMST@2012-02-10 | HMST | 0.657% | 16.9% | 461 |
| ALLY@2014-04-10 | ALLY | 0.613% | 15.8% | 501 |
| SFBS@2014-05-14 | SFBS | 0.578% | 14.9% | 501 |
| SIVB@2004-01-02 |  | 0.535% | 13.8% | 314 |
| PPBI@2004-01-02 | PPBI | 0.503% | 13.0% | 501 |
| BANR@2004-01-02 | BANR | -0.502% | -12.9% | 501 |
| TRMK@2004-01-02 | TRMK | -0.494% | -12.7% | 501 |
| FCBP@2004-01-02 |  | 0.493% | 12.7% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-24 | SI@2019-11-07 | SI | 0.01835 | 52.2% | 0.9583% | 12.4% |  |
| 2023-03-02 | SI@2019-11-07 | SI | 0.01497 | -57.7% | -0.8640% | -11.2% |  |
| 2023-03-09 | SI@2019-11-07 | SI | 0.01887 | -42.2% | -0.7957% | -10.3% |  |
| 2022-10-21 | SIVB@2004-01-02 | SIVB | -0.02910 | -23.9% | 0.6969% | 9.0% |  |
| 2023-03-09 | SIVB@2004-01-02 | SIVB | -0.01137 | -60.4% | 0.6870% | 8.9% |  |
| 2023-03-10 | SIVB@2004-01-02 |  | -0.01061 | -55.0% | 0.5834% | 7.6% |  |
| 2023-12-14 | LOB@2015-07-23 | LOB | 0.04633 | 10.9% | 0.5059% | 6.6% |  |
| 2023-03-13 | KEY@2004-01-02 | KEY | 0.01517 | -27.3% | -0.4147% | -5.4% |  |
| 2023-07-21 | SFBS@2014-05-14 | SFBS | -0.01950 | 20.0% | -0.3896% | -5.1% |  |
| 2022-07-22 | SIVB@2004-01-02 | SIVB | 0.02211 | -17.2% | -0.3792% | -4.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.35

- Top 1% of name-days: 55% of the gross P&L (10% of the absolute contributions); top 10 names: 113%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.95% against 1.05%).
- Against the market: long side -1.48% a year (Sharpe -0.15), short side 2.35% (Sharpe 0.24; positive = its names lagged the market); long share -168%. Raw: long -0.34%, short 1.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 101% | 1.06% | 0.41 | 0.52 |
| mid | -44% | -0.46% | -0.23 | 0.29 |
| high | 42% | 0.45% | 0.19 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SI@2019-11-07 | SI | -1.288% | -122.5% | 80 |
| FCBP@2004-01-02 |  | 0.629% | 59.8% | 501 |
| BOKF@2004-01-02 | BOKF | 0.529% | 50.3% | 501 |
| HMST@2012-02-10 | HMST | 0.512% | 48.7% | 461 |
| SASR@2004-01-02 | SASR | 0.475% | 45.1% | 501 |
| BANR@2004-01-02 | BANR | -0.436% | -41.5% | 501 |
| VBTX@2014-10-09 | VBTX | 0.399% | 37.9% | 501 |
| ONB@2004-01-02 | ONB | -0.396% | -37.7% | 501 |
| CADE@2017-04-13 | CADE | 0.387% | 36.8% | 501 |
| EGBN@2004-01-02 | EGBN | 0.375% | 35.6% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-02 | SI@2019-11-07 | SI | 0.02198 | -57.7% | -1.2690% | -60.7% |  |
| 2023-03-09 | SI@2019-11-07 | SI | 0.02228 | -42.2% | -0.9395% | -44.9% |  |
| 2023-03-24 | SI@2019-11-07 | SI | 0.01735 | 52.2% | 0.9060% | 43.3% |  |
| 2022-10-21 | SIVB@2004-01-02 | SIVB | -0.02887 | -23.9% | 0.6913% | 33.1% |  |
| 2023-01-05 | SI@2019-11-07 | SI | -0.01502 | -42.7% | 0.6421% | 30.7% |  |
| 2023-02-15 | SI@2019-11-07 | SI | 0.02154 | 28.6% | 0.6155% | 29.4% |  |
| 2023-02-16 | SI@2019-11-07 | SI | 0.02154 | -22.3% | -0.4797% | -22.9% |  |
| 2023-03-20 | NYB@2004-01-02 | NYCB | 0.01442 | 31.7% | 0.4564% | 21.8% |  |
| 2022-07-22 | SIVB@2004-01-02 | SIVB | -0.02513 | -17.2% | 0.4311% | 20.6% |  |
| 2023-01-04 | SI@2019-11-07 | SI | -0.01516 | 27.1% | -0.4110% | -19.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | -0.09 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **5,496**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
