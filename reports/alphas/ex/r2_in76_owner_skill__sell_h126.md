# r2_in76_owner_skill__sell_h126

IN76: follow the insiders whose past trades worked. Owner-days of discretionary purchases and sales of at least $10,000 by officers and directors (people), first trade at most 63 sessions before K; the owner's record: owner x company x month events (sign of the net value known at each owner-day's K), out = sign x CAR(K+1, K+h) / (sigma63 sqrt(h)) usable from K+h+1, kept for 780 sessions; SKILL = sum out / (n + 5) at any company, SZ = its z-score over owners with n >= 3 usable events, h = 126; x = sign x max(SZ, 0) x size (LB(dpV) for purchases, 0.5 + frac_sold for sales); sales only; score DEC(x, 60).

Family IN, catalogue idea IN76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.63 / 0.63 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.51 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -218% / 24% / -27% |
| rank IC (1 session ahead), mean | 0.0048 |
| IC information ratio, annualised | 1.05 |
| IC t-stat (Newey-West, 10 lags) | 3.47 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | 0.0009 / 0.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.03 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.03 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | 0.12% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.15% / 0.65% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.58 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.59 | 0.58 |
| residual Sharpe after momentum and reversal | 0.63 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.47 |
| rank IC x 100 | 0.48 | 0.31 |
| IC t-stat | 3.47 | 2.70 |
| P&L t-stat, gross, unsmoothed | 2.03 | 1.92 |
| Sharpe, gross, best-net half-life | 0.58 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | 0.15 |
| best-net half-life | 5 | 5 |
| style R² | 0.05 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.59 | **0.63** | 0.01 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.59 | 0.63 | 0.01 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.02 | 0.10 | 0.03 | -0.05 | 0.08 | 0.04 | 0.10 | 0.10 | -0.03 | -0.02 | -0.01 | -0.10 | 0.03 | 0.07 | 0.05 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.03 | 0.59 | -0.04% | 0.61% | 4.9% |
| 2 | 0.05 | 0.57 | 0.07% | 0.47% | 3.7% |
| 5 | 0.09 | 0.58 | 0.12% | 0.41% | 3.3% |
| 10 | 0.09 | 0.56 | 0.12% | 0.37% | 2.9% |
| 20 | 0.01 | 0.47 | 0.02% | 0.33% | 2.6% |
| 40 | -0.11 | 0.33 | -0.14% | 0.28% | 2.2% |
| 60 | -0.20 | 0.24 | -0.23% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.48 | 0.47 | 0.47 | 0.47 | 0.47 | 0.48 | 0.50 | 0.48 | 0.50 | 0.52 | 0.52 | 0.54 | 0.55 | 0.55 | 0.53 | 0.55 | 0.53 | 0.58 | 0.57 | 0.57 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.60 | 1.68 | 1.08 | 1.68 | 1.08 | 1.75 | 1.30 |
| 2013 | 0.55 | 1.45 | 0.68 | 1.45 | 0.68 | 1.48 | 0.88 |
| 2014 | 0.86 | 0.08 | -0.63 | 0.08 | -0.63 | 0.14 | -0.40 |
| 2015 | 1.08 | -0.05 | -0.68 | -0.05 | -0.68 | -0.28 | -0.75 |
| 2016 | 0.35 | 1.72 | 1.05 | 1.72 | 1.05 | 1.04 | 0.55 |
| 2017 | 0.05 | 1.72 | 1.04 | 1.72 | 1.04 | 1.36 | 0.84 |
| 2018 | 0.42 | -0.86 | -1.51 | -0.86 | -1.51 | -0.70 | -1.21 |
| 2019 | 0.17 | 1.19 | 0.49 | 1.19 | 0.49 | 1.00 | 0.48 |
| 2020 | 0.10 | 0.61 | 0.13 | 0.61 | 0.13 | 0.79 | 0.39 |
| 2021 | 0.65 | -1.22 | -1.80 | -1.22 | -1.80 | -0.68 | -1.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.59

- Top 1% of name-days: -218% of the gross P&L (24% of the absolute contributions); top 10 names: -27%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 0.70% against 0.82%).
- Against the market: long side 0.10% a year (Sharpe 0.10), short side 0.73% (Sharpe 0.44; positive = its names lagged the market); long share 12%. Raw: long 7.96%, short -7.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | 0.50% | 0.54 | 0.32 |
| mid | 22% | 0.18% | 0.21 | 0.32 |
| high | 16% | 0.13% | 0.16 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASF@2004-01-02 | NSP | -0.120% | -14.7% | 2517 |
| Z@2011-07-20 | Z | -0.079% | -9.7% | 2391 |
| DALw@2007-04-26 | DAL | -0.074% | -9.0% | 2517 |
| CASH@2005-01-12 | CASH | -0.072% | -8.8% | 1258 |
| GPRE@2006-03-15 | GPRE | 0.072% | 8.8% | 1869 |
| CRVL@2004-01-02 | CRVL | -0.071% | -8.6% | 2517 |
| CLR@2007-05-15 | CLR | 0.066% | 8.1% | 2517 |
| URI@2004-01-02 | URI | -0.066% | -8.0% | 2517 |
| SAVE@2011-05-26 | SAVE | 0.064% | 7.8% | 2412 |
| LQDT@2006-02-23 | LQDT | 0.061% | 7.5% | 1046 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GIII@2004-01-02 | GIII | -0.00611 | 69.1% | -0.4222% | -5.2% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | -0.00597 | -52.5% | 0.3134% | 3.8% |  |
| 2019-10-30 | QUAD@2010-07-06 | QUAD | -0.00493 | -57.0% | 0.2806% | 3.4% |  |
| 2020-03-09 | GPRE@2006-03-15 | GPRE | -0.00597 | -43.2% | 0.2578% | 3.1% |  |
| 2020-03-19 | AIR@2004-01-02 | AIR | -0.00659 | 36.4% | -0.2400% | -2.9% |  |
| 2020-04-22 | SNAP@2017-03-02 | SNAP | -0.00623 | 36.7% | -0.2289% | -2.8% |  |
| 2020-03-18 | GIII@2004-01-02 | GIII | -0.00590 | -38.5% | 0.2272% | 2.8% |  |
| 2020-03-16 | RDUS@2014-06-06 | RDUS | -0.00654 | -34.6% | 0.2260% | 2.8% |  |
| 2020-03-24 | SAVE@2011-05-26 | SAVE | -0.00577 | 37.6% | -0.2170% | -2.6% |  |
| 2020-03-18 | AIR@2004-01-02 | AIR | -0.00643 | -33.8% | 0.2170% | 2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.34 | 0.56 |

## Trials

Trials in this window, every evaluation counted: **87,803**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
