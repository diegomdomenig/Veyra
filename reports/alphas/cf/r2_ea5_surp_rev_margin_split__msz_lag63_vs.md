# r2_ea5_surp_rev_margin_split__msz_lag63_vs

EA5 own-scaled margin surprise in percent (msz) of the release 63 sessions earlier, held 63 sessions from then (fixed delay, not anchored at the next release), inverse-volatility sizing.

Family EA, catalogue idea EA5; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.27** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.19 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.28 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -45% / 10% / 14% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 0.66 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 0.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | -0.28% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.26% / -1.00% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.27 | 0.27 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.22 | 0.18 |
| residual Sharpe after momentum and reversal | 0.19 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.28 |
| rank IC x 100 | 0.07 | 0.08 |
| IC t-stat | 0.66 | 0.65 |
| P&L t-stat, gross, unsmoothed | 0.33 | 0.27 |
| Sharpe, gross, best-net half-life | 0.27 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.42 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.27 | **0.19** | 0.09 | 0.01 | 0.13 |
| unsmoothed (h0) | 0.22 | 0.17 | 0.07 | -0.02 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | 0.06 | 0.05 | 0.14 | 0.07 | -0.00 | 0.29 | 0.04 | 0.07 | 0.03 | -0.38 | -0.49 | -0.08 | -0.31 | 0.20 | 0.42 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.72 | 0.22 | -0.78% | 0.77% | 6.1% |
| 2 | -0.65 | 0.12 | -0.70% | 0.58% | 4.6% |
| 5 | -0.63 | 0.05 | -0.70% | 0.51% | 4.0% |
| 10 | -0.54 | 0.09 | -0.61% | 0.46% | 3.6% |
| 20 | -0.45 | 0.12 | -0.52% | 0.41% | 3.3% |
| 40 | -0.35 | 0.17 | -0.42% | 0.37% | 2.9% |
| 60 | -0.23 | 0.27 | -0.28% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.07 | 0.06 | 0.04 | 0.05 | 0.07 | 0.07 | 0.05 | 0.07 | 0.07 | 0.08 | 0.09 | 0.11 | 0.10 | 0.13 | 0.13 | 0.13 | 0.12 | 0.09 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.16 | -0.67 | -1.19 | 0.65 | -0.29 | -0.67 | -1.19 |
| 2023 | -0.01 | 1.12 | 0.65 | -0.22 | -1.15 | 1.12 | 0.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.27

- Top 1% of name-days: -45% of the gross P&L (10% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.33% against 0.32%).
- Against the market: long side 1.26% a year (Sharpe 0.39), short side -1.00% (Sharpe -0.31; positive = its names lagged the market); long share 478%. Raw: long 2.20%, short -1.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.04% | 0.07 | 0.29 |
| mid | 97% | 0.31% | 0.54 | 0.30 |
| high | -8% | -0.03% | -0.04 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ELF@2016-09-22 | ELF | 0.117% | 36.2% | 501 |
| NEOG@2004-01-02 | NEOG | 0.105% | 32.4% | 501 |
| OMCL@2004-01-02 | OMCL | -0.083% | -25.6% | 501 |
| FB@2012-05-18 | META | -0.074% | -23.0% | 501 |
| RMBS@2004-01-02 | RMBS | -0.070% | -21.7% | 501 |
| MLAB@2004-01-02 | MLAB | -0.070% | -21.5% | 501 |
| FIC@2004-01-02 | FICO | 0.065% | 20.1% | 501 |
| WOW@2017-05-25 | WOW | 0.057% | 17.5% | 357 |
| TW@2019-04-04 | TW | 0.056% | 17.4% | 501 |
| NVDA@2004-01-02 | NVDA | -0.056% | -17.3% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-01-10 | SHC@2020-11-20 | SHC | 0.00081 | 99.7% | 0.0802% | 12.5% |  |
| 2022-11-10 | RUBI@2014-04-02 | MGNI | -0.00109 | 65.6% | -0.0713% | -11.1% |  |
| 2022-03-11 | POSTw@2012-01-27 | POST | -0.00193 | -33.5% | 0.0647% | 10.1% |  |
| 2023-10-13 | SGH@2017-05-24 | SGH | 0.00143 | -44.4% | -0.0634% | -9.9% |  |
| 2023-03-27 | FCNCA@2004-01-02 | FCNCA | 0.00116 | 53.7% | 0.0624% | 9.7% |  |
| 2022-01-10 | ZNGA@2011-12-16 | ZNGA | -0.00145 | 40.7% | -0.0589% | -9.2% |  |
| 2022-11-08 | RCM@2017-03-15 | RCM | -0.00116 | -49.8% | 0.0575% | 8.9% |  |
| 2022-11-02 | ROG@2004-01-02 | ROG | 0.00126 | -44.3% | -0.0559% | -8.7% |  |
| 2023-05-09 | PRAA@2004-01-02 | PRAA | 0.00184 | -30.4% | -0.0559% | -8.7% |  |
| 2023-05-02 | PINC@2013-09-26 | PINC | -0.00280 | -19.3% | 0.0540% | 8.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.22

