# r2_sh3_svr_band_decomposition__fast_small

SH3: one frequency band of the off-exchange short ratio; E_h = exponentially weighted mean (truncated at min(6h, 1,000) sessions, 940 on dsv; valid days only) of q* = logit FINRA short ratio SV/TV minus its daily median; fast = E2 - E10, mid = E10 - E42, slow = E42 - E168, base = E168 ⟂ K (SH1's structural controls); raw = -band; FINRA files and bars through t-1; fast band, traded in the less liquid half only (catalogue: possibly negative in half S).

Family SH, catalogue idea SH3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.19** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.13 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.36 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 133% / 11% / -119% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.67 |
| IC t-stat (Newey-West, 10 lags) | -1.93 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0015 / -2.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.53 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.76 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.44 |
| Sharpe, net, traded one session later | -0.85 |
| Sharpe, net of the cost model ($100M) | -2.80 |
| annual return, net of 5 bps | -1.50% |
| daily turnover | 10.9% |
| cost-model cost a year | 5.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.49% / -0.40% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.19 | 0.21 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.19 | 0.21 |
| residual Sharpe after momentum and reversal | 0.13 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.38 |
| rank IC x 100 | -0.10 | -0.10 |
| IC t-stat | -1.93 | -1.83 |
| P&L t-stat, gross, unsmoothed | 0.53 | 0.60 |
| Sharpe, gross, best-net half-life | 0.06 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.76 | -0.70 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.19 | **0.13** | 0.02 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.19 | 0.13 | 0.02 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.13 | -0.02 | 0.05 | -0.04 | 0.05 | 0.01 | -0.11 | -0.02 | 0.12 | 0.01 | -0.04 | 0.03 | 0.01 | 0.05 | 0.06 | -0.92 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.44 | 0.19 | -6.49% | 6.51% | 51.6% |
| 2 | -2.51 | -0.09 | -3.83% | 3.45% | 27.4% |
| 5 | -1.91 | -0.11 | -2.96% | 2.54% | 20.2% |
| 10 | -1.52 | -0.04 | -2.38% | 2.06% | 16.3% |
| 20 | -1.21 | 0.01 | -1.95% | 1.71% | 13.6% |
| 40 | -0.89 | 0.08 | -1.58% | 1.47% | 11.7% |
| 60 | -0.76 | 0.06 | -1.50% | 1.37% | 10.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.09 | -0.13 | -0.11 | -0.10 | -0.12 | -0.08 | -0.11 | -0.08 | -0.08 | -0.01 | -0.07 | -0.02 | -0.05 | -0.05 | -0.05 | -0.03 | -0.06 | 0.00 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | 2.03 | -3.61 | 2.03 | -3.61 | 0.65 | -0.33 |
| 2013 | -0.15 | -0.33 | -6.18 | -0.33 | -6.18 | -0.94 | -1.99 |
| 2014 | 0.03 | 0.51 | -4.32 | 0.51 | -4.32 | 0.78 | 0.21 |
| 2015 | 0.20 | 0.80 | -4.15 | 0.80 | -4.15 | -1.00 | -1.94 |
| 2016 | -0.20 | 0.35 | -4.58 | 0.35 | -4.58 | -0.46 | -1.52 |
| 2017 | 0.10 | 2.33 | -3.37 | 2.33 | -3.37 | 0.37 | -0.60 |
| 2018 | -0.21 | -0.31 | -5.20 | -0.31 | -5.20 | -0.07 | -0.99 |
| 2019 | -0.10 | 0.19 | -4.20 | 0.19 | -4.20 | -0.03 | -0.84 |
| 2020 | -0.26 | -1.21 | -4.35 | -1.21 | -4.35 | 0.38 | -0.27 |
| 2021 | -0.36 | -1.07 | -5.30 | -1.07 | -5.30 | 0.20 | -0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.19

- Top 1% of name-days: 133% of the gross P&L (11% of the absolute contributions); top 10 names: -119%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.49% against 0.27%).
- Against the market: long side 0.52% a year (Sharpe 0.29), short side -0.27% (Sharpe -0.14; positive = its names lagged the market); long share 207%. Raw: long 8.40%, short -8.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -53% | -0.14% | -0.11 | 0.67 |
| mid | 154% | 0.42% | 0.46 | 0.33 |
| high | -2% | -0.00% | -0.27 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.070% | -25.6% | 1658 |
| LXU@2004-01-02 | LXU | -0.057% | -20.8% | 1592 |
| SNTA@2007-02-06 | MDGL | -0.052% | -19.2% | 1129 |
| KPTI@2013-11-06 | KPTI | -0.050% | -18.3% | 1627 |
| STRP@2013-08-01 |  | -0.049% | -17.9% | 495 |
| PRTA@2012-12-21 | PRTA | 0.047% | 17.4% | 1907 |
| YELL@2004-01-02 | YRCW | -0.047% | -17.3% | 1385 |
| TGI@2004-01-02 | TGI | -0.046% | -17.1% | 1503 |
| CTMX@2015-10-08 | CTMX | -0.043% | -16.0% | 945 |
| IRWD@2010-02-03 | IRWD | 0.042% | 15.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00181 | 230.9% | -0.4170% | -15.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00141 | 281.1% | -0.3963% | -14.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00232 | 151.2% | -0.3505% | -12.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00188 | 145.0% | -0.2724% | -10.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00202 | 130.4% | -0.2641% | -9.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00195 | 119.6% | -0.2338% | -8.6% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00193 | 106.0% | -0.2050% | -7.6% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00223 | -91.8% | 0.2049% | 7.6% | yes |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00198 | 101.1% | 0.1998% | 7.4% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00207 | 83.4% | -0.1726% | -6.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | -0.03 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **25,888**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
