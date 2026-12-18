# r2_ea24_surp_carry_next_window__pre_large

EA24: the latest release's SZ (own scale) held from X - 10 to X - 2 only (X: the next fiscal quarter's release date a year earlier + 364 days), ended by any release; the run-up before the expected date; more liquid half (63-session dollar volume rank through t-1).

Family EA, catalogue idea EA24; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.22** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.24 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.24 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -227% / 15% / 2% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.54 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0014 / 0.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.52 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.16 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.43% / -0.11% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.08.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.56 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.16 | 0.56 |
| residual Sharpe after momentum and reversal | 0.24 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.24 | 0.56 |
| rank IC x 100 | 0.03 | 0.11 |
| IC t-stat | 0.54 | 2.32 |
| P&L t-stat, gross, unsmoothed | 0.52 | 1.56 |
| Sharpe, gross, best-net half-life | 0.22 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.09 |
| best-net half-life | 60 | 0 |
| style R² | 0.17 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.22 | **0.24** | 0.11 | -0.07 | 0.13 |
| unsmoothed (h0) | 0.16 | 0.11 | -0.01 | 0.09 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.15 | -0.13 | 0.10 | -0.03 | -0.07 | 0.27 | 0.19 | 0.08 | 0.09 | -0.16 | -0.14 | -0.04 | -0.09 | 0.14 | 0.17 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.84 | 0.16 | -3.73% | 4.28% | 34.0% |
| 2 | -0.43 | 0.06 | -2.53% | 2.67% | 21.2% |
| 5 | -0.66 | -0.08 | -1.78% | 1.36% | 10.8% |
| 10 | -0.59 | 0.00 | -1.04% | 0.84% | 6.6% |
| 20 | -0.42 | 0.08 | -0.66% | 0.58% | 4.6% |
| 40 | -0.24 | 0.17 | -0.37% | 0.43% | 3.4% |
| 60 | -0.16 | 0.22 | -0.25% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.08 | -0.02 | -0.01 | -0.03 | -0.03 | -0.01 | -0.01 | -0.06 | -0.01 | -0.02 | 0.07 | 0.07 | 0.10 | 0.08 | 0.06 | 0.13 | 0.13 | 0.16 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.20 | -1.48 | -1.72 | 0.11 | -0.29 | -1.48 | -1.72 |
| 2014 | 0.13 | 0.52 | 0.04 | 1.06 | -0.45 | 0.52 | 0.04 |
| 2015 | 0.24 | 1.81 | 1.37 | 2.51 | 1.16 | 1.81 | 1.37 |
| 2016 | -0.09 | -1.38 | -1.80 | -0.77 | -2.14 | -1.38 | -1.80 |
| 2017 | 0.10 | 0.43 | -0.04 | -1.08 | -2.69 | 0.43 | -0.04 |
| 2018 | -0.24 | 0.25 | -0.20 | -1.11 | -2.55 | 0.25 | -0.20 |
| 2019 | -0.09 | 0.13 | -0.32 | -0.77 | -1.84 | 0.13 | -0.32 |
| 2020 | 0.12 | 0.08 | -0.26 | 0.56 | -0.20 | 0.08 | -0.26 |
| 2021 | 0.08 | 1.37 | 1.01 | 0.39 | -0.50 | 1.37 | 1.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.22

