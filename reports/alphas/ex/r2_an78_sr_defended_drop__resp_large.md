# r2_an78_sr_defended_drop__resp_large

As ctrl_resp, ranks 1-1,000 only.

Family AN, catalogue idea AN78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.35 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.37 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 591% / 31% / 38% |
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.32 |
| IC t-stat (Newey-West, 10 lags) | -0.98 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0009 / -0.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.37 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.50 |
| annual return, net of 5 bps | -0.47% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.07% / 0.06% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.57.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.20 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.23 | 0.10 |
| residual Sharpe after momentum and reversal | 0.35 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.24 |
| rank IC x 100 | -0.19 | 0.11 |
| IC t-stat | -0.98 | 0.72 |
| P&L t-stat, gross, unsmoothed | 0.73 | 0.33 |
| Sharpe, gross, best-net half-life | 0.09 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.37 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.35 | **0.35** | -0.07 | 0.05 | 0.03 |
| unsmoothed (h0) | 0.23 | 0.17 | -0.06 | 0.08 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.03 | -0.33 | 0.15 | -0.16 | 0.09 | -0.49 | 0.04 | -0.10 | -0.03 | 0.21 | 0.16 | 0.24 | 0.17 | -0.10 | 0.37 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.71 | 0.23 | -1.55% | 1.81% | 14.4% |
| 2 | -0.37 | 0.35 | -0.76% | 1.24% | 9.8% |
| 5 | -0.35 | 0.30 | -0.66% | 0.98% | 7.8% |
| 10 | -0.33 | 0.24 | -0.58% | 0.74% | 5.9% |
| 20 | -0.33 | 0.17 | -0.53% | 0.56% | 4.4% |
| 40 | -0.33 | 0.10 | -0.52% | 0.42% | 3.3% |
| 60 | -0.30 | 0.09 | -0.47% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | -0.20 | -0.24 | -0.30 | -0.38 | -0.45 | -0.47 | -0.44 | -0.41 | -0.48 | -0.45 | -0.44 | -0.45 | -0.47 | -0.53 | -0.52 | -0.46 | -0.48 | -0.43 | -0.50 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.59 | 0.35 | -0.51 | -0.04 | -1.14 | -0.10 | -0.51 |
| 2013 | 0.45 | -0.45 | -1.20 | -0.32 | -1.27 | 0.19 | -0.30 |
| 2014 | -0.06 | 0.84 | 0.16 | 1.08 | 0.17 | -0.43 | -0.87 |
| 2015 | -0.42 | -1.07 | -1.74 | -0.96 | -1.81 | -1.33 | -1.72 |
| 2016 | 0.59 | -0.01 | -0.73 | -0.76 | -1.76 | 1.45 | 1.07 |
| 2017 | -0.61 | -0.92 | -1.80 | -1.20 | -2.39 | -0.71 | -1.11 |
| 2018 | -0.85 | 1.80 | 0.93 | 2.12 | 0.98 | -0.00 | -0.44 |
| 2019 | -1.23 | 1.07 | 0.41 | 0.44 | -0.35 | 1.34 | 0.94 |
| 2020 | -0.07 | 1.35 | 0.78 | 0.80 | -0.07 | 0.87 | 0.52 |
| 2021 | -0.29 | 0.41 | -0.25 | 1.01 | 0.18 | -0.70 | -1.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.35

