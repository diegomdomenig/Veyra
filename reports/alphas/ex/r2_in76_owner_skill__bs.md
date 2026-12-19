# r2_in76_owner_skill__bs

IN76: follow the insiders whose past trades worked. Owner-days of discretionary purchases and sales of at least $10,000 by officers and directors (people), first trade at most 63 sessions before K; the owner's record: owner x company x month events (sign of the net value known at each owner-day's K), out = sign x CAR(K+1, K+h) / (sigma63 sqrt(h)) usable from K+h+1, kept for 780 sessions; SKILL = sum out / (n + 5) at any company, SZ = its z-score over owners with n >= 3 usable events, h = 63; purchases scored on the purchase record, sales on the sale record (variant b); x = sign x max(SZ, 0) x size (LB(dpV) for purchases, 0.5 + frac_sold for sales); score DEC(x, 60).

Family IN, catalogue idea IN76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.19** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.25 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.18 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 18% / 25% / -168% |
| rank IC (1 session ahead), mean | 0.0065 |
| IC information ratio, annualised | 1.38 |
| IC t-stat (Newey-West, 10 lags) | 4.69 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 92% |
| event IC (scored names only), mean / t-stat | -0.0026 / -1.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.62 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.44 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | -0.41% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / -0.14% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.19 | 0.21 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.19 | 0.21 |
| residual Sharpe after momentum and reversal | 0.25 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.18 | 0.17 |
| rank IC x 100 | 0.65 | 0.41 |
| IC t-stat | 4.69 | 3.69 |
| P&L t-stat, gross, unsmoothed | 0.62 | 0.69 |
| Sharpe, gross, best-net half-life | 0.17 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.19 |
| best-net half-life | 10 | 10 |
| style R² | 0.04 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.19 | **0.25** | -0.02 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.19 | 0.25 | -0.02 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.07 | 0.04 | -0.02 | -0.02 | 0.03 | -0.09 | 0.02 | -0.04 | -0.05 | 0.09 | 0.10 | 0.02 | 0.13 | -0.01 | 0.04 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.44 | 0.19 | -0.63% | 0.66% | 5.2% |
| 2 | -0.38 | 0.15 | -0.54% | 0.50% | 4.0% |
| 5 | -0.32 | 0.17 | -0.46% | 0.44% | 3.5% |
| 10 | -0.30 | 0.17 | -0.41% | 0.39% | 3.1% |
| 20 | -0.33 | 0.11 | -0.44% | 0.34% | 2.7% |
| 40 | -0.43 | -0.00 | -0.55% | 0.30% | 2.3% |
| 60 | -0.52 | -0.10 | -0.64% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.65 | 0.64 | 0.64 | 0.64 | 0.66 | 0.66 | 0.68 | 0.67 | 0.65 | 0.66 | 0.65 | 0.65 | 0.67 | 0.64 | 0.61 | 0.63 | 0.63 | 0.65 | 0.66 | 0.64 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.72 | 1.33 | 0.66 | 1.33 | 0.66 | 0.98 | 0.51 |
| 2013 | 0.68 | 1.25 | 0.46 | 1.25 | 0.46 | 1.18 | 0.63 |
| 2014 | 0.98 | 0.11 | -0.62 | 0.11 | -0.62 | -0.14 | -0.65 |
| 2015 | 1.07 | -1.35 | -2.00 | -1.35 | -2.00 | -1.14 | -1.58 |
| 2016 | 0.26 | 1.93 | 1.34 | 1.93 | 1.34 | 1.71 | 1.27 |
| 2017 | 0.36 | 0.63 | -0.05 | 0.63 | -0.05 | 0.32 | -0.15 |
| 2018 | 0.49 | -1.39 | -2.00 | -1.39 | -2.00 | -0.84 | -1.30 |
| 2019 | 0.58 | 0.50 | -0.12 | 0.50 | -0.12 | 0.12 | -0.33 |
| 2020 | 0.69 | -0.22 | -0.76 | -0.22 | -0.76 | -0.18 | -0.61 |
| 2021 | 0.61 | -0.49 | -1.08 | -0.49 | -1.08 | -0.11 | -0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.19

- Top 1% of name-days: 18% of the gross P&L (25% of the absolute contributions); top 10 names: -168%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.25% against 0.28%).
- Against the market: long side 0.28% a year (Sharpe 0.28), short side -0.00% (Sharpe -0.00; positive = its names lagged the market); long share 101%. Raw: long 8.15%, short -7.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.10% | 0.11 | 0.32 |
| mid | 22% | 0.06% | 0.06 | 0.33 |
| high | 41% | 0.11% | 0.12 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNAP@2017-03-02 | SNAP | -0.102% | -37.1% | 967 |
| ASF@2004-01-02 | NSP | -0.087% | -31.5% | 2517 |
| KFRC@2004-01-02 | KFRC | -0.077% | -27.9% | 2517 |
| FFIN@2004-01-02 | FFIN | 0.076% | 27.5% | 2517 |
| BYD@2004-01-02 | BYD | -0.072% | -26.2% | 2517 |
| MNK@2013-07-01 | MNK | -0.071% | -25.6% | 1302 |
| PANL@2004-01-02 | OLED | -0.069% | -24.9% | 2517 |
| BLUE@2013-06-19 | BLUE | 0.066% | 24.0% | 1868 |
| URI@2004-01-02 | URI | -0.065% | -23.4% | 2517 |
| COI@2004-01-02 | CCOI | -0.063% | -22.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00414 | -64.1% | -0.2654% | -9.6% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | -0.00381 | 69.1% | -0.2635% | -9.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00300 | -87.3% | 0.2619% | 9.5% | yes |
| 2019-10-30 | QUAD@2010-07-06 | QUAD | -0.00439 | -57.0% | 0.2502% | 9.1% |  |
| 2021-03-01 | ATNX@2017-06-14 | ATNX | 0.00420 | -54.9% | -0.2307% | -8.4% |  |
| 2016-02-05 | DATA@2013-05-17 | DATA | -0.00433 | -49.4% | 0.2142% | 7.8% |  |
| 2020-03-17 | DBD@2004-01-02 | DBD | 0.00418 | 49.4% | 0.2065% | 7.5% |  |
| 2021-02-23 | WKHS@2016-01-07 | WKHS | -0.00434 | -47.5% | 0.2060% | 7.5% |  |
| 2020-03-09 | GPRE@2006-03-15 | GPRE | -0.00460 | -43.2% | 0.1983% | 7.2% |  |
| 2018-10-31 | OMI@2004-01-02 | OMI | -0.00435 | -44.4% | 0.1929% | 7.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.62 | 0.46 | 0.81 |

## Trials

Trials in this window, every evaluation counted: **87,089**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
