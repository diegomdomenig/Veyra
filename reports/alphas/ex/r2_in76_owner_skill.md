# r2_in76_owner_skill

IN76: follow the insiders whose past trades worked. Owner-days of discretionary purchases and sales of at least $10,000 by officers and directors (people), first trade at most 63 sessions before K; the owner's record: owner x company x month events (sign of the net value known at each owner-day's K), out = sign x CAR(K+1, K+h) / (sigma63 sqrt(h)) usable from K+h+1, kept for 780 sessions; SKILL = sum out / (n + 5) at any company, SZ = its z-score over owners with n >= 3 usable events, h = 63; x = sign x max(SZ, 0) x size (LB(dpV) for purchases, 0.5 + frac_sold for sales); score DEC(x, 60).

Family IN, catalogue idea IN76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.44 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.37 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 215% / 24% / -54% |
| rank IC (1 session ahead), mean | 0.0055 |
| IC information ratio, annualised | 1.19 |
| IC t-stat (Newey-West, 10 lags) | 4.03 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | -0.0021 / -1.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.24 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.26 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | -0.29% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.51% / -0.14% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.45 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.38 | 0.45 |
| residual Sharpe after momentum and reversal | 0.44 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.41 |
| rank IC x 100 | 0.55 | 0.33 |
| IC t-stat | 4.03 | 2.93 |
| P&L t-stat, gross, unsmoothed | 1.24 | 1.45 |
| Sharpe, gross, best-net half-life | 0.26 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.00 |
| best-net half-life | 10 | 5 |
| style R² | 0.07 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.38 | **0.44** | -0.05 | 0.00 | 0.03 |
| unsmoothed (h0) | 0.38 | 0.44 | -0.05 | 0.00 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.08 | 0.02 | -0.02 | 0.00 | 0.04 | -0.17 | 0.00 | -0.10 | -0.07 | 0.14 | 0.14 | 0.09 | 0.17 | -0.06 | 0.07 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.26 | 0.38 | -0.37% | 0.68% | 5.4% |
| 2 | -0.24 | 0.29 | -0.35% | 0.52% | 4.1% |
| 5 | -0.21 | 0.29 | -0.30% | 0.45% | 3.6% |
| 10 | -0.21 | 0.26 | -0.29% | 0.41% | 3.2% |
| 20 | -0.28 | 0.17 | -0.37% | 0.35% | 2.8% |
| 40 | -0.42 | 0.01 | -0.54% | 0.30% | 2.4% |
| 60 | -0.51 | -0.09 | -0.64% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.55 | 0.54 | 0.54 | 0.54 | 0.57 | 0.56 | 0.58 | 0.56 | 0.55 | 0.56 | 0.56 | 0.55 | 0.58 | 0.56 | 0.54 | 0.55 | 0.55 | 0.58 | 0.57 | 0.57 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | 1.46 | 0.80 | 1.46 | 0.80 | 1.01 | 0.54 |
| 2013 | 0.70 | 0.89 | 0.09 | 0.89 | 0.09 | 0.82 | 0.26 |
| 2014 | 0.86 | 0.20 | -0.62 | 0.20 | -0.62 | 0.01 | -0.56 |
| 2015 | 1.02 | -1.52 | -2.23 | -1.52 | -2.23 | -1.37 | -1.85 |
| 2016 | 0.12 | 2.14 | 1.57 | 2.14 | 1.57 | 2.03 | 1.58 |
| 2017 | 0.28 | 0.73 | 0.06 | 0.73 | 0.06 | 0.50 | 0.03 |
| 2018 | 0.51 | -1.40 | -2.02 | -1.40 | -2.02 | -1.19 | -1.66 |
| 2019 | 0.74 | 0.99 | 0.35 | 0.99 | 0.35 | 0.37 | -0.10 |
| 2020 | 0.53 | 0.26 | -0.28 | 0.26 | -0.28 | 0.14 | -0.27 |
| 2021 | 0.28 | -0.10 | -0.72 | -0.10 | -0.72 | 0.29 | -0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.38

- Top 1% of name-days: 215% of the gross P&L (24% of the absolute contributions); top 10 names: -54%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.52% against 0.55%).
- Against the market: long side 0.55% a year (Sharpe 0.48), short side 0.00% (Sharpe 0.00; positive = its names lagged the market); long share 99%. Raw: long 8.42%, short -7.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.18% | 0.20 | 0.32 |
| mid | 25% | 0.14% | 0.13 | 0.33 |
| high | 42% | 0.23% | 0.26 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNAP@2017-03-02 | SNAP | -0.094% | -17.0% | 967 |
| ASF@2004-01-02 | NSP | -0.083% | -15.0% | 2517 |
| KFRC@2004-01-02 | KFRC | -0.074% | -13.3% | 2517 |
| FFIN@2004-01-02 | FFIN | 0.072% | 13.0% | 2517 |
| KOD@2018-10-04 | KOD | 0.070% | 12.7% | 504 |
| MNK@2013-07-01 | MNK | -0.065% | -11.7% | 1302 |
| PANL@2004-01-02 | OLED | -0.064% | -11.5% | 2517 |
| Z@2011-07-20 | Z | -0.063% | -11.4% | 2391 |
| BLUE@2013-06-19 | BLUE | 0.062% | 11.1% | 1868 |
| ALGN@2004-01-02 | ALGN | -0.061% | -11.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00287 | -87.3% | 0.2506% | 4.5% | yes |
| 2020-03-09 | CLR@2007-05-15 | CLR | -0.00453 | -52.5% | 0.2379% | 4.3% |  |
| 2019-10-30 | QUAD@2010-07-06 | QUAD | -0.00417 | -57.0% | 0.2374% | 4.3% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00366 | -64.1% | -0.2345% | -4.2% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | -0.00334 | 69.1% | -0.2307% | -4.2% |  |
| 2020-03-19 | IMAX@2004-01-02 | IMAX | 0.00386 | 59.3% | 0.2292% | 4.1% |  |
| 2021-03-01 | ATNX@2017-06-14 | ATNX | 0.00395 | -54.9% | -0.2167% | -3.9% |  |
| 2016-02-05 | DATA@2013-05-17 | DATA | -0.00408 | -49.4% | 0.2018% | 3.6% |  |
| 2018-10-31 | OMI@2004-01-02 | OMI | -0.00435 | -44.4% | 0.1932% | 3.5% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | 0.00483 | 38.4% | 0.1855% | 3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.36 | 0.72 |

## Trials

Trials in this window, every evaluation counted: **86,991**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
