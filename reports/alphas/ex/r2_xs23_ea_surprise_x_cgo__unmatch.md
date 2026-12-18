# r2_xs23_ea_surprise_x_cgo__unmatch

SURP (mean of EA1's own-scaled EPS surprise and EA4's own-scaled revenue surprise) at the release; CGO = OW38's institutional cost-basis gain 1 - RP / P(a-1) (ACT 13F filers, 13-quarter average cost, ROLL); m = 1[sign CGO = sign SURP]; SURP on unmatched releases only (m = 0, the complement); decayed over 60 sessions from a+1, truncated at a+50 (decision 12).

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.15** |
| Sharpe, gross, unsmoothed | -0.15 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.08 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.20 / -0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -14% / 17% / 81% |
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.75 |
| IC t-stat (Newey-West, 10 lags) | -2.34 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0028 / -2.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.50 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.58 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.83 |
| Sharpe, net, traded one session later | -0.60 |
| Sharpe, net of the cost model ($100M) | -0.93 |
| annual return, net of 5 bps | -1.44% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.80% / -0.03% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.15 | -0.09 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.15 | -0.09 |
| residual Sharpe after momentum and reversal | 0.08 | -0.11 |
| Sharpe, gross, returns clipped at ±30% | -0.20 | -0.15 |
| rank IC x 100 | -0.13 | -0.17 |
| IC t-stat | -2.34 | -2.37 |
| P&L t-stat, gross, unsmoothed | -0.50 | -0.30 |
| Sharpe, gross, best-net half-life | -0.33 | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.58 | -0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.38 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.15 | **0.08** | -0.32 | -0.03 | 0.26 |
| unsmoothed (h0) | -0.15 | 0.08 | -0.32 | -0.03 | 0.26 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.07 | -0.15 | 0.00 | -0.00 | 0.05 | -0.54 | 0.06 | -0.42 | -0.05 | 0.20 | 0.25 | 0.17 | 0.26 | -0.13 | 0.38 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.83 | -0.15 | -2.35% | 1.68% | 13.3% |
| 2 | -0.68 | -0.20 | -1.86% | 1.08% | 8.5% |
| 5 | -0.62 | -0.23 | -1.64% | 0.78% | 6.2% |
| 10 | -0.61 | -0.28 | -1.58% | 0.61% | 4.9% |
| 20 | -0.60 | -0.32 | -1.55% | 0.50% | 3.9% |
| 40 | -0.59 | -0.33 | -1.48% | 0.41% | 3.3% |
| 60 | -0.58 | -0.33 | -1.44% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.14 | -0.12 | -0.12 | -0.08 | -0.11 | -0.10 | -0.11 | -0.10 | -0.09 | -0.08 | -0.09 | -0.11 | -0.12 | -0.12 | -0.12 | -0.10 | -0.11 | -0.12 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.38 | -1.33 | -1.82 | -1.33 | -1.82 | -1.44 | -1.69 |
| 2013 | -0.04 | -0.09 | -0.88 | -0.09 | -0.88 | -0.13 | -0.45 |
| 2014 | -0.14 | 0.10 | -0.90 | 0.10 | -0.90 | 0.13 | -0.24 |
| 2015 | 0.08 | 0.67 | -0.05 | 0.67 | -0.05 | -0.28 | -0.52 |
| 2016 | 0.02 | 0.23 | -0.49 | 0.23 | -0.49 | -0.38 | -0.66 |
| 2017 | -0.18 | 0.06 | -0.68 | 0.06 | -0.68 | -0.30 | -0.55 |
| 2018 | -0.05 | -0.18 | -0.95 | -0.18 | -0.95 | 1.23 | 0.96 |
| 2019 | -0.40 | -1.69 | -2.45 | -1.69 | -2.45 | -1.61 | -1.88 |
| 2020 | -0.15 | -0.75 | -1.32 | -0.75 | -1.32 | -0.49 | -0.71 |
| 2021 | -0.12 | 0.93 | 0.42 | 0.93 | 0.42 | -0.05 | -0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.15

- Top 1% of name-days: -14% of the gross P&L (17% of the absolute contributions); top 10 names: 81%.
- Returns clipped at ±30%: gross Sharpe -0.20 (return a year -0.56% against -0.44%).
- Against the market: long side -0.90% a year (Sharpe -0.34), short side 0.46% (Sharpe 0.21; positive = its names lagged the market); long share 202%. Raw: long 6.73%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 118% | -0.52% | -0.32 | 0.35 |
| mid | 41% | -0.18% | -0.11 | 0.32 |
| high | -59% | 0.26% | 0.16 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 | IMMU | -0.185% | 42.1% | 586 |
| PRTA@2012-12-21 | PRTA | -0.160% | 36.4% | 737 |
| GME@2004-01-02 | GME | 0.158% | -35.9% | 678 |
| TSRO@2012-06-28 | TSRO | -0.127% | 28.9% | 745 |
| APOL@2004-01-02 | APOL | -0.125% | 28.3% | 450 |
| CIEN@2004-01-02 | CIEN | -0.099% | 22.6% | 585 |
| CATS@2017-04-26 | OTRK | -0.099% | 22.5% | 194 |
| CLVS@2011-11-16 | CLVS | 0.098% | -22.2% | 986 |
| EROS@2013-11-13 | EROS | 0.095% | -21.6% | 335 |
| PBYI@2012-10-19 | PBYI | 0.087% | -19.9% | 1126 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.01259 | 85.8% | 1.0805% | -24.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00715 | 108.0% | -0.7719% | 17.6% |  |
| 2016-07-26 | STRP@2013-08-01 | STRP | -0.02783 | -27.4% | 0.7640% | -17.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00616 | 99.8% | -0.6149% | 14.0% |  |
| 2021-06-28 | CVM@2004-01-02 | CVM | -0.01309 | -45.4% | 0.5945% | -13.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00440 | 134.8% | 0.5939% | -13.5% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00957 | 61.9% | -0.5918% | 13.5% |  |
| 2012-07-11 | CIEN@2004-01-02 | CIEN | 0.07147 | -7.9% | -0.5630% | 12.8% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00749 | -72.0% | 0.5393% | -12.3% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00692 | 76.3% | -0.5286% | 12.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.24 | -0.14 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **56,786**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
