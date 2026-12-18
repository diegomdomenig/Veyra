# r2_ea5_surp_rev_margin_split__ctrl_sp

EA5 control: the plain EPS surprise (actual - consensus EPS) / close[a-1], clipped at +-0.1, on EA5's releases (positive EPS and revenue), linear decay over 42 sessions.

Family EA, catalogue idea EA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.10** |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.06 / -0.13 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.05 / -0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -475% / 14% / -30% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 1.35 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.15 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.29 |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -0.70 |
| annual return, net of 5 bps | -0.44% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.16% / -0.02% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.10 | 0.41 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.05 | 0.20 |
| residual Sharpe after momentum and reversal | -0.06 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.05 | 0.35 |
| rank IC x 100 | 0.09 | 0.09 |
| IC t-stat | 1.35 | 1.23 |
| P&L t-stat, gross, unsmoothed | -0.15 | 0.59 |
| Sharpe, gross, best-net half-life | 0.10 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | 0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.10 | **-0.06** | 0.14 | -0.00 | 0.17 |
| unsmoothed (h0) | -0.05 | -0.13 | 0.10 | -0.01 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.07 | -0.01 | -0.03 | 0.06 | 0.06 | 0.34 | -0.00 | -0.01 | 0.11 | -0.14 | -0.09 | -0.02 | -0.03 | 0.08 | 0.18 | -0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.40 | -0.05 | -2.23% | 1.91% | 15.1% |
| 2 | -1.33 | -0.33 | -1.97% | 1.24% | 9.8% |
| 5 | -1.00 | -0.22 | -1.39% | 0.85% | 6.7% |
| 10 | -0.72 | -0.10 | -0.98% | 0.60% | 4.8% |
| 20 | -0.50 | -0.00 | -0.70% | 0.46% | 3.7% |
| 40 | -0.35 | 0.07 | -0.52% | 0.38% | 3.0% |
| 60 | -0.29 | 0.10 | -0.44% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.04 | 0.07 | 0.03 | 0.01 | 0.03 | 0.03 | 0.04 | 0.04 | 0.05 | 0.08 | 0.07 | 0.05 | 0.05 | 0.05 | 0.05 | 0.02 | 0.02 | 0.03 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.30 | -0.78 | -1.12 | -0.42 | -1.12 | -0.78 | -1.12 |
| 2013 | 0.20 | 0.99 | 0.43 | 1.57 | -0.24 | 0.99 | 0.43 |
| 2014 | 0.08 | 0.98 | 0.42 | 1.24 | -0.68 | 0.98 | 0.42 |
| 2015 | 0.42 | 0.93 | 0.55 | 1.52 | 0.17 | 0.93 | 0.55 |
| 2016 | 0.06 | -1.28 | -1.68 | -0.23 | -1.84 | -1.28 | -1.68 |
| 2017 | 0.24 | 1.04 | 0.60 | 0.22 | -1.49 | 1.04 | 0.60 |
| 2018 | 0.07 | -0.34 | -0.80 | -0.48 | -2.03 | -0.34 | -0.80 |
| 2019 | -0.38 | -1.58 | -2.03 | -2.82 | -4.29 | -1.58 | -2.03 |
| 2020 | -0.17 | -0.27 | -0.64 | -1.83 | -3.00 | -0.27 | -0.64 |
| 2021 | 0.48 | 1.48 | 1.21 | 1.53 | 0.33 | 1.48 | 1.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.10

