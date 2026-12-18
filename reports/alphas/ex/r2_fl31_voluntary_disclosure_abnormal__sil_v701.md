# r2_fl31_voluntary_disclosure_abnormal__sil_v701

FL31 silence, ranked only among the firms it covers (others neutral): -min(sessions since the firm's last Reg FD 8-K (items within 7.01, 9.01) / its median gap between Reg FD 8-K (items within 7.01, 9.01)s over the 480 sessions to that filing, 5), for firms with 6+ Reg FD 8-K (items within 7.01, 9.01)s on rows t-504 .. t-1.

Family FL, catalogue idea FL31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.69 / 0.69 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.71 / 0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 40% / 12% / 21% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 1.84 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 2.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.27 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | 0.34% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.52% / 1.46% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.50 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.71 | 0.50 |
| residual Sharpe after momentum and reversal | 0.69 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.52 |
| rank IC x 100 | 0.08 | 0.06 |
| IC t-stat | 1.84 | 1.43 |
| P&L t-stat, gross, unsmoothed | 2.27 | 1.55 |
| Sharpe, gross, best-net half-life | 0.44 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.71 | **0.69** | 0.02 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.71 | 0.69 | 0.02 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.00 | -0.09 | 0.01 | 0.03 | -0.12 | 0.03 | 0.08 | 0.07 | 0.07 | -0.03 | -0.06 | 0.01 | -0.02 | 0.06 | 0.05 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.20 | 0.71 | -0.45% | 1.78% | 14.1% |
| 2 | -0.04 | 0.60 | -0.08% | 1.16% | 9.2% |
| 5 | -0.04 | 0.48 | -0.10% | 0.91% | 7.2% |
| 10 | -0.05 | 0.40 | -0.10% | 0.73% | 5.8% |
| 20 | 0.00 | 0.37 | 0.00% | 0.57% | 4.5% |
| 40 | 0.08 | 0.39 | 0.18% | 0.45% | 3.5% |
| 60 | 0.15 | 0.44 | 0.34% | 0.40% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.07 | 0.08 | 0.08 | 0.11 | 0.10 | 0.07 | 0.06 | 0.06 | 0.07 | 0.07 | 0.06 | 0.05 | 0.04 | 0.03 | 0.06 | 0.06 | 0.05 | 0.05 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 1.67 | 0.65 | 1.67 | 0.65 | 0.64 | 0.34 |
| 2013 | -0.07 | -0.37 | -1.52 | -0.37 | -1.52 | -0.63 | -0.97 |
| 2014 | -0.02 | 0.60 | -0.63 | 0.60 | -0.63 | 1.75 | 1.39 |
| 2015 | 0.11 | 0.88 | -0.15 | 0.88 | -0.15 | 0.40 | 0.09 |
| 2016 | 0.16 | 1.87 | 1.02 | 1.87 | 1.02 | 1.34 | 1.04 |
| 2017 | 0.03 | 0.08 | -0.83 | 0.08 | -0.83 | 0.17 | -0.09 |
| 2018 | 0.20 | 1.98 | 1.10 | 1.98 | 1.10 | 0.53 | 0.25 |
| 2019 | -0.08 | 0.03 | -0.88 | 0.03 | -0.88 | -0.05 | -0.35 |
| 2020 | -0.04 | -0.54 | -1.22 | -0.54 | -1.22 | 0.09 | -0.16 |
| 2021 | 0.29 | 1.20 | 0.42 | 1.20 | 0.42 | 0.44 | 0.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.71

- Top 1% of name-days: 40% of the gross P&L (12% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.54% against 1.59%).
- Against the market: long side -0.25% a year (Sharpe -0.09), short side 1.79% (Sharpe 0.65; positive = its names lagged the market); long share -16%. Raw: long 7.64%, short -6.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.81% | 0.54 | 0.30 |
| mid | 34% | 0.54% | 0.32 | 0.30 |
| high | 15% | 0.24% | 0.17 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SM@2004-01-02 | SM | 0.214% | 13.5% | 2294 |
| GTLS@2006-07-26 | GTLS | 0.137% | 8.7% | 2517 |
| SFNC@2004-01-02 | SFNC | -0.120% | -7.6% | 1129 |
| CRC@2014-12-01 | CRC | -0.113% | -7.1% | 446 |
| LRCX@2004-01-02 | LRCX | 0.111% | 7.0% | 1377 |
| MUR@2004-01-02 | MUR | -0.111% | -7.0% | 463 |
| MTDR@2012-02-02 | MTDR | 0.105% | 6.7% | 1924 |
| KNDI@2008-03-18 | KNDI | 0.103% | 6.5% | 602 |
| STAA@2004-01-02 | STAA | -0.100% | -6.3% | 861 |
| PNW@2004-01-02 | PNW | 0.099% | 6.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | SM@2004-01-02 | SM | -0.00857 | -61.3% | 0.5248% | 3.3% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00543 | 92.6% | 0.5030% | 3.2% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00619 | -81.2% | -0.5022% | -3.2% | yes |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00593 | 81.4% | 0.4826% | 3.0% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00695 | 64.9% | 0.4511% | 2.8% |  |
| 2014-09-09 | BNNY@2012-03-28 | BNNY | -0.01023 | 37.6% | -0.3843% | -2.4% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00585 | -64.1% | 0.3752% | 2.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00425 | 87.0% | -0.3694% | -2.3% |  |
| 2020-03-09 | OII@2004-01-02 | OII | 0.00866 | -41.1% | -0.3563% | -2.2% |  |
| 2020-03-17 | CWT@2004-01-02 | CWT | 0.01191 | 29.4% | 0.3498% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.07 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **32,818**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
