# r2_xs23_ea_surprise_x_cgo__xlt_unmatch_o50vs

SURP (mean of EA1's own-scaled EPS surprise and EA4's own-scaled revenue surprise) at the release; CGO = OW38's institutional cost-basis gain 1 - RP / P(a-1) (ACT 13F filers, 13-quarter average cost, ROLL); m = 1[sign CGO = sign SURP]; own-scale SURP on the other releases (complement of __xlt_match_o50vs); held flat from a to a+50 (51 sessions: the drift window the event study shows), inverse-volatility sizing.

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.24** |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.06 / -0.07 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.30 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -317% / 16% / -41% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 1.38 |
| IC t-stat (Newey-West, 10 lags) | 3.89 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0035 / 2.87 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.28 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | -0.17% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.70% / -0.31% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.24 | 0.21 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.09 | -0.05 |
| residual Sharpe after momentum and reversal | 0.06 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.30 | 0.26 |
| rank IC x 100 | 0.24 | 0.22 |
| IC t-stat | 3.89 | 3.36 |
| P&L t-stat, gross, unsmoothed | 0.28 | -0.15 |
| Sharpe, gross, best-net half-life | 0.24 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.36 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.24 | **0.06** | 0.22 | -0.02 | 0.35 |
| unsmoothed (h0) | 0.09 | -0.07 | 0.20 | -0.01 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.12 | 0.11 | 0.08 | -0.05 | 0.10 | 0.53 | 0.03 | 0.27 | 0.11 | -0.25 | -0.23 | -0.22 | -0.16 | 0.31 | 0.36 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.73 | 0.09 | -1.45% | 1.42% | 11.3% |
| 2 | -0.49 | 0.16 | -0.85% | 0.90% | 7.2% |
| 5 | -0.32 | 0.20 | -0.55% | 0.66% | 5.2% |
| 10 | -0.31 | 0.13 | -0.53% | 0.53% | 4.2% |
| 20 | -0.28 | 0.11 | -0.48% | 0.45% | 3.6% |
| 40 | -0.18 | 0.18 | -0.30% | 0.39% | 3.1% |
| 60 | -0.10 | 0.24 | -0.17% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.23 | 0.25 | 0.24 | 0.25 | 0.26 | 0.25 | 0.22 | 0.22 | 0.20 | 0.18 | 0.17 | 0.18 | 0.18 | 0.19 | 0.17 | 0.17 | 0.15 | 0.15 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.20 | -1.31 | -1.63 | 0.01 | -0.53 | -1.31 | -1.63 |
| 2014 | 0.10 | 1.00 | 0.38 | -0.45 | -1.74 | 1.00 | 0.38 |
| 2015 | 0.45 | 1.65 | 1.26 | 1.73 | 0.69 | 1.65 | 1.26 |
| 2016 | 0.27 | -1.95 | -2.31 | -1.85 | -2.86 | -1.95 | -2.31 |
| 2017 | 0.39 | 1.60 | 1.19 | 0.70 | -0.42 | 1.60 | 1.19 |
| 2018 | 0.25 | 1.05 | 0.64 | 0.97 | -0.18 | 1.05 | 0.64 |
| 2019 | -0.13 | -1.05 | -1.43 | -0.85 | -1.89 | -1.05 | -1.43 |
| 2020 | 0.41 | 0.82 | 0.56 | 0.33 | -0.31 | 0.82 | 0.56 |
| 2021 | 0.20 | 1.23 | 0.76 | 0.17 | -0.49 | 1.23 | 0.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.24