- Top 1% of name-days: 591% of the gross P&L (31% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.76% against 0.72%).
- Against the market: long side 0.41% a year (Sharpe 0.17), short side 0.32% (Sharpe 0.22; positive = its names lagged the market); long share 56%. Raw: long 7.71%, short -6.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.08% | 0.10 | 0.14 |
| mid | -41% | -0.30% | -0.22 | 0.25 |
| high | 130% | 0.93% | 0.42 | 0.58 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | -0.154% | -21.4% | 2432 |
| ORCL@2004-01-02 | ORCL | 0.114% | 15.9% | 2432 |
| SPLK@2012-04-19 | SPLK | 0.094% | 13.0% | 2099 |
| PCG@2004-01-02 | PCG | 0.076% | 10.5% | 2432 |
| SHOP@2015-05-21 | SHOP | 0.074% | 10.2% | 1327 |
| TK@2004-01-02 | TK | -0.073% | -10.2% | 1722 |
| ALGN@2004-01-02 | ALGN | 0.073% | 10.1% | 2432 |
| KMRT@2004-01-02 | SHLD | 0.073% | 10.1% | 1470 |
| SOLR@2008-07-24 |  | -0.070% | -9.7% | 506 |
| ALXN@2004-01-02 |  | 0.067% | 9.3% | 2326 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00952 | 74.6% | 0.7103% | 9.9% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00897 | 71.9% | 0.6450% | 9.0% |  |
| 2014-06-24 | VRTX@2004-01-02 | VRTX | 0.01060 | 40.4% | 0.4284% | 6.0% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | 0.00792 | -51.9% | -0.4109% | -5.7% |  |
| 2016-04-06 | VRX@2004-01-02 | VRX | 0.02098 | 18.9% | 0.3972% | 5.5% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | 0.00703 | -51.5% | -0.3615% | -5.0% |  |
| 2019-10-25 | PCG@2004-01-02 | PCG | 0.01162 | -30.6% | -0.3551% | -4.9% |  |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | 0.00736 | 45.6% | 0.3360% | 4.7% |  |
| 2015-12-07 | BLUE@2013-06-19 | BLUE | 0.00892 | -37.5% | -0.3347% | -4.7% |  |
| 2015-07-24 | BIIB@2004-01-02 | BIIB | 0.01474 | -22.1% | -0.3255% | -4.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.23

- Top 1% of name-days: 801% of the gross P&L (33% of the absolute contributions); top 10 names: 50%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.49% against 0.50%).
- Against the market: long side -0.00% a year (Sharpe -0.00), short side 0.50% (Sharpe 0.34; positive = its names lagged the market); long share -0%. Raw: long 6.86%, short -6.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.25% | 0.30 | 0.14 |
| mid | -47% | -0.23% | -0.17 | 0.24 |
| high | 96% | 0.48% | 0.21 | 0.57 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | -0.212% | -42.6% | 2383 |
| ORCL@2004-01-02 | ORCL | 0.112% | 22.5% | 2383 |
| GME@2004-01-02 | GME | -0.102% | -20.5% | 2209 |
| PCG@2004-01-02 | PCG | 0.101% | 20.2% | 2383 |
| FXCM@2010-12-02 | FXCM | 0.097% | 19.4% | 349 |
| SPLK@2012-04-19 | SPLK | 0.094% | 18.9% | 2051 |
| TK@2004-01-02 | TK | -0.090% | -18.0% | 1699 |
| ALGN@2004-01-02 | ALGN | 0.086% | 17.3% | 2383 |
| CREE@2004-01-02 | WOLF | 0.083% | 16.6% | 2383 |
| HLF@2004-12-16 | HLF | 0.081% | 16.3% | 2383 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.01385 | 74.6% | 1.0328% | 20.8% |  |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | 0.02212 | 45.6% | 1.0094% | 20.3% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.01031 | 71.9% | 0.7420% | 14.9% |  |
| 2014-06-24 | VRTX@2004-01-02 | VRTX | 0.01810 | 40.4% | 0.7313% | 14.7% |  |
| 2014-10-10 | SOLR@2008-07-24 | GTAT | 0.01293 | -37.2% | -0.4811% | -9.7% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | 0.00911 | -51.5% | -0.4689% | -9.4% |  |
| 2015-09-28 | HZNP@2011-07-28 | HZNP | 0.02035 | -21.0% | -0.4265% | -8.6% |  |
| 2015-09-30 | HZNP@2011-07-28 | HZNP | 0.02259 | 17.9% | 0.4045% | 8.1% |  |
| 2014-01-14 | GME@2004-01-02 | GME | 0.02015 | -19.9% | -0.4006% | -8.1% |  |
| 2015-03-25 | NSM@2012-03-08 | NSM | 0.02045 | -16.5% | -0.3382% | -6.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.17 | -0.11 |

## Trials

Trials in this window, every evaluation counted: **94,285**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
