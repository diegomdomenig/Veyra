# r2_xs23_ea_surprise_x_cgo__cgo_ev

Control: z(CGO) at the release alone, on the same release names; decayed over 60 sessions from a+1, truncated at a+50 (decision 12).

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.36 / -0.33 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.56 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -80% / 17% / 5% |
| rank IC (1 session ahead), mean | 0.0066 |
| IC information ratio, annualised | 1.31 |
| IC t-stat (Newey-West, 10 lags) | 4.17 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0080 / 4.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.61 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.39 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | 0.22 |
| annual return, net of 5 bps | 1.75% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.46% / 0.85% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.21 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.19 | -0.03 |
| residual Sharpe after momentum and reversal | 0.36 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.26 |
| rank IC x 100 | 0.66 | 0.81 |
| IC t-stat | 4.17 | 3.71 |
| P&L t-stat, gross, unsmoothed | 0.61 | -0.11 |
| Sharpe, gross, best-net half-life | 0.52 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.85 | 0.83 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.52 | **0.36** | 0.86 | 0.02 | 0.76 |
| unsmoothed (h0) | 0.19 | -0.33 | 0.94 | 0.01 | 0.80 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.16 | 0.14 | 0.03 | -0.02 | -0.03 | 0.84 | -0.03 | 0.58 | 0.12 | -0.39 | -0.42 | -0.25 | -0.34 | 0.33 | 0.85 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.20 | 0.19 | -0.93% | 1.61% | 12.8% |
| 2 | 0.01 | 0.28 | 0.06% | 1.03% | 8.2% |
| 5 | 0.16 | 0.37 | 0.78% | 0.73% | 5.8% |
| 10 | 0.27 | 0.43 | 1.27% | 0.52% | 4.2% |
| 20 | 0.33 | 0.47 | 1.57% | 0.41% | 3.2% |
| 40 | 0.37 | 0.50 | 1.69% | 0.35% | 2.8% |
| 60 | 0.39 | 0.52 | 1.75% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.66 | 0.69 | 0.70 | 0.71 | 0.72 | 0.73 | 0.75 | 0.74 | 0.76 | 0.76 | 0.76 | 0.74 | 0.73 | 0.71 | 0.69 | 0.70 | 0.72 | 0.74 | 0.74 | 0.77 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.30 | 0.26 | 0.09 | -0.41 | -0.80 | 0.26 | 0.09 |
| 2013 | 0.50 | 0.47 | 0.27 | -0.14 | -0.74 | 0.47 | 0.27 |
| 2014 | -0.02 | 0.64 | 0.42 | -0.56 | -1.19 | 0.64 | 0.42 |
| 2015 | 1.25 | 1.67 | 1.56 | 0.97 | 0.61 | 1.67 | 1.56 |
| 2016 | -0.03 | -1.36 | -1.48 | -1.98 | -2.46 | -1.36 | -1.48 |
| 2017 | 0.62 | 1.13 | 0.98 | 0.49 | -0.02 | 1.13 | 0.98 |
| 2018 | 1.05 | 0.57 | 0.42 | 1.15 | 0.64 | 0.57 | 0.42 |
| 2019 | 0.90 | 0.38 | 0.25 | 0.52 | 0.10 | 0.38 | 0.25 |
| 2020 | 1.09 | 0.79 | 0.70 | 0.30 | 0.06 | 0.79 | 0.70 |
| 2021 | 1.08 | 0.69 | 0.58 | 0.87 | 0.50 | 0.69 | 0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.52