- Top 1% of name-days: -317% of the gross P&L (16% of the absolute contributions); top 10 names: -41%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.49% against 0.40%).
- Against the market: long side 0.70% a year (Sharpe 0.50), short side -0.31% (Sharpe -0.24; positive = its names lagged the market); long share 180%. Raw: long 6.93%, short -6.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 95% | 0.38% | 0.39 | 0.27 |
| mid | -17% | -0.07% | -0.07 | 0.29 |
| high | 22% | 0.09% | 0.10 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ATU@2004-01-02 | EPAC | -0.139% | -34.5% | 2150 |
| AVAV@2007-01-23 | AVAV | 0.088% | 21.9% | 2145 |
| ESL@2004-01-02 |  | -0.083% | -20.5% | 1459 |
| FIVN@2014-04-04 | FIVN | 0.078% | 19.2% | 1299 |
| GBX@2004-01-02 | GBX | -0.063% | -15.7% | 2141 |
| SPLK@2012-04-19 | SPLK | 0.058% | 14.3% | 2154 |
| SHOP@2015-05-21 | SHOP | 0.057% | 14.1% | 1176 |
| GME@2004-01-02 | GME | -0.057% | -14.0% | 1684 |
| MFRM@2011-11-18 |  | -0.054% | -13.5% | 833 |
| INTU@2004-01-02 | INTU | -0.049% | -12.2% | 2106 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-17 | AVAV@2007-01-23 | AVAV | 0.07461 | 14.1% | 1.0550% | 26.2% |  |
| 2013-06-27 | ATU@2004-01-02 | ATU | -0.14177 | 2.9% | -0.4041% | -10.0% |  |
| 2013-06-21 | CMN@2004-01-02 | CMN | 0.09137 | 4.1% | 0.3702% | 9.2% |  |
| 2013-07-01 | BKS@2004-01-02 | BKS | -0.03951 | 9.0% | -0.3540% | -8.8% |  |
| 2013-06-20 | ESL@2004-01-02 | ESL | -0.15682 | -2.3% | 0.3533% | 8.8% |  |
| 2013-07-11 | JOYG@2004-01-02 | JOY | 0.08430 | 4.2% | 0.3521% | 8.7% |  |
| 2013-06-19 | ESL@2004-01-02 | ESL | -0.16226 | -2.1% | 0.3359% | 8.3% |  |
| 2013-06-18 | CMN@2004-01-02 | CMN | 0.12121 | 2.7% | 0.3269% | 8.1% |  |
| 2013-06-20 | HRB@2004-01-02 | HRB | 0.10469 | -3.0% | -0.3095% | -7.7% |  |
| 2013-06-19 | CMN@2004-01-02 | CMN | 0.12457 | -2.4% | -0.2984% | -7.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.09

- Top 1% of name-days: -781% of the gross P&L (14% of the absolute contributions); top 10 names: -177%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.34% against 0.18%).
- Against the market: long side 0.50% a year (Sharpe 0.32), short side -0.35% (Sharpe -0.20; positive = its names lagged the market); long share 327%. Raw: long 6.74%, short -6.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 115% | 0.21% | 0.19 | 0.27 |
| mid | -22% | -0.04% | -0.04 | 0.29 |
| high | 6% | 0.01% | 0.01 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.137% | -76.4% | 1018 |
| ATU@2004-01-02 | EPAC | -0.111% | -61.9% | 765 |
| AVAV@2007-01-23 | AVAV | 0.106% | 59.0% | 445 |
| JOYG@2004-01-02 |  | -0.073% | -40.5% | 435 |
| BKS@2004-01-02 | BKS | -0.067% | -37.3% | 388 |
| MOV@2004-01-02 | MOV | 0.066% | 36.9% | 818 |
| INTU@2004-01-02 | INTU | -0.056% | -31.1% | 357 |
| GE@2004-01-02 | GE | 0.054% | 30.1% | 1015 |
| ESL@2004-01-02 | ESL | -0.050% | -28.1% | 552 |
| ZFGN@2014-06-19 | ZFGN | -0.049% | -27.6% | 196 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-17 | AVAV@2007-01-23 | AVAV | 0.07067 | 14.1% | 0.9992% | 55.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00640 | 134.8% | -0.8627% | -48.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00601 | 92.7% | -0.5573% | -31.2% |  |
| 2013-06-20 | JOYG@2004-01-02 | JOY | 0.15887 | -3.5% | -0.5520% | -30.8% |  |
| 2013-06-27 | ATU@2004-01-02 | ATU | -0.17237 | 2.9% | -0.4913% | -27.5% |  |
| 2013-07-01 | BKS@2004-01-02 | BKS | -0.05439 | 9.0% | -0.4873% | -27.2% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00709 | 67.9% | -0.4810% | -26.9% |  |
| 2013-06-26 | BKS@2004-01-02 | BKS | -0.07493 | 5.4% | -0.4080% | -22.8% |  |
| 2016-07-20 | ZFGN@2014-06-19 | ZFGN | 0.00774 | -52.0% | -0.4024% | -22.5% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | -0.00921 | 43.4% | -0.4002% | -22.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.37 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **60,496**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