- Top 1% of name-days: -475% of the gross P&L (14% of the absolute contributions); top 10 names: -30%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.07% against 0.15%).
- Against the market: long side 0.16% a year (Sharpe 0.12), short side -0.02% (Sharpe -0.02; positive = its names lagged the market); long share 116%. Raw: long 7.83%, short -7.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.04% | 0.05 | 0.32 |
| mid | 219% | 0.33% | 0.34 | 0.32 |
| high | -146% | -0.22% | -0.30 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ADM@2004-01-02 | ADM | -0.129% | -84.4% | 2409 |
| TITN@2007-12-06 | TITN | 0.062% | 40.8% | 1044 |
| STMP@2004-01-02 |  | 0.060% | 39.2% | 2332 |
| BF.B@2004-01-02 | BF.B | -0.051% | -33.8% | 2409 |
| NVDA@2004-01-02 | NVDA | 0.045% | 29.3% | 2363 |
| CYBX@2004-01-02 | LIVN | 0.043% | 28.5% | 2409 |
| APOL@2004-01-02 |  | -0.042% | -27.6% | 1176 |
| HZNP@2011-07-28 | HZNP | 0.038% | 25.1% | 1926 |
| MPWR@2004-11-19 | MPWR | -0.036% | -23.6% | 2371 |
| MNK@2013-07-01 | MNK | -0.036% | -23.3% | 1302 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-07 | TITN@2007-12-06 | TITN | -0.03798 | -21.8% | 0.8266% | 54.3% |  |
| 2012-06-21 | MIND@2004-01-02 | MIND | -0.07975 | -5.0% | 0.4021% | 26.4% |  |
| 2012-06-15 | MIND@2004-01-02 | MIND | -0.07652 | 4.6% | -0.3501% | -23.0% |  |
| 2012-06-07 | CYBX@2004-01-02 | CYBX | 0.07445 | 4.6% | 0.3424% | 22.5% |  |
| 2012-06-19 | ADM@2004-01-02 | ADM | 0.09280 | -3.6% | -0.3381% | -22.2% |  |
| 2012-06-11 | VRNT@2004-01-02 | VRNT | 0.08915 | -3.5% | -0.3119% | -20.5% |  |
| 2012-06-29 | MODI@2004-01-02 | MOD | 0.04868 | 6.0% | 0.2903% | 19.1% |  |
| 2012-07-11 | SONC@2004-01-02 | SONC | 0.03090 | -9.4% | -0.2897% | -19.0% |  |
| 2012-06-21 | THO@2004-01-02 | THO | -0.05037 | -5.4% | 0.2702% | 17.7% |  |
| 2012-06-21 | ALOG@2004-01-02 | ALOG | 0.05756 | -4.2% | -0.2420% | -15.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.05

- Top 1% of name-days: 1127% of the gross P&L (15% of the absolute contributions); top 10 names: 66%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.12% against -0.08%).
- Against the market: long side 0.38% a year (Sharpe 0.22), short side -0.47% (Sharpe -0.28; positive = its names lagged the market); long share -401%. Raw: long 8.06%, short -8.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 597% | -0.50% | -0.50 | 0.32 |
| mid | -257% | 0.21% | 0.20 | 0.32 |
| high | -240% | 0.20% | 0.23 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AZZ@2004-01-02 | AZZ | -0.084% | 100.6% | 1434 |
| ADM@2004-01-02 | ADM | -0.076% | 90.7% | 1445 |
| VRA@2010-10-21 | VRA | -0.070% | 83.8% | 1014 |
| TITN@2007-12-06 | TITN | 0.066% | -79.1% | 375 |
| MOV@2004-01-02 | MOV | 0.059% | -70.6% | 1401 |
| KBH@2004-01-02 | KBH | -0.059% | 70.3% | 1428 |
| GBX@2004-01-02 | GBX | 0.057% | -68.5% | 1428 |
| RECN@2004-01-02 | RGP | -0.055% | 65.4% | 1302 |
| WOR@2004-01-02 | WOR | 0.053% | -64.1% | 1470 |
| CYBX@2004-01-02 | LIVN | 0.052% | -62.6% | 1468 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-07 | TITN@2007-12-06 | TITN | -0.03798 | -21.8% | 0.8266% | -99.2% |  |
| 2012-07-13 | SVU@2004-01-02 | SVU | -0.03019 | -13.8% | 0.4152% | -49.8% |  |
| 2012-06-21 | MIND@2004-01-02 | MIND | -0.08045 | -5.0% | 0.4056% | -48.7% |  |
| 2012-06-15 | MIND@2004-01-02 | MIND | -0.08388 | 4.6% | -0.3837% | 46.1% |  |
| 2012-06-13 | FNSR@2004-01-02 | FNSR | -0.05099 | -6.9% | 0.3514% | -42.2% |  |
| 2012-06-07 | CYBX@2004-01-02 | CYBX | 0.07445 | 4.6% | 0.3424% | -41.1% |  |
| 2012-06-21 | THO@2004-01-02 | THO | -0.05974 | -5.4% | 0.3205% | -38.5% |  |
| 2012-06-11 | VRNT@2004-01-02 | VRNT | 0.08767 | -3.5% | -0.3067% | 36.8% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.00635 | 48.1% | 0.3059% | -36.7% |  |
| 2012-06-18 | FNSR@2004-01-02 | FNSR | -0.04916 | 5.7% | -0.2799% | 33.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | 0.15 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **39,048**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
