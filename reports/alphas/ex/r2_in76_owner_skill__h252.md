# r2_in76_owner_skill__h252

IN76: follow the insiders whose past trades worked. Owner-days of discretionary purchases and sales of at least $10,000 by officers and directors (people), first trade at most 63 sessions before K; the owner's record: owner x company x month events (sign of the net value known at each owner-day's K), out = sign x CAR(K+1, K+h) / (sigma63 sqrt(h)) usable from K+h+1, kept for 780 sessions; SKILL = sum out / (n + 5) at any company, SZ = its z-score over owners with n >= 3 usable events, h = 252 (variant a, one step past 126); x = sign x max(SZ, 0) x size (LB(dpV) for purchases, 0.5 + frac_sold for sales); score DEC(x, 60).

Family IN, catalogue idea IN76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.30** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.28 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.29 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 60% / 29% / -30% |
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 0.88 |
| IC t-stat (Newey-West, 10 lags) | 3.00 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | -0.0024 / -1.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.85 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.29 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / -0.07% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.27 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.30 | 0.27 |
| residual Sharpe after momentum and reversal | 0.28 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.24 |
| rank IC x 100 | 0.47 | 0.25 |
| IC t-stat | 3.00 | 1.94 |
| P&L t-stat, gross, unsmoothed | 0.85 | 0.80 |
| Sharpe, gross, best-net half-life | 0.29 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.10 |
| best-net half-life | 5 | 5 |
| style R² | 0.05 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.30 | **0.28** | -0.05 | 0.04 | 0.02 |
| unsmoothed (h0) | 0.30 | 0.28 | -0.05 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.09 | 0.04 | 0.01 | -0.02 | 0.12 | -0.11 | -0.04 | 0.05 | -0.07 | 0.06 | 0.04 | 0.04 | 0.08 | 0.03 | 0.05 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.29 | 0.30 | -0.48% | 0.72% | 5.7% |
| 2 | -0.20 | 0.28 | -0.33% | 0.54% | 4.3% |
| 5 | -0.15 | 0.29 | -0.25% | 0.47% | 3.8% |
| 10 | -0.17 | 0.25 | -0.27% | 0.42% | 3.3% |
| 20 | -0.28 | 0.11 | -0.44% | 0.36% | 2.9% |
| 40 | -0.43 | -0.06 | -0.65% | 0.31% | 2.5% |
| 60 | -0.51 | -0.14 | -0.73% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.46 | 0.47 | 0.47 | 0.48 | 0.49 | 0.49 | 0.45 | 0.45 | 0.49 | 0.51 | 0.51 | 0.53 | 0.55 | 0.53 | 0.52 | 0.49 | 0.53 | 0.52 | 0.50 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.57 | 2.19 | 1.58 | 2.19 | 1.58 | 2.20 | 1.75 |
| 2013 | 0.28 | 1.60 | 0.90 | 1.60 | 0.90 | 1.49 | 0.96 |
| 2014 | 0.56 | -0.77 | -1.42 | -0.77 | -1.42 | -0.73 | -1.20 |
| 2015 | 1.21 | 0.43 | -0.19 | 0.43 | -0.19 | 0.08 | -0.38 |
| 2016 | 0.16 | 0.98 | 0.36 | 0.98 | 0.36 | 0.28 | -0.18 |
| 2017 | -0.08 | -0.06 | -0.64 | -0.06 | -0.64 | -0.06 | -0.49 |
| 2018 | 0.14 | -0.94 | -1.55 | -0.94 | -1.55 | -1.06 | -1.52 |
| 2019 | 0.64 | 1.15 | 0.50 | 1.15 | 0.50 | 1.08 | 0.61 |
| 2020 | 0.70 | -0.35 | -0.81 | -0.35 | -0.81 | 0.19 | -0.20 |
| 2021 | 0.50 | -0.54 | -1.06 | -0.54 | -1.06 | -0.29 | -0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.30

- Top 1% of name-days: 60% of the gross P&L (29% of the absolute contributions); top 10 names: -30%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.49% against 0.49%).
- Against the market: long side 0.42% a year (Sharpe 0.28), short side 0.08% (Sharpe 0.05; positive = its names lagged the market); long share 84%. Raw: long 8.29%, short -7.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.06% | 0.05 | 0.32 |
| mid | 81% | 0.40% | 0.32 | 0.32 |
| high | 8% | 0.04% | 0.04 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KFRC@2004-01-02 | KFRC | -0.102% | -20.6% | 2517 |
| CWH@2016-10-07 | CWH | 0.081% | 16.3% | 1070 |
| MW@2004-01-02 | TLRD | 0.080% | 16.1% | 1948 |
| GPRE@2006-03-15 | GPRE | 0.078% | 15.8% | 1869 |
| ALGN@2004-01-02 | ALGN | -0.075% | -15.1% | 2517 |
| SM@2004-01-02 | SM | -0.073% | -14.7% | 2307 |
| SYNT@2004-01-02 |  | -0.069% | -13.9% | 1721 |
| ASF@2004-01-02 | NSP | -0.068% | -13.8% | 2517 |
| TWGP@2004-10-21 | TWGP | 0.068% | 13.8% | 462 |
| JNPR@2004-01-02 | JNPR | -0.067% | -13.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | CLR@2007-05-15 | CLR | -0.00701 | -52.5% | 0.3683% | 7.5% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00569 | -64.1% | -0.3651% | -7.4% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00549 | -61.3% | -0.3360% | -6.8% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | -0.00473 | 69.1% | -0.3270% | -6.6% |  |
| 2019-10-30 | QUAD@2010-07-06 | QUAD | -0.00506 | -57.0% | 0.2883% | 5.8% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | 0.00550 | -50.5% | -0.2776% | -5.6% |  |
| 2020-03-19 | PFGC@2015-10-01 | PFGC | 0.00465 | 59.1% | 0.2746% | 5.6% |  |
| 2020-03-09 | GPRE@2006-03-15 | GPRE | -0.00627 | -43.2% | 0.2705% | 5.5% |  |
| 2016-02-05 | LNKD@2011-05-19 | LNKD | -0.00582 | -43.6% | 0.2539% | 5.1% |  |
| 2018-10-31 | OMI@2004-01-02 | OMI | -0.00546 | -44.4% | 0.2422% | 4.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.29 | 0.63 |

## Trials

Trials in this window, every evaluation counted: **87,691**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
