# r2_in76_owner_skill__hi

IN76: follow the insiders whose past trades worked. Owner-days of discretionary purchases and sales of at least $10,000 by officers and directors (people), first trade at most 63 sessions before K; the owner's record: owner x company x month events (sign of the net value known at each owner-day's K), out = sign x CAR(K+1, K+h) / (sigma63 sqrt(h)) usable from K+h+1, kept for 780 sessions; SKILL = sum out / (n + 5) at any company, SZ = its z-score over owners with n >= 3 usable events, h = 63; x = sign x size where SZ > 1 (the best records only); score DEC(x, 60).

Family IN, catalogue idea IN76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.14** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.10 / 0.10 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.11 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -173% / 43% / 17% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.52 |
| IC t-stat (Newey-West, 10 lags) | 1.84 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0030 / -1.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.48 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.27 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | -0.57% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.29% / -0.22% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.14 | 0.16 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.14 | 0.16 |
| residual Sharpe after momentum and reversal | 0.10 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.11 | 0.11 |
| rank IC x 100 | 0.27 | 0.26 |
| IC t-stat | 1.84 | 1.76 |
| P&L t-stat, gross, unsmoothed | 0.48 | 0.53 |
| Sharpe, gross, best-net half-life | 0.04 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.17 |
| best-net half-life | 20 | 20 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.14 | **0.10** | 0.03 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.14 | 0.10 | 0.03 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.01 | 0.08 | -0.06 | 0.04 | -0.03 | 0.04 | 0.02 | 0.04 | -0.04 | 0.01 | 0.03 | 0.02 | 0.04 | 0.02 | 0.03 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 0.14 | -0.70% | 0.81% | 6.5% |
| 2 | -0.31 | 0.02 | -0.79% | 0.60% | 4.8% |
| 5 | -0.30 | 0.01 | -0.75% | 0.52% | 4.1% |
| 10 | -0.26 | 0.03 | -0.65% | 0.46% | 3.7% |
| 20 | -0.25 | 0.04 | -0.57% | 0.40% | 3.2% |
| 40 | -0.28 | -0.00 | -0.60% | 0.34% | 2.7% |
| 60 | -0.33 | -0.05 | -0.65% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.23 | 0.25 | 0.29 | 0.27 | 0.28 | 0.33 | 0.32 | 0.32 | 0.32 | 0.36 | 0.34 | 0.36 | 0.35 | 0.34 | 0.33 | 0.31 | 0.33 | 0.37 | 0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.75 | 0.23 | -0.21 | 0.23 | -0.21 | -0.22 | -0.50 |
| 2013 | -0.13 | 0.10 | -0.41 | 0.10 | -0.41 | 0.60 | 0.27 |
| 2014 | 0.59 | -1.46 | -1.96 | -1.46 | -1.96 | -1.81 | -2.12 |
| 2015 | 0.75 | -1.54 | -1.98 | -1.54 | -1.98 | -0.99 | -1.28 |
| 2016 | 0.05 | 2.21 | 1.83 | 2.21 | 1.83 | 1.55 | 1.29 |
| 2017 | -0.22 | 1.03 | 0.54 | 1.03 | 0.54 | 1.12 | 0.79 |
| 2018 | 0.13 | -0.02 | -0.46 | -0.02 | -0.46 | -0.63 | -0.93 |
| 2019 | 0.25 | 0.08 | -0.36 | 0.08 | -0.36 | -0.16 | -0.48 |
| 2020 | 0.71 | 0.92 | 0.62 | 0.92 | 0.62 | 1.03 | 0.81 |
| 2021 | -0.18 | -1.30 | -1.73 | -1.30 | -1.73 | -1.06 | -1.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.14

- Top 1% of name-days: -173% of the gross P&L (43% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.27% against 0.37%).
- Against the market: long side 0.45% a year (Sharpe 0.24), short side -0.10% (Sharpe -0.04; positive = its names lagged the market); long share 130%. Raw: long 8.33%, short -7.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 261% | 0.96% | 0.56 | 0.34 |
| mid | -89% | -0.33% | -0.19 | 0.32 |
| high | -72% | -0.26% | -0.16 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KOD@2018-10-04 | KOD | 0.222% | 60.7% | 504 |
| ALGN@2004-01-02 | ALGN | -0.184% | -50.3% | 2517 |
| FFIN@2004-01-02 | FFIN | 0.133% | 36.5% | 2517 |
| GPRE@2006-03-15 | GPRE | 0.132% | 36.2% | 1869 |
| SHAK@2015-01-30 | SHAK | -0.127% | -34.8% | 1491 |
| CADE@2017-04-13 | CADE | 0.127% | 34.7% | 775 |
| ONNN@2004-01-02 | ON | -0.125% | -34.1% | 2517 |
| BYD@2004-01-02 | BYD | -0.125% | -34.1% | 2517 |
| SM@2004-01-02 | SM | 0.122% | 33.3% | 2307 |
| CASH@2005-01-12 | CASH | -0.115% | -31.4% | 1258 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-02-19 | ENPH@2012-03-30 | ENPH | 0.01665 | 42.4% | 0.7066% | 19.4% |  |
| 2020-03-19 | IMAX@2004-01-02 | IMAX | 0.01119 | 59.3% | 0.6634% | 18.2% |  |
| 2012-07-10 | MAKO@2008-02-14 | MAKO | 0.01492 | -43.1% | -0.6425% | -17.6% |  |
| 2020-03-09 | GPRE@2006-03-15 | GPRE | -0.01431 | -43.2% | 0.6176% | 16.9% |  |
| 2020-03-19 | PFGC@2015-10-01 | PFGC | 0.01006 | 59.1% | 0.5945% | 16.3% |  |
| 2020-10-22 | ALGN@2004-01-02 | ALGN | -0.01634 | 35.0% | -0.5713% | -15.7% |  |
| 2019-08-08 | GTT@2013-06-17 | GTT | -0.01221 | -46.3% | 0.5659% | 15.5% |  |
| 2020-02-05 | PBYI@2012-10-19 | PBYI | -0.01475 | 37.7% | -0.5557% | -15.2% |  |
| 2020-03-16 | PENN@2004-01-02 | PENN | 0.01087 | -44.8% | -0.4867% | -13.3% |  |
| 2020-03-18 | SKYW@2004-01-02 | SKYW | 0.01028 | -44.8% | -0.4606% | -12.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.16 | 0.51 |

## Trials

Trials in this window, every evaluation counted: **87,411**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
