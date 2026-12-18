# r2_fs29_cover_vs_bs_gap__dec01

Decrease leg with threshold X < -0.1%.

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.72 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.67 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 256% / 20% / 70% |
| rank IC (1 session ahead), mean | -0.0045 |
| IC information ratio, annualised | -1.00 |
| IC t-stat (Newey-West, 10 lags) | -3.22 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 84% |
| event IC (scored names only), mean / t-stat | 0.0029 / 0.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.89 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.29% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.52% / -0.62% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.47 |
| best-gross half-life | 0 | 10 |
| Sharpe, gross, unsmoothed | 0.65 | 0.41 |
| residual Sharpe after momentum and reversal | 0.72 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.50 |
| rank IC x 100 | -0.45 | -0.07 |
| IC t-stat | -3.22 | -0.54 |
| P&L t-stat, gross, unsmoothed | 1.89 | 1.24 |
| Sharpe, gross, best-net half-life | 0.53 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.14 |
| best-net half-life | 20 | 20 |
| style R² | 0.25 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.65 | **0.72** | -0.11 | 0.02 | 0.05 |
| unsmoothed (h0) | 0.65 | 0.72 | -0.11 | 0.02 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.03 | -0.21 | 0.02 | -0.00 | 0.03 | -0.32 | -0.00 | -0.30 | 0.04 | 0.22 | 0.26 | 0.35 | 0.26 | -0.24 | 0.25 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | 0.65 | -0.74% | 1.94% | 15.4% |
| 2 | -0.40 | 0.50 | -0.83% | 1.64% | 13.0% |
| 5 | -0.21 | 0.61 | -0.42% | 1.39% | 11.0% |
| 10 | 0.01 | 0.64 | 0.02% | 0.88% | 7.0% |
| 20 | 0.16 | 0.53 | 0.29% | 0.39% | 3.1% |
| 40 | 0.02 | 0.36 | 0.03% | 0.34% | 2.7% |
| 60 | -0.09 | 0.25 | -0.16% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.45 | -0.44 | -0.47 | -0.48 | -0.52 | -0.51 | -0.50 | -0.48 | -0.51 | -0.50 | -0.57 | -0.60 | -0.58 | -0.62 | -0.64 | -0.68 | -0.65 | -0.63 | -0.64 | -0.68 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.77 | 1.29 | 0.29 | 1.29 | 0.29 | 0.03 | -0.41 |
| 2013 | -0.34 | -0.12 | -1.44 | -0.12 | -1.44 | 0.60 | 0.14 |
| 2014 | -0.60 | -0.36 | -1.57 | -0.36 | -1.57 | 0.10 | -0.38 |
| 2015 | -0.57 | 1.66 | 0.82 | 1.66 | 0.82 | 0.23 | -0.12 |
| 2016 | 0.40 | 1.58 | 0.42 | 1.58 | 0.42 | 2.96 | 2.60 |
| 2017 | -0.71 | -0.39 | -1.72 | -0.39 | -1.72 | -0.12 | -0.55 |
| 2018 | 0.04 | 0.20 | -0.90 | 0.20 | -0.90 | 0.24 | -0.18 |
| 2019 | -0.73 | -0.12 | -1.24 | -0.12 | -1.24 | 0.45 | 0.12 |
| 2020 | -0.25 | 0.84 | 0.07 | 0.84 | 0.07 | -0.68 | -0.97 |
| 2021 | -0.97 | 1.10 | 0.32 | 1.10 | 0.32 | 1.55 | 1.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.65

- Top 1% of name-days: 256% of the gross P&L (20% of the absolute contributions); top 10 names: 70%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 1.46% against 1.44%).
- Against the market: long side 1.79% a year (Sharpe 0.76), short side -0.36% (Sharpe -0.20; positive = its names lagged the market); long share 125%. Raw: long 9.66%, short -8.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.06% | 0.04 | 0.28 |
| mid | 37% | 0.54% | 0.38 | 0.32 |
| high | 59% | 0.85% | 0.59 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LAKE@2004-01-02 | LAKE | 0.204% | 14.1% | 258 |
| WRLD@2004-01-02 | WRLD | 0.128% | 8.8% | 1346 |
| KFY@2004-01-02 | KFY | 0.125% | 8.7% | 1678 |
| LOW@2004-01-02 | LOW | 0.116% | 8.0% | 1636 |
| LRCX@2004-01-02 | LRCX | 0.112% | 7.7% | 1684 |
| SGMS@2004-01-02 | SGMS | 0.109% | 7.6% | 1043 |
| FLEX@2004-01-02 | FLEX | 0.108% | 7.4% | 1677 |
| GPS@2004-01-02 | GPS | 0.104% | 7.2% | 1689 |
| TTC@2004-01-02 | TTC | -0.103% | -7.2% | 1683 |
| BOFI@2005-03-15 | AX | 0.103% | 7.1% | 1423 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-10-22 | GPS@2004-01-02 | GPS | 0.07098 | 13.6% | 0.9687% | 6.7% |  |
| 2015-01-12 | TKMR@2010-11-15 | TKMR | 0.01147 | 57.2% | 0.6563% | 4.5% |  |
| 2020-07-29 | SGMS@2004-01-02 | SGMS | 0.07857 | 7.5% | 0.5879% | 4.1% |  |
| 2012-10-26 | DV@2004-01-02 | DV | 0.02242 | 24.9% | 0.5588% | 3.9% |  |
| 2020-09-14 | SGMS@2004-01-02 | SGMS | 0.01369 | 39.3% | 0.5384% | 3.7% |  |
| 2015-10-14 | BOFI@2005-03-15 | BOFI | -0.01690 | -30.2% | 0.5102% | 3.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00366 | 134.8% | -0.4933% | -3.4% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | 0.00809 | 59.9% | 0.4848% | 3.4% |  |
| 2012-02-01 | OVTI@2004-01-02 | OVTI | 0.04701 | 10.2% | 0.4804% | 3.3% |  |
| 2021-02-08 | LAKE@2004-01-02 | LAKE | 0.03592 | 13.4% | 0.4802% | 3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.53 | -0.33 | -0.29 |

## Trials

Trials in this window, every evaluation counted: **11,272**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
