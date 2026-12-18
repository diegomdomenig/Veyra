# r2_ea2_surp_in_surprise__ez12_own63_vs

EA2 control: the usual surprise as the median of the previous 12 surprises (at least 4) over EA1's scale, own history, held 63 sessions, inverse-volatility sizing.

Family EA, catalogue idea EA2; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.06** |
| Sharpe, gross, unsmoothed | -0.50 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.06 / -0.52 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.02 / -0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 358% / 9% / 19% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.88 |
| IC t-stat (Newey-West, 10 lags) | 1.32 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0018 / 1.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.45 |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | -0.66% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.03% / -0.16% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.54.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.06 | 0.01 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.50 | -0.22 |
| residual Sharpe after momentum and reversal | -0.06 | -0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.02 | 0.10 |
| rank IC x 100 | 0.22 | 0.61 |
| IC t-stat | 1.32 | 2.52 |
| P&L t-stat, gross, unsmoothed | -0.73 | -0.35 |
| Sharpe, gross, best-net half-life | -0.06 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 | -0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.44 | 0.82 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.06 | **-0.06** | -0.01 | 0.03 | 0.01 |
| unsmoothed (h0) | -0.50 | -0.52 | -0.02 | 0.05 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.06 | -0.30 | 0.13 | -0.14 | -0.11 | -0.05 | -0.05 | 0.32 | 0.03 | -0.05 | -0.06 | 0.45 | -0.00 | 0.01 | 0.44 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.10 | -0.50 | -1.70% | 0.69% | 5.5% |
| 2 | -0.90 | -0.41 | -1.35% | 0.48% | 3.8% |
| 5 | -0.79 | -0.36 | -1.19% | 0.40% | 3.2% |
| 10 | -0.71 | -0.30 | -1.06% | 0.36% | 2.8% |
| 20 | -0.61 | -0.22 | -0.92% | 0.33% | 2.7% |
| 40 | -0.52 | -0.13 | -0.76% | 0.32% | 2.6% |
| 60 | -0.45 | -0.06 | -0.66% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.24 | 0.25 | 0.24 | 0.26 | 0.23 | 0.23 | 0.25 | 0.26 | 0.26 | 0.28 | 0.25 | 0.25 | 0.27 | 0.23 | 0.26 | 0.26 | 0.26 | 0.24 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.03 | -0.32 | -0.69 | -0.96 | -1.54 | -0.32 | -0.69 |
| 2023 | 0.41 | 0.24 | -0.17 | 0.04 | -0.60 | 0.24 | -0.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.06

- Top 1% of name-days: 358% of the gross P&L (9% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.03% against -0.09%).
- Against the market: long side 0.03% a year (Sharpe 0.01), short side -0.16% (Sharpe -0.08; positive = its names lagged the market); long share -21%. Raw: long 0.96%, short -1.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -661% | 0.59% | 0.75 | 0.31 |
| mid | 100% | -0.09% | -0.11 | 0.33 |
| high | 661% | -0.59% | -1.00 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRC@2010-12-09 |  | -0.115% | 128.6% | 333 |
| EVA@2015-04-29 | EVA | 0.097% | -108.5% | 378 |
| ELF@2016-09-22 | ELF | 0.085% | -94.6% | 501 |
| MRVI@2020-11-20 | MRVI | -0.068% | 76.4% | 464 |
| RMBS@2004-01-02 | RMBS | -0.068% | 76.1% | 501 |
| HMST@2012-02-10 | HMST | -0.068% | 76.0% | 461 |
| LNTH@2015-06-25 | LNTH | 0.061% | -68.7% | 501 |
| OMCL@2004-01-02 | OMCL | -0.060% | 67.0% | 501 |
| CABOw@2015-06-11 | CABO | 0.060% | -66.9% | 501 |
| RCM@2017-03-15 | RCM | 0.059% | -66.4% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00088 | 124.8% | -0.1093% | 61.5% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | 0.00080 | 99.7% | 0.0797% | -44.8% |  |
| 2023-10-23 | TGH@2007-10-10 | TGH | 0.00156 | 44.7% | 0.0699% | -39.3% |  |
| 2023-03-13 | FRC@2010-12-09 | FRC | 0.00108 | -61.8% | -0.0666% | 37.5% |  |
| 2022-03-11 | POSTw@2012-01-27 | POST | -0.00196 | -33.5% | 0.0656% | -36.9% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00040 | 165.7% | -0.0656% | 36.9% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | -0.00075 | 81.8% | -0.0615% | 34.6% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00091 | -67.2% | 0.0609% | -34.3% |  |
| 2022-11-08 | RCM@2017-03-15 | RCM | -0.00115 | -49.8% | 0.0570% | -32.1% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00071 | -74.6% | 0.0533% | -30.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.50

- Top 1% of name-days: 94% of the gross P&L (9% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe -0.37 (return a year -0.57% against -0.76%).
- Against the market: long side -0.31% a year (Sharpe -0.15), short side -0.52% (Sharpe -0.25; positive = its names lagged the market); long share 37%. Raw: long 0.63%, short -1.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -22% | 0.17% | 0.23 | 0.31 |
| mid | 29% | -0.22% | -0.27 | 0.33 |
| high | 93% | -0.71% | -1.15 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRC@2010-12-09 |  | -0.088% | 11.6% | 323 |
| EVA@2015-04-29 | EVA | 0.084% | -11.0% | 361 |
| RXDX@2021-03-12 |  | -0.078% | 10.3% | 148 |
| MNDL@2013-06-12 | APPS | -0.072% | 9.5% | 430 |
| RMBS@2004-01-02 | RMBS | -0.066% | 8.7% | 492 |
| FARO@2004-01-02 | FARO | 0.062% | -8.2% | 473 |
| ERIE@2004-01-02 | ERIE | -0.062% | 8.1% | 460 |
| ELF@2016-09-22 | ELF | 0.062% | -8.1% | 468 |
| BA@2004-01-02 | BA | -0.062% | 8.1% | 436 |
| CDXS@2010-04-22 | CDXS | -0.057% | 7.4% | 238 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00067 | 165.7% | -0.1107% | 7.3% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00075 | 124.8% | -0.0934% | 6.2% |  |
| 2023-10-23 | TGH@2007-10-10 | TGH | 0.00184 | 44.7% | 0.0821% | -5.4% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | 0.00069 | 99.7% | 0.0686% | -4.5% |  |
| 2023-03-13 | FRC@2010-12-09 | FRC | 0.00102 | -61.8% | -0.0628% | 4.1% |  |
| 2022-03-11 | POSTw@2012-01-27 | POST | -0.00181 | -33.5% | 0.0605% | -4.0% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | -0.00073 | 81.8% | -0.0596% | 3.9% |  |
| 2022-02-22 | ARM@2004-01-02 | MTOR | 0.00136 | 43.8% | 0.0594% | -3.9% |  |
| 2022-03-14 | NKTR@2004-01-02 | NKTR | 0.00092 | -60.9% | -0.0558% | 3.7% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00081 | -67.2% | 0.0542% | -3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.29 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **1,562**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
