# r2_in76_owner_skill__d120

IN76: follow the insiders whose past trades worked. Owner-days of discretionary purchases and sales of at least $10,000 by officers and directors (people), first trade at most 63 sessions before K; the owner's record: owner x company x month events (sign of the net value known at each owner-day's K), out = sign x CAR(K+1, K+h) / (sigma63 sqrt(h)) usable from K+h+1, kept for 780 sessions; SKILL = sum out / (n + 5) at any company, SZ = its z-score over owners with n >= 3 usable events, h = 63; x = sign x max(SZ, 0) x size (LB(dpV) for purchases, 0.5 + frac_sold for sales); score DEC(x, 120) (long hold).

Family IN, catalogue idea IN76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.23** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.28 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.18 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 280% / 20% / -91% |
| rank IC (1 session ahead), mean | 0.0054 |
| IC information ratio, annualised | 1.36 |
| IC t-stat (Newey-West, 10 lags) | 4.58 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 85% |
| event IC (scored names only), mean / t-stat | -0.0022 / -1.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.71 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -0.70 |
| annual return, net of 5 bps | -0.40% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.34% / -0.16% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | 0.25 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.23 | 0.25 |
| residual Sharpe after momentum and reversal | 0.28 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.18 | 0.18 |
| rank IC x 100 | 0.54 | 0.29 |
| IC t-stat | 4.58 | 2.95 |
| P&L t-stat, gross, unsmoothed | 0.71 | 0.75 |
| Sharpe, gross, best-net half-life | 0.15 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | -0.17 |
| best-net half-life | 5 | 5 |
| style R² | 0.07 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.23 | **0.28** | -0.05 | 0.01 | 0.03 |
| unsmoothed (h0) | 0.23 | 0.28 | -0.05 | 0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.06 | 0.06 | -0.04 | 0.00 | 0.08 | -0.15 | -0.03 | -0.10 | -0.05 | 0.15 | 0.13 | 0.08 | 0.16 | -0.05 | 0.07 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | 0.23 | -0.41% | 0.43% | 3.4% |
| 2 | -0.34 | 0.16 | -0.41% | 0.36% | 2.8% |
| 5 | -0.33 | 0.15 | -0.40% | 0.33% | 2.6% |
| 10 | -0.35 | 0.10 | -0.43% | 0.31% | 2.4% |
| 20 | -0.44 | -0.00 | -0.54% | 0.28% | 2.3% |
| 40 | -0.52 | -0.10 | -0.63% | 0.26% | 2.1% |
| 60 | -0.56 | -0.14 | -0.67% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.54 | 0.54 | 0.54 | 0.53 | 0.55 | 0.52 | 0.52 | 0.52 | 0.50 | 0.51 | 0.50 | 0.51 | 0.54 | 0.52 | 0.52 | 0.52 | 0.52 | 0.54 | 0.54 | 0.52 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.60 | 1.01 | 0.45 | 1.01 | 0.45 | 0.84 | 0.38 |
| 2013 | 0.88 | 1.56 | 0.92 | 1.56 | 0.92 | 1.63 | 1.08 |
| 2014 | 0.75 | -0.67 | -1.31 | -0.67 | -1.31 | -0.92 | -1.46 |
| 2015 | 0.71 | -1.29 | -1.85 | -1.29 | -1.85 | -1.49 | -1.95 |
| 2016 | 0.29 | 1.24 | 0.68 | 1.24 | 0.68 | 1.13 | 0.66 |
| 2017 | -0.02 | 0.27 | -0.30 | 0.27 | -0.30 | 0.38 | -0.10 |
| 2018 | 0.54 | -0.48 | -1.08 | -0.48 | -1.08 | -0.59 | -1.11 |
| 2019 | 0.61 | 0.26 | -0.30 | 0.26 | -0.30 | 0.08 | -0.40 |
| 2020 | 0.60 | 0.14 | -0.35 | 0.14 | -0.35 | 0.22 | -0.19 |
| 2021 | 0.44 | 0.27 | -0.32 | 0.27 | -0.32 | 0.19 | -0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.23

- Top 1% of name-days: 280% of the gross P&L (20% of the absolute contributions); top 10 names: -91%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.22% against 0.27%).
- Against the market: long side 0.40% a year (Sharpe 0.41), short side -0.12% (Sharpe -0.10; positive = its names lagged the market); long share 142%. Raw: long 8.27%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.00% | -0.00 | 0.32 |
| mid | 71% | 0.19% | 0.23 | 0.33 |
| high | 30% | 0.08% | 0.12 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNAP@2017-03-02 | SNAP | -0.075% | -27.3% | 967 |
| KFRC@2004-01-02 | KFRC | -0.061% | -22.3% | 2517 |
| ASF@2004-01-02 | NSP | -0.060% | -21.9% | 2517 |
| SM@2004-01-02 | SM | 0.060% | 21.8% | 2307 |
| MNK@2013-07-01 | MNK | -0.059% | -21.6% | 1302 |
| PANL@2004-01-02 | OLED | -0.055% | -20.1% | 2517 |
| ALGN@2004-01-02 | ALGN | -0.053% | -19.3% | 2517 |
| MW@2004-01-02 | TLRD | 0.053% | 19.2% | 1948 |
| FFIN@2004-01-02 | FFIN | 0.051% | 18.5% | 2517 |
| Z@2011-07-20 | Z | -0.050% | -18.4% | 2391 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00250 | 171.6% | 0.4284% | 15.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00215 | 112.2% | 0.2406% | 8.8% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | -0.00283 | 72.9% | -0.2059% | -7.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00217 | -84.5% | 0.1836% | 6.7% | yes |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00219 | 81.1% | -0.1777% | -6.5% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00207 | 85.2% | -0.1764% | -6.4% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00201 | -87.3% | 0.1757% | 6.4% | yes |
| 2020-03-19 | GIII@2004-01-02 | GIII | -0.00249 | 69.1% | -0.1721% | -6.3% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00262 | -64.1% | -0.1679% | -6.1% |  |
| 2019-10-30 | QUAD@2010-07-06 | QUAD | -0.00288 | -57.0% | 0.1641% | 6.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.47 | 0.62 |

## Trials

Trials in this window, every evaluation counted: **87,579**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
