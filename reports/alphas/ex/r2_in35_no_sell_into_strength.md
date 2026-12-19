# r2_in35_no_sell_into_strength

IN35: the price is up, the window is open, and the usual sellers are absent. (i) at least 3 distinct officers or directors (people) with a sale (code S, VLINK excluded) known in each of the 3 previous years; (ii) Z(t - 63, t - 1) >= 1.5 (industry-relative log return over sigma63 sqrt(63)); (iii) the firm's usual trading window (catalogue I11: the densest run of its insiders' non-plan trade days by session of the quarter, over 12 previous quarters) opened 10 to 40 sessions before t; (iv) no such sale known in the last 40 sessions; score +1 while all hold, for at most 40 sessions of a run, 0 elsewhere.

Family IN, catalogue idea IN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.08** |
| Sharpe, gross, unsmoothed | -0.21 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.36 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.09 / -0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 701% / 30% / 240% |
| rank IC (1 session ahead), mean | 0.0077 |
| IC information ratio, annualised | 1.05 |
| IC t-stat (Newey-West, 10 lags) | 0.64 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0241 / 1.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.61 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | -0.02% |
| daily turnover | 0.8% |
| cost-model cost a year | 0.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.27% / 0.39% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 3% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.08 | -0.16 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.21 | -0.28 |
| residual Sharpe after momentum and reversal | 0.36 | 0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.09 | -0.14 |
| rank IC x 100 | 0.77 | 0.95 |
| IC t-stat | 0.64 | 1.33 |
| P&L t-stat, gross, unsmoothed | -0.61 | -0.97 |
| Sharpe, gross, best-net half-life | 0.08 | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | -0.20 |
| best-net half-life | 20 | 20 |
| style R² | 0.25 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.08 | **0.36** | 0.01 | -0.12 | 0.13 |
| unsmoothed (h0) | -0.21 | 0.15 | -0.01 | -0.13 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.26 | -0.26 | -0.05 | 0.15 | -0.09 | -0.22 | 0.05 | 0.38 | -0.01 | 0.05 | -0.03 | -0.11 | -0.14 | -0.09 | -0.02 | 0.25 | 0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | -0.21 | -0.43% | 0.19% | 1.5% |
| 2 | -0.29 | -0.18 | -0.32% | 0.11% | 0.9% |
| 5 | -0.39 | -0.29 | -0.45% | 0.10% | 0.8% |
| 10 | -0.14 | -0.05 | -0.17% | 0.09% | 0.7% |
| 20 | -0.02 | 0.08 | -0.02% | 0.10% | 0.8% |
| 40 | -0.14 | -0.02 | -0.18% | 0.11% | 0.9% |
| 60 | -0.19 | -0.06 | -0.27% | 0.13% | 1.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.77 | 0.78 | 0.61 | 0.96 | 1.09 | 0.62 | 0.61 | 0.72 | 1.21 | 1.15 | 1.30 | 0.19 | 0.53 | 1.35 | 1.64 | 1.72 | 0.86 | 1.10 | 0.35 | 0.81 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2015 | -1.24 | 1.20 | 0.96 | 1.82 | 1.11 | 1.20 | 0.96 |
| 2016 | nan | 1.23 | 1.12 | n/a | n/a | 1.23 | 1.12 |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | -0.33 | -0.36 | -0.60 | 0.22 | -0.62 | -0.36 | -0.60 |
| 2019 | 10.89 | -1.98 | -2.18 | -1.11 | -1.25 | -1.98 | -2.18 |
| 2020 | 2.06 | -0.20 | -0.33 | -1.12 | -1.34 | -0.20 | -0.33 |
| 2021 | nan | n/a | n/a | n/a | n/a | n/a | n/a |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.08

