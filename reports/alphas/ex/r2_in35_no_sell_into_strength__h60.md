# r2_in35_no_sell_into_strength__h60

IN35: the price is up, the window is open, and the usual sellers are absent. (i) at least 3 distinct officers or directors (people) with a sale (code S, VLINK excluded) known in each of the 3 previous years; (ii) Z(t - 63, t - 1) >= 1.5 (industry-relative log return over sigma63 sqrt(63)); (iii) the firm's usual trading window (catalogue I11: the densest run of its insiders' non-plan trade days by session of the quarter, over 12 previous quarters) opened 10 to 40 sessions before t; (iv) no such sale known in the last 40 sessions; event form: +1 from the first session all hold for H sessions, ending at the first sale known after it; 0 elsewhere; H = 60 (variant d).

Family IN, catalogue idea IN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.02** |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.28 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.06 / 0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 5702% / 36% / -102% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 0.72 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0122 / 1.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.07 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.33 |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -0.48% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.49% / 0.43% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 27% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.02 | -0.28 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.02 | -0.28 |
| residual Sharpe after momentum and reversal | 0.28 | -0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.06 | -0.25 |
| rank IC x 100 | 0.23 | 0.28 |
| IC t-stat | 0.72 | 0.98 |
| P&L t-stat, gross, unsmoothed | 0.07 | -1.01 |
| Sharpe, gross, best-net half-life | -0.07 | -0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.44 |
| best-net half-life | 20 | 20 |
| style R² | 0.14 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.02 | **0.28** | 0.01 | -0.13 | 0.11 |
| unsmoothed (h0) | 0.02 | 0.28 | 0.01 | -0.13 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.24 | -0.22 | -0.06 | 0.10 | -0.07 | -0.15 | 0.06 | 0.29 | -0.02 | 0.08 | -0.01 | -0.10 | -0.08 | -0.06 | -0.05 | 0.14 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.33 | 0.02 | -0.51% | 0.47% | 3.7% |
| 2 | -0.38 | -0.12 | -0.58% | 0.33% | 2.6% |
| 5 | -0.39 | -0.15 | -0.60% | 0.29% | 2.3% |
| 10 | -0.31 | -0.07 | -0.47% | 0.27% | 2.2% |
| 20 | -0.30 | -0.07 | -0.48% | 0.26% | 2.0% |
| 40 | -0.43 | -0.19 | -0.68% | 0.25% | 2.0% |
| 60 | -0.46 | -0.21 | -0.73% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.26 | 0.14 | 0.15 | 0.08 | -0.04 | -0.05 | -0.06 | -0.10 | -0.16 | -0.23 | -0.23 | -0.30 | -0.37 | -0.34 | -0.15 | -0.12 | -0.15 | -0.33 | -0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.98 | -1.94 | -2.47 | -1.94 | -2.47 | -1.25 | -1.60 |
| 2013 | 0.16 | 0.23 | -0.21 | 0.23 | -0.21 | -0.39 | -0.60 |
| 2014 | 0.43 | -0.30 | -0.90 | -0.30 | -0.90 | -0.80 | -1.10 |
| 2015 | -0.55 | 0.92 | 0.24 | 0.92 | 0.24 | 1.27 | 0.89 |
| 2016 | -0.29 | 1.15 | 0.79 | 1.15 | 0.79 | 1.33 | 1.02 |
| 2017 | 3.28 | 0.56 | -0.09 | 0.56 | -0.09 | 0.15 | -0.04 |
| 2018 | -0.04 | 0.05 | -0.49 | 0.05 | -0.49 | -1.21 | -1.46 |
| 2019 | 0.34 | -0.24 | -0.51 | -0.24 | -0.51 | -1.38 | -1.68 |
| 2020 | 1.33 | -0.20 | -0.41 | -0.20 | -0.41 | 0.17 | -0.00 |
| 2021 | nan | n/a | n/a | n/a | n/a | n/a | n/a |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.02

- Top 1% of name-days: 5702% of the gross P&L (36% of the absolute contributions); top 10 names: -102%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.08% against 0.03%).
- Against the market: long side -0.58% a year (Sharpe -0.32), short side 0.67% (Sharpe 0.59; positive = its names lagged the market); long share -616%. Raw: long 2.92%, short -2.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 700% | 0.22% | 0.28 | 0.07 |
| mid | -1386% | -0.44% | -0.53 | 0.08 |
| high | 786% | 0.25% | 0.27 | 0.12 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EGN@2004-01-02 |  | -0.089% | -276.4% | 517 |
| RRC@2004-01-02 | RRC | -0.081% | -252.4% | 630 |
| PCYC@2004-01-02 | PCYC | 0.075% | 235.3% | 317 |
| VPHM@2004-01-02 |  | 0.063% | 195.4% | 110 |
| TCBI@2004-01-02 | TCBI | -0.062% | -192.7% | 684 |
| HELE@2004-01-02 | HELE | 0.058% | 181.7% | 684 |
| HOMB@2006-06-23 | HOMB | 0.053% | 165.4% | 684 |
| GDP@2004-01-02 | GDP | -0.051% | -160.0% | 236 |
| CACC@2004-01-02 | CACC | 0.050% | 154.6% | 622 |
| WCG@2004-07-01 | WCG | -0.049% | -153.1% | 580 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-11-11 | VPHM@2004-01-02 | VPHM | 0.02428 | 25.5% | 0.6191% | 193.5% |  |
| 2014-07-25 | WCG@2004-07-01 | WCG | 0.02410 | -19.8% | -0.4780% | -149.4% |  |
| 2020-03-16 | BLDR@2005-06-22 | BLDR | 0.01874 | -23.3% | -0.4361% | -136.3% |  |
| 2014-07-16 | TWX@2004-01-02 | TWX | 0.02493 | 17.1% | 0.4256% | 133.0% |  |
| 2014-01-08 | FRX@2004-01-02 | FRX | 0.02147 | 17.9% | 0.3851% | 120.4% |  |
| 2020-07-30 | KRA@2009-12-17 | KRA | 0.01553 | -23.7% | -0.3680% | -115.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00295 | 124.5% | -0.3675% | -114.9% |  |
| 2020-03-18 | GDOT@2010-07-22 | GDOT | 0.01220 | -29.7% | -0.3627% | -113.4% |  |
| 2020-03-16 | WLP@2004-01-02 | ANTM | 0.01993 | -17.1% | -0.3413% | -106.7% |  |
| 2020-03-18 | ALGT@2006-12-08 | ALGT | 0.01192 | -28.3% | -0.3377% | -105.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.41 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **73,859**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