- Top 1% of name-days: -227% of the gross P&L (15% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.36% against 0.33%).
- Against the market: long side 0.43% a year (Sharpe 0.25), short side -0.11% (Sharpe -0.07; positive = its names lagged the market); long share 135%. Raw: long 6.19%, short -5.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -8% | -0.03% | -0.35 | 0.00 |
| mid | 83% | 0.28% | 0.28 | 0.28 |
| high | 25% | 0.08% | 0.07 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 |  | 0.108% | 32.5% | 1452 |
| GPN@2004-01-02 | GPN | -0.088% | -26.7% | 2078 |
| TSLA@2010-06-29 | TSLA | -0.075% | -22.7% | 2064 |
| CPE@2004-01-02 | CPE | 0.071% | 21.5% | 1051 |
| MNK@2013-07-01 | MNK | -0.068% | -20.6% | 1222 |
| TER@2004-01-02 | TER | 0.064% | 19.4% | 1948 |
| NVDA@2004-01-02 | NVDA | 0.064% | 19.4% | 2061 |
| RRC@2004-01-02 | RRC | -0.063% | -19.2% | 1858 |
| ENDP@2004-01-02 | ENDP | -0.056% | -16.8% | 1321 |
| WAL@2005-06-30 | WAL | 0.049% | 14.8% | 1506 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-02 | GPN@2004-01-02 | GPN | -0.07138 | 11.4% | -0.8152% | -24.7% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00433 | -64.1% | -0.2778% | -8.4% |  |
| 2021-07-09 | STMP@2004-01-02 | STMP | 0.00390 | 64.0% | 0.2498% | 7.6% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | 0.00381 | 65.5% | 0.2493% | 7.5% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | -0.00290 | -69.6% | 0.2019% | 6.1% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00234 | -84.5% | 0.1982% | 6.0% | yes |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00147 | 120.1% | -0.1762% | -5.3% |  |
| 2013-10-18 | ATHN@2007-09-20 | ATHN | -0.00683 | 24.1% | -0.1643% | -5.0% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | 0.00366 | -44.4% | -0.1627% | -4.9% |  |
| 2013-10-02 | ADBE@2004-01-02 | ADBE | 0.09354 | -1.7% | -0.1623% | -4.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.16

- Top 1% of name-days: 157% of the gross P&L (27% of the absolute contributions); top 10 names: 211%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.80% against 0.70%).
- Against the market: long side 0.63% a year (Sharpe 0.15), short side 0.08% (Sharpe 0.02; positive = its names lagged the market); long share 89%. Raw: long 4.92%, short -4.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | -131% | -0.92% | -0.29 | 0.18 |
| high | 231% | 1.62% | 0.38 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ANF@2004-01-02 | ANF | 0.385% | 55.1% | 242 |
| FIVE@2012-07-19 | FIVE | 0.372% | 53.1% | 185 |
| WSM@2004-01-02 | WSM | 0.352% | 50.4% | 206 |
| CTAS@2004-01-02 | CTAS | -0.350% | -50.1% | 89 |
| LULU@2007-07-30 | LULU | 0.340% | 48.6% | 124 |
| SMAR@2018-04-27 | SMAR | 0.335% | 48.0% | 87 |
| AMBA@2012-10-10 | AMBA | 0.324% | 46.3% | 176 |
| GME@2004-01-02 | GME | 0.311% | 44.5% | 198 |
| BLI@2004-01-02 | BIG | -0.297% | -42.5% | 248 |
| HQY@2014-07-31 | HQY | -0.294% | -42.1% | 105 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-03-24 | GME@2004-01-02 | GME | -0.06710 | -33.8% | 2.2671% | 32.5% |  |
| 2020-03-16 | RH@2012-11-02 | RH | 0.09262 | -23.7% | -2.1907% | -31.4% |  |
| 2020-03-12 | LULU@2007-07-30 | LULU | -0.16994 | -12.7% | 2.1587% | 30.9% |  |
| 2020-03-18 | LW@2016-11-10 | LW | 0.13438 | -15.3% | -2.0537% | -29.4% |  |
| 2020-03-16 | SAIC@2013-09-30 | SAIC | -0.12137 | -16.6% | 2.0108% | 28.8% |  |
| 2020-03-16 | WSM@2004-01-02 | WSM | -0.09262 | -21.7% | 2.0066% | 28.7% |  |
| 2020-03-16 | LULU@2007-07-30 | LULU | -0.09299 | -21.4% | 1.9871% | 28.5% |  |
| 2020-09-01 | DOCU@2018-04-27 | DOCU | -0.09606 | 20.5% | -1.9729% | -28.3% |  |
| 2021-03-02 | NVTL@2004-01-02 | INSG | 0.06663 | -29.6% | -1.9726% | -28.3% |  |
| 2019-08-29 | OLLI@2015-07-16 | OLLI | -0.07093 | -27.5% | 1.9526% | 28.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | -0.06 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **62,302**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