- Top 1% of name-days: 701% of the gross P&L (30% of the absolute contributions); top 10 names: 240%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.11% against 0.10%).
- Against the market: long side -0.27% a year (Sharpe -0.19), short side 0.39% (Sharpe 0.53; positive = its names lagged the market); long share -226%. Raw: long 1.99%, short -1.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 124% | 0.13% | 0.23 | 0.03 |
| mid | 36% | 0.04% | 0.08 | 0.03 |
| high | -60% | -0.06% | -0.08 | 0.05 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLWS@2004-01-02 | FLWS | 0.078% | 75.3% | 94 |
| IDTI@2004-01-02 | IDTI | -0.075% | -72.9% | 174 |
| BIO@2004-01-02 | BIO | 0.067% | 65.0% | 268 |
| PXD@2004-01-02 | PXD | 0.067% | 64.9% | 268 |
| HPY@2005-08-11 | HPY | 0.061% | 58.8% | 105 |
| PLCM@2004-01-02 | PLCM | -0.059% | -57.3% | 105 |
| ALEX@2004-01-02 | MATX | 0.058% | 55.8% | 268 |
| ACTG@2004-01-02 | ACTG | -0.056% | -54.5% | 76 |
| ANSS@2004-01-02 | ANSS | 0.055% | 53.2% | 268 |
| GLW@2004-01-02 | GLW | 0.053% | 51.6% | 268 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-02-02 | IDTI@2004-01-02 | IDTI | 0.02036 | -26.8% | -0.5453% | -52.8% |  |
| 2020-07-10 | ALEX@2004-01-02 | MATX | 0.01432 | 33.4% | 0.4778% | 46.2% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00291 | 124.5% | -0.3628% | -35.1% |  |
| 2020-03-17 | ALGT@2006-12-08 | ALGT | 0.01741 | 17.6% | 0.3067% | 29.7% |  |
| 2020-03-17 | CRI@2004-01-02 | CRI | 0.01537 | 17.4% | 0.2671% | 25.8% |  |
| 2020-03-17 | ANSS@2004-01-02 | ANSS | 0.01836 | 13.5% | 0.2486% | 24.1% |  |
| 2020-03-24 | PXD@2004-01-02 | PXD | 0.01301 | 18.5% | 0.2406% | 23.3% |  |
| 2015-10-23 | ACTG@2004-01-02 | ACTG | 0.01519 | -15.8% | -0.2402% | -23.2% |  |
| 2020-03-17 | CHCO@2004-01-02 | CHCO | 0.01879 | 12.6% | 0.2358% | 22.8% |  |
| 2020-03-18 | MHP@2004-01-02 | SPGI | 0.01547 | -15.2% | -0.2350% | -22.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.21

- Top 1% of name-days: -221% of the gross P&L (36% of the absolute contributions); top 10 names: -61%.
- Returns clipped at ±30%: gross Sharpe -0.19 (return a year -0.21% against -0.23%).
- Against the market: long side -0.41% a year (Sharpe -0.30), short side 0.19% (Sharpe 0.37; positive = its names lagged the market); long share 189%. Raw: long 1.16%, short -1.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | -0.03% | -0.07 | 0.01 |
| mid | 26% | -0.06% | -0.14 | 0.01 |
| high | 59% | -0.14% | -0.22 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| COLM@2004-01-02 | COLM | 0.044% | -19.0% | 83 |
| BIO@2004-01-02 | BIO | 0.042% | -18.2% | 83 |
| CD@2004-01-02 | CAR | -0.040% | 17.2% | 83 |
| MTH@2004-01-02 | MTH | 0.035% | -14.8% | 83 |
| VFC@2004-01-02 | VFC | -0.032% | 13.6% | 83 |
| ANSS@2004-01-02 | ANSS | 0.031% | -13.3% | 83 |
| MHP@2004-01-02 | SPGI | 0.031% | -13.3% | 83 |
| CRI@2004-01-02 | CRI | 0.029% | -12.5% | 83 |
| NDSN@2004-01-02 | NDSN | 0.027% | -11.5% | 83 |
| GES@2004-01-02 | GES | -0.025% | 10.9% | 83 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.00338 | 124.5% | -0.4204% | 18.0% |  |
| 2020-03-18 | GDOT@2010-07-22 | GDOT | 0.01317 | -29.7% | -0.3915% | 16.8% |  |
| 2020-03-17 | ALGT@2006-12-08 | ALGT | 0.01741 | 17.6% | 0.3067% | -13.2% |  |
| 2020-03-17 | CRI@2004-01-02 | CRI | 0.01537 | 17.4% | 0.2671% | -11.5% |  |
| 2020-03-17 | ANSS@2004-01-02 | ANSS | 0.01836 | 13.5% | 0.2486% | -10.7% |  |
| 2020-03-19 | FOXF@2013-08-08 | FOXF | 0.01307 | 18.7% | 0.2446% | -10.5% |  |
| 2020-03-17 | CHCO@2004-01-02 | CHCO | 0.01879 | 12.6% | 0.2358% | -10.1% |  |
| 2020-05-29 | CGNX@2004-01-02 | CGNX | 0.02318 | -10.0% | -0.2316% | 9.9% |  |
| 2020-03-17 | GLW@2004-01-02 | GLW | 0.01755 | 13.1% | 0.2302% | -9.9% |  |
| 2020-03-17 | BAX@2004-01-02 | BAX | 0.01823 | 12.5% | 0.2277% | -9.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.88 | 1.29 | 0.45 |

## Trials

Trials in this window, every evaluation counted: **73,285**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
