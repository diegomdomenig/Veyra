# r2_in76_owner_skill__ctrl_rec

IN76: follow the insiders whose past trades worked. Owner-days of discretionary purchases and sales of at least $10,000 by officers and directors (people), first trade at most 63 sessions before K; the owner's record: owner x company x month events (sign of the net value known at each owner-day's K), out = sign x CAR(K+1, K+h) / (sigma63 sqrt(h)) usable from K+h+1, kept for 780 sessions; SKILL = sum out / (n + 5) at any company, SZ = its z-score over owners with n >= 3 usable events, h = 63; control: x = sign x size for owners with a record (n >= 3), whatever its skill; score DEC(x, 60).

Family IN, catalogue idea IN76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.10** |
| Sharpe, gross, unsmoothed | -0.10 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.03 / 0.03 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.13 / -0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -612% / 17% / 388% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.05 |
| IC t-stat (Newey-West, 10 lags) | 3.50 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 83% |
| event IC (scored names only), mean / t-stat | -0.0025 / -1.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.29 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.67 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.71 |
| Sharpe, net, traded one session later | -0.67 |
| Sharpe, net of the cost model ($100M) | -1.01 |
| annual return, net of 5 bps | -0.95% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / -0.43% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.10 | 0.14 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.10 | 0.14 |
| residual Sharpe after momentum and reversal | 0.03 | 0.07 |
| Sharpe, gross, returns clipped at ±30% | -0.13 | 0.08 |
| rank IC x 100 | 0.38 | 0.13 |
| IC t-stat | 3.50 | 1.54 |
| P&L t-stat, gross, unsmoothed | -0.29 | 0.43 |
| Sharpe, gross, best-net half-life | -0.20 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.67 | -0.24 |
| best-net half-life | 5 | 0 |
| style R² | 0.40 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.10 | **0.03** | -0.17 | 0.04 | 0.30 |
| unsmoothed (h0) | -0.10 | 0.03 | -0.17 | 0.04 | 0.30 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.17 | -0.06 | -0.08 | 0.03 | 0.10 | -0.51 | -0.11 | -0.38 | -0.06 | 0.30 | 0.34 | 0.22 | 0.31 | -0.21 | 0.40 | -0.87 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.71 | -0.10 | -0.99% | 0.61% | 4.8% |
| 2 | -0.69 | -0.18 | -0.97% | 0.47% | 3.7% |
| 5 | -0.67 | -0.20 | -0.95% | 0.41% | 3.3% |
| 10 | -0.67 | -0.25 | -0.98% | 0.37% | 3.0% |
| 20 | -0.76 | -0.37 | -1.12% | 0.33% | 2.6% |
| 40 | -0.85 | -0.48 | -1.24% | 0.29% | 2.3% |
| 60 | -0.88 | -0.52 | -1.26% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.36 | 0.37 | 0.36 | 0.38 | 0.38 | 0.38 | 0.36 | 0.38 | 0.39 | 0.40 | 0.38 | 0.39 | 0.38 | 0.37 | 0.37 | 0.37 | 0.39 | 0.38 | 0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.80 | 2.47 | 1.76 | 2.47 | 1.76 | 2.09 | 1.56 |
| 2013 | 0.56 | 0.57 | -0.35 | 0.57 | -0.35 | 0.69 | -0.01 |
| 2014 | 0.66 | -0.05 | -0.96 | -0.05 | -0.96 | -0.09 | -0.78 |
| 2015 | 0.02 | -1.92 | -2.54 | -1.92 | -2.54 | -1.94 | -2.40 |
| 2016 | -0.07 | 1.75 | 1.18 | 1.75 | 1.18 | 1.55 | 1.10 |
| 2017 | 0.22 | -0.51 | -1.20 | -0.51 | -1.20 | -0.77 | -1.29 |
| 2018 | 0.12 | -1.34 | -1.99 | -1.34 | -1.99 | -1.34 | -1.85 |
| 2019 | 0.65 | 0.34 | -0.30 | 0.34 | -0.30 | 0.17 | -0.31 |
| 2020 | 0.50 | -1.07 | -1.52 | -1.07 | -1.52 | -1.17 | -1.52 |
| 2021 | 0.34 | -0.38 | -0.90 | -0.38 | -0.90 | -0.26 | -0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.10

- Top 1% of name-days: -612% of the gross P&L (17% of the absolute contributions); top 10 names: 388%.
- Returns clipped at ±30%: gross Sharpe -0.13 (return a year -0.18% against -0.14%).
- Against the market: long side 0.15% a year (Sharpe 0.17), short side -0.27% (Sharpe -0.21; positive = its names lagged the market); long share -116%. Raw: long 8.01%, short -8.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -116% | 0.16% | 0.24 | 0.29 |
| mid | 233% | -0.32% | -0.39 | 0.32 |
| high | -16% | 0.02% | 0.03 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MPWR@2004-11-19 | MPWR | -0.087% | 63.5% | 2517 |
| NVDA@2004-01-02 | NVDA | -0.063% | 45.6% | 2517 |
| SNAP@2017-03-02 | SNAP | -0.057% | 41.6% | 967 |
| ABG@2004-01-02 | ABG | -0.053% | 38.5% | 2517 |
| ASF@2004-01-02 | NSP | -0.049% | 35.3% | 2517 |
| DALw@2007-04-26 | DAL | -0.048% | 35.0% | 2517 |
| FIVN@2014-04-04 | FIVN | -0.045% | 32.9% | 1300 |
| PEGA@2004-01-02 | PEGA | -0.045% | 32.7% | 2517 |
| EPAY@2004-01-02 | EPAY | -0.044% | 32.1% | 2517 |
| FMI@2013-09-25 |  | -0.042% | 30.8% | 862 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00165 | -87.3% | 0.1443% | -10.5% | yes |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00217 | 66.2% | 0.1433% | -10.4% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | -0.00196 | 69.1% | -0.1351% | 9.9% |  |
| 2020-03-19 | IMAX@2004-01-02 | IMAX | 0.00221 | 59.3% | 0.1309% | -9.5% |  |
| 2019-10-30 | QUAD@2010-07-06 | QUAD | -0.00219 | -57.0% | 0.1245% | -9.1% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.00198 | 62.1% | 0.1230% | -9.0% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00191 | -64.1% | -0.1228% | 9.0% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.00181 | -61.9% | 0.1124% | -8.2% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | 0.00166 | -67.2% | -0.1113% | 8.1% |  |
| 2020-03-09 | MUR@2004-01-02 | MUR | -0.00261 | -42.5% | 0.1110% | -8.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.48 | 0.18 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **87,201**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