- Top 1% of name-days: -210% of the gross P&L (9% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.30% against 0.24%).
- Against the market: long side 1.01% a year (Sharpe 0.31), short side -0.80% (Sharpe -0.24; positive = its names lagged the market); long share 487%. Raw: long 1.94%, short -1.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -90% | -0.21% | -0.37 | 0.29 |
| mid | -32% | -0.08% | -0.13 | 0.30 |
| high | 222% | 0.52% | 0.78 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NEOG@2004-01-02 | NEOG | 0.106% | 44.9% | 333 |
| ELF@2016-09-22 | ELF | 0.082% | 34.9% | 469 |
| TW@2019-04-04 | TW | 0.082% | 34.8% | 490 |
| FAF@2010-06-02 | FAF | 0.080% | 33.9% | 477 |
| SHC@2020-11-20 | SHC | 0.080% | 33.8% | 296 |
| MLAB@2004-01-02 | MLAB | -0.078% | -33.1% | 406 |
| OMCL@2004-01-02 | OMCL | -0.072% | -30.5% | 467 |
| HLNE@2017-03-01 | HLNE | -0.066% | -27.8% | 467 |
| MHP@2004-01-02 | SPGI | -0.065% | -27.4% | 484 |
| RMBS@2004-01-02 | RMBS | -0.061% | -25.9% | 492 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-11-10 | RUBI@2014-04-02 | MGNI | -0.00107 | 65.6% | -0.0700% | -14.9% |  |
| 2022-09-28 | BIIB@2004-01-02 | BIIB | -0.00175 | 39.9% | -0.0696% | -14.8% |  |
| 2023-03-27 | FCNCA@2004-01-02 | FCNCA | 0.00117 | 53.7% | 0.0630% | 13.4% |  |
| 2022-03-11 | POSTw@2012-01-27 | POST | -0.00161 | -33.5% | 0.0538% | 11.4% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | 0.00052 | 99.7% | 0.0521% | 11.1% |  |
| 2022-01-10 | ZNGA@2011-12-16 | ZNGA | -0.00125 | 40.7% | -0.0506% | -10.8% |  |
| 2022-02-22 | ARM@2004-01-02 | MTOR | 0.00112 | 43.8% | 0.0489% | 10.4% |  |
| 2023-05-02 | PINC@2013-09-26 | PINC | -0.00251 | -19.3% | 0.0485% | 10.3% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | -0.00071 | 67.7% | -0.0478% | -10.2% |  |
| 2023-05-09 | PRAA@2004-01-02 | PRAA | 0.00151 | -30.4% | -0.0459% | -9.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.05 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **3,074**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