- Top 1% of name-days: -80% of the gross P&L (17% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 2.49% against 2.32%).
- Against the market: long side 1.46% a year (Sharpe 0.61), short side 0.85% (Sharpe 0.30; positive = its names lagged the market); long share 63%. Raw: long 9.11%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.18% | 0.11 | 0.32 |
| mid | 66% | 1.53% | 0.75 | 0.33 |
| high | 26% | 0.60% | 0.30 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APOL@2004-01-02 |  | 0.093% | 4.0% | 1175 |
| WAG@2004-01-02 | WBA | -0.072% | -3.1% | 2399 |
| ITMN@2004-01-02 |  | -0.058% | -2.5% | 475 |
| NVAX@2004-01-02 | NVAX | 0.055% | 2.4% | 925 |
| ATRA@2014-10-16 | ATRA | -0.049% | -2.1% | 1467 |
| MGNX@2013-10-10 | MGNX | -0.049% | -2.1% | 1675 |
| ENPH@2012-03-30 | ENPH | 0.048% | 2.1% | 962 |
| IMMU@2004-01-02 |  | 0.048% | 2.1% | 875 |
| AEGR@2010-10-22 | AEGR | 0.047% | 2.0% | 773 |
| AXSM@2015-11-19 | AXSM | 0.045% | 1.9% | 667 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-21 | THO@2004-01-02 | THO | 0.10138 | -5.4% | -0.5438% | -2.3% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.07016 | 7.6% | -0.5345% | -2.3% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.07157 | 7.3% | -0.5244% | -2.3% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.03174 | -15.2% | 0.4818% | 2.1% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.04372 | 11.0% | -0.4806% | -2.1% |  |
| 2012-06-21 | NAV@2004-01-02 | NAV | -0.06095 | -6.8% | 0.4145% | 1.8% |  |
| 2012-06-19 | GIII@2004-01-02 | GIII | -0.06522 | 6.1% | -0.4004% | -1.7% |  |
| 2012-06-11 | GIII@2004-01-02 | GIII | -0.11742 | -3.3% | 0.3816% | 1.6% |  |
| 2012-07-19 | WAG@2004-01-02 | WAG | -0.03166 | 11.8% | -0.3731% | -1.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00207 | 170.8% | -0.3541% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.19

- Top 1% of name-days: -316% of the gross P&L (17% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 1.02% against 0.92%).
- Against the market: long side 1.29% a year (Sharpe 0.51), short side -0.38% (Sharpe -0.12; positive = its names lagged the market); long share 142%. Raw: long 8.94%, short -8.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -31% | -0.28% | -0.16 | 0.32 |
| mid | 112% | 1.03% | 0.47 | 0.32 |
| high | 19% | 0.17% | 0.08 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APOL@2004-01-02 |  | 0.097% | 10.6% | 883 |
| NAV@2004-01-02 |  | 0.086% | 9.4% | 1835 |
| GME@2004-01-02 | GME | 0.079% | 8.6% | 1577 |
| IMMU@2004-01-02 | IMMU | 0.067% | 7.3% | 597 |
| TSLA@2010-06-29 | TSLA | 0.067% | 7.2% | 1846 |
| AXSM@2015-11-19 | AXSM | 0.066% | 7.2% | 524 |
| ATI@2004-01-02 | ATI | -0.058% | -6.3% | 1743 |
| OCZ@2010-04-23 | OCZ | -0.053% | -5.8% | 50 |
| WAG@2004-01-02 | WBA | -0.052% | -5.6% | 1889 |
| BE@2018-07-25 | BE | -0.051% | -5.5% | 388 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.08915 | 7.3% | -0.6533% | -7.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00284 | 170.8% | -0.4846% | -5.3% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.06356 | 7.6% | -0.4842% | -5.3% |  |
| 2012-06-12 | NAV@2004-01-02 | NAV | -0.08514 | -5.5% | 0.4710% | 5.1% |  |
| 2012-06-21 | THO@2004-01-02 | THO | 0.08512 | -5.4% | -0.4566% | -5.0% |  |
| 2012-06-13 | NAV@2004-01-02 | NAV | -0.08775 | -4.5% | 0.3943% | 4.3% |  |
| 2012-07-19 | OCZ@2010-04-23 | OCZ | -0.01678 | 23.0% | -0.3864% | -4.2% |  |
| 2012-06-11 | GIII@2004-01-02 | GIII | -0.11742 | -3.3% | 0.3816% | 4.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00212 | 168.1% | -0.3557% | -3.9% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | 0.00640 | 52.1% | 0.3338% | 3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.79 | 0.83 |

## Trials

Trials in this window, every evaluation counted: **56,660**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
