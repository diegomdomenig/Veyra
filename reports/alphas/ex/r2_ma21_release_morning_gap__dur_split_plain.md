# r2_ma21_release_morning_gap__dur_split_plain

Release morning gap: on the headline days of releases at 08:30 ET (payrolls, CPI, PPI, retail sales, advance GDP), a stock's within-industry exposure to TLT's release-day shock times this morning's TLT shock, the part not in its own move: ``__dur_split`` not orthogonalised.

Family MA, catalogue idea MA21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.91 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.88 / 0.88 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 17% / 12% / -2% |
| rank IC (1 session ahead), mean | 0.0077 |
| IC information ratio, annualised | 2.45 |
| IC t-stat (Newey-West, 10 lags) | 3.56 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0085 / 3.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.91 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.52 |
| Sharpe, net, traded one session later | -0.76 |
| Sharpe, net of the cost model ($100M) | -1.32 |
| annual return, net of 5 bps | -1.24% |
| daily turnover | 6.4% |
| cost-model cost a year | 2.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.58% / -0.78% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 19% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.74 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.88 | 0.68 |
| residual Sharpe after momentum and reversal | 0.91 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.74 |
| rank IC x 100 | 0.77 | 0.91 |
| IC t-stat | 3.56 | 3.11 |
| P&L t-stat, gross, unsmoothed | 2.91 | 2.32 |
| Sharpe, gross, best-net half-life | -0.10 | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 | -0.59 |
| best-net half-life | 20 | 20 |
| style R² | 0.13 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.88 | **0.91** | -0.00 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.88 | 0.91 | -0.00 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.13 | -0.13 | -0.06 | 0.06 | -0.10 | -0.25 | 0.08 | -0.17 | -0.06 | 0.17 | 0.12 | 0.16 | 0.09 | -0.18 | 0.13 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.52 | 0.88 | -3.40% | 4.14% | 32.9% |
| 2 | -1.35 | 0.56 | -2.26% | 3.02% | 23.9% |
| 5 | -0.85 | 0.51 | -1.62% | 2.35% | 18.6% |
| 10 | -0.81 | -0.08 | -1.58% | 1.18% | 9.4% |
| 20 | -0.64 | -0.10 | -1.24% | 0.80% | 6.4% |
| 40 | -0.72 | -0.26 | -1.40% | 0.64% | 5.1% |
| 60 | -0.70 | -0.28 | -1.38% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.77 | 0.43 | 0.05 | 0.05 | -0.19 | 0.18 | -0.26 | 0.06 | 0.12 | 0.19 | -0.08 | 0.03 | 0.37 | -0.26 | 0.15 | -0.39 | 0.09 | -0.15 | 0.17 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.74 | 1.65 | -5.14 | 1.65 | -5.14 | -0.38 | -1.02 |
| 2013 | -0.02 | -0.37 | -7.17 | -0.37 | -7.17 | -0.59 | -1.54 |
| 2014 | -0.23 | -0.87 | -7.84 | -0.87 | -7.84 | 0.88 | -0.58 |
| 2015 | 0.99 | 1.36 | -4.03 | 1.36 | -4.03 | 1.99 | 1.47 |
| 2016 | 1.18 | 0.22 | -4.75 | 0.22 | -4.75 | 0.29 | -0.17 |
| 2017 | 0.85 | 1.01 | -6.23 | 1.01 | -6.23 | -1.09 | -1.90 |
| 2018 | 0.70 | 1.06 | -4.89 | 1.06 | -4.89 | 0.47 | -0.94 |
| 2019 | 1.79 | 1.80 | -1.45 | 1.80 | -1.45 | -0.56 | -1.12 |
| 2020 | 0.66 | 0.95 | -1.63 | 0.95 | -1.63 | -1.30 | -1.55 |
| 2021 | 1.06 | 1.22 | -3.03 | 1.22 | -3.03 | 0.50 | 0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.88

- Top 1% of name-days: 17% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 0.78% against 0.79%).
- Against the market: long side 0.34% a year (Sharpe 0.56), short side 0.45% (Sharpe 0.77; positive = its names lagged the market); long share 43%. Raw: long 1.35%, short -0.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.12% | 0.37 | 0.06 |
| mid | 48% | 0.38% | 1.00 | 0.06 |
| high | 36% | 0.29% | 0.56 | 0.07 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.034% | -4.3% | 190 |
| SSP@2004-01-02 | SSP | 0.019% | 2.4% | 394 |
| KRA@2009-12-17 | KRA | 0.019% | 2.4% | 470 |
| OMER@2009-10-08 | OMER | -0.014% | -1.8% | 272 |
| CRZO@2004-01-02 | CRZO | -0.014% | -1.7% | 378 |
| RNT@2004-01-02 | PRG | -0.013% | -1.6% | 479 |
| UAUA@2006-02-02 | UAL | -0.012% | -1.6% | 479 |
| ASPS@2009-08-10 | ASPS | 0.012% | 1.6% | 364 |
| TSLA@2010-06-29 | TSLA | 0.012% | 1.6% | 444 |
| KOP@2006-02-01 | KOP | 0.012% | 1.5% | 479 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | SM@2004-01-02 | SM | -0.00199 | -61.3% | 0.1220% | 1.6% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00161 | -64.1% | 0.1030% | 1.3% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00121 | -84.5% | -0.1025% | -1.3% | yes |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00090 | 99.8% | 0.0899% | 1.1% |  |
| 2020-03-13 | EQT@2004-01-02 | EQT | 0.00233 | 37.3% | 0.0871% | 1.1% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00130 | 60.8% | 0.0793% | 1.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00058 | 119.6% | -0.0690% | -0.9% |  |
| 2020-08-10 | OMER@2009-10-08 | OMER | -0.00130 | 50.9% | -0.0662% | -0.8% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00098 | 64.9% | -0.0633% | -0.8% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.00094 | -62.3% | 0.0585% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.46 | 0.86 | 0.92 |

## Trials

Trials in this window, every evaluation counted: **42,744**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
