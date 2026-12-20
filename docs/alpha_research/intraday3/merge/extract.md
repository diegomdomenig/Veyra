[LL1] `sector_leader_shock_followers` — small names follow a sector leader's sharp move | lead-lag · event-triggered · 15-90 min (H) | PA
  T: When one of the largest firms in an industry makes a sharp idiosyncratic move inside the day, part of it is news about the whole industry. Market makers in the leader reprice in seconds; smaller, less watched names in the same industry reprice over minutes to an hour because nobody is quoting them against the leader.
  U: long or short an equal-weighted basket of followers (same SIC2, market cap below the industry median, not `stale`), hedged with the sector ETF. Leaders: the 5 largest caps per SIC2 with at least 15 members.
  I: leader's 15-minute residual return versus SPY at `T` (5-minute grid); followers' residual returns over the same window; market cap and betas from the previous session.
  R: trigger at `T` (10:00-15:00) when a leader's 15-minute SPY-residual `|z| >= 4`. Followers = industry names whose own residual move over the window is under 25% of `b_i,leader × leader move` (beta to the leader from 60 sessions of 5-minute returns). Enter `V2` at `T` in the leader's direction, exit `V2` at `T+60 min` or

[LL2] `leader_shock_news_content_split` — follow industry news, fade firm-specific sympathy | event · event-triggered · 30 min to close (C) | PA
  T: A leader's shock helps peers only if its cause is shared (demand, pricing, regulation, input costs). If the cause is firm-specific (accounting, management, a lawsuit, share loss to rivals), peers should not move, or should move the opposite way. Traders reacting in the first minutes cannot tell, so peers move the same way in both cases; the firm-specific cases then reverse and the shared cases continue.
  U: basket of the leader's 10 heaviest `tnic3` peers in `L1000`, sector-ETF hedged.
  I: LL1's trigger; the Benzinga article(s) tagging the leader with `published` in `[T-60 min, T)`, scored by a language model before `T` (questions: "Is the cause specific to this company or shared by its industry? If shared, same sign for competitors or opposite?
  R: at `T` (leader's 30-minute residual `|z| >= 4` with a qualifying article): class S (shared, same sign) → trade peers in the leader's direction; class F (firm-specific) → trade peers against the move they have already made, if their own residual `|z| >= 1.5` in the leader's direction; class R (rival gains) → trade peers

[LL3] `size_tier_diffusion` — large-cap industry return predicts the small-cap tier | lead-lag · cross-sectional (industries) · 30 min (M) | PB
  T: Without waiting for a shock: at every half hour, the return of an industry's large-cap tier over the last 30 minutes predicts the small-cap tier's return over the next 30, because small names incorporate common industry information more slowly.
  U: for each SIC2 with at least 20 members, the bottom-half-by-cap basket; long the industries whose gap is largest, short the smallest; market-neutral by construction.
  I: 30-minute returns of cap tiers ending at `T`, each minus the SPY return.
  R: at `T` in {10:00, 10:30, ..., 15:00}: signal_k = top-quintile-cap tier residual return minus bottom-half tier residual return of industry k over the last 30 minutes (the gap not yet closed). Long the small tier of the top 20% of industries by signal, short the bottom 20%, `V2` at `T`, exit `V2` at `T+30`; keep position

[LL4] `price_delay_followers` — trade only the names that are measurably slow | lead-lag · cross-sectional · 30-60 min (H) | PA
  T: Slowness is a persistent stock characteristic (few market makers, low institutional attention, wide spread). Estimate each stock's intraday price delay and trade sector and market moves only through the slow names, where the remaining drift is concentrated.
  U: all 2,000; long-short within sector, sector-ETF neutral.
  I: delay_i = 1 - R2(contemporaneous only) / R2(contemporaneous + 6 lags) from regressing the stock's 5-minute returns on its sector ETF's, trailing 60 sessions, known the previous session; plus the lag coefficients themselves.
  R: at `T` every 30 minutes 10:00-15:00: predicted catch-up_i = sum over lags of `lagbeta_i,l × r_ETF,(T-l)`. Rank within sector among the top tercile of delay; long the top decile of predicted catch-up, short the bottom decile, `V2`, hold 30 minutes; only enter if `|predicted| >= 10 bp`.

[LL5] `turnover_lead` — high-turnover names lead low-turnover names of the same size | lead-lag · cross-sectional · 30-60 min (H) | PB
  T: Holding size fixed, stocks that trade more incorporate common news faster. So within a size bucket and sector, the recent return of the high-turnover half predicts the low-turnover half.
  U: all 2,000 in 3 size buckets × sector; trade the low-turnover half.
  I: trailing 21-session turnover (previous session); 60-minute returns to `T`.
  R: at 10:30, 12:00, 13:30, 15:00: for each sector × size cell with at least 16 names, signal = equal-weighted return of the high-turnover half minus the low-turnover half over the last 60 minutes. Long the low-turnover half of the top-quintile cells, short the bottom quintile, `V2`, hold 60 min.

[LL6] `attention_lag_followers` — the lag is longest where attention is lowest today | lead-lag · event-triggered · 30 min to close (C) | PB
  T: A follower's catch-up speed depends on who is looking at it right now. Followers with no news today, a low trade count so far, and a market busy with other firms' earnings are repriced last.
  U: followers from LL1 or LL13 triggers; all 2,000.
  I: the LL1 trigger; follower's `trades` count today to `T` relative to its 20-session average for the same window; Benzinga article count for the follower in the last 5 sessions; number of earnings releases in the universe today (item 2.02 8-Ks accepted since the
  R: on an LL1 trigger, split followers into attention terciles by (relative trade count, 5-session article count). Trade only the low-attention tercile in the leader's direction, `V2` at `T`, exit `MOC`.

[LL7] `stale_trade_catchup` — names that have not traded through an index shock | lead-lag · event-triggered · 1-10 min (M) | PB
  T: After a fast index move, a stock with no prints for several minutes still shows its old last price; its next trades occur at the beta-adjusted level. The "return" is only capturable if the quote is stale too, which happens when the liquidity provider is slow or the resting orders are retail limit orders.
  U: ranks 500-2,000 (minutes without trades are rare above); unhedged or SPY-hedged.
  I: SPY 5-minute return `|z| >= 4` ending at `T`; per stock, minutes since the last bar; beta to SPY. **Needs an NBBO build for the sample of triggers** (the follower's quotes in `[T-5 min, T+10 min]`) to know whether the stale price was tradable.
  R: at `T`: stocks with no bar in `[T-5, T)` and beta of at least 0.8. Fair move = beta × SPY move since the stock's last trade. Send `LMT` at the last trade price adjusted by 25% of the fair move, wait 3 minutes; exit `V2` 10 minutes after the fill. With quotes: take the stale ask (bid) directly if it is better than fair 

[LL8] `open_gap_beta_catchup` — opening gaps that under-reflect the sector's overnight move | lead-lag · cross-sectional at 09:35 · 30-90 min (H) | PA
  T: Overnight, index and sector ETFs trade actively pre-market while most single stocks do not. A stock's opening print can under-reflect the sector gap when the opening auction is thin; the remainder arrives in the first hour.
  U: `L1000` and, separately, `S`; long-short within sector, sector-neutral.
  I: stock's gap = opening auction price / previous adjusted close (dividends and splits are known at the open); sector ETF gap measured the same way; daily beta; `open_auction_volume` relative to its 20-session median; no-news flag.
  R: at 09:35, on days when the sector ETF's gap `|z| >= 1.5`: shortfall_i = `b_i × gap_ETF - gap_i` (no-news names only). Long the top decile of shortfall, short the bottom decile within sector; enter `V2` at 09:35, exit `V2` at 10:30.

[LL9] `lasso_sparse_leadlag` — a rolling sparse regression finds today's leaders | lead-lag · time series per stock · 1-5 min (M) | PC
  T: Which stocks lead which changes hour by hour (whoever has news). A LASSO of each stock's 1-minute return on every other stock's lagged returns over the last 30 minutes picks those short-lived predictors without anyone naming them.
  U: `L300` as targets (cost); all `L1000` plus the 33 ETFs as candidate predictors.
  I: 1-minute returns for the trailing 30 minutes (3 lags). Bid-ask bounce must be handled: use bar-VWAP-to-bar-VWAP returns where bar VWAP exists.
  R: every minute 10:00-15:45 fit the LASSO (penalty chosen on the previous day) for each target; forecast the next 1-minute return; trade only when `|forecast|` exceeds 1.5 × the half-spread estimate; `LMT` at the near touch for 1 minute, exit after 5 minutes or on a forecast sign flip.

[LL10] `asymmetric_leadlag_graph` — a slow-moving graph of who leads whom at 5 minutes | lead-lag · cross-sectional · 15-60 min (H) | PB
  T: Beyond size, some pairs have stable lead-lag (a bellwether and its satellites, a dominant customer, the most liquid name of a niche). Estimate the asymmetry of cross-correlations at 5-minute lags over the past month and trade followers on their leaders' last move.
  U: all 2,000; leader-follower edges restricted to pairs in the same SIC2 or connected in any economic graph (to limit false discoveries).
  I: trailing 20 sessions of 5-minute sector-residual returns (previous session); asymmetry `A_ij = sum over lags 1-3 of corr(r_i,t-l, r_j,t) - corr(r_j,t-l, r_i,t)`; keep each follower's 5 strongest leaders with `A > 0` and a t-statistic above 3.
  R: every 15 minutes 10:00-15:15: predicted_j = weighted sum of leaders' last 15-minute residual returns × estimated lag betas. Long the top 5%, short the bottom 5% of predicted across the universe when `|predicted| >= 8 bp`; `V2`; hold 30 min; sector-neutral.

[LL11] `leadingness_sorted_portfolios` — global leaders versus global followers | lead-lag · time series on a basket · 30 min (M) | PC
  T: Rank every stock by how much it tends to lead the rest (row sums of LL10's asymmetry matrix). The leader portfolio's recent market-residual return then forecasts the follower portfolio's next return: a timing signal for a basket.
  U: follower basket (bottom quintile of leadingness, `L1000`) against SPY.
  I: leadingness from the trailing 20 sessions; the leader basket's 30-minute return minus beta × SPY, ending at `T`.
  R: at each half hour, if the leader basket's residual 30-minute `|z| >= 2`, go long (short) the follower basket against SPY in that direction, `V2`, exit after 30 min.

[LL12] `intraday_industry_momentum_laggards` — the morning's winning industries, bought through their laggards | momentum · cross-sectional (industries, then stocks) · noon to close (C) | PA
  T: Industry-level information arriving in the morning is absorbed over the whole day. Industries that lead by noon keep outperforming, and the cheapest way to own the remainder is through members that have moved least relative to their beta.
  U: SIC2 industries with at least 15 members; trade the laggard half of each selected industry; long-short, market-neutral.
  I: industry equal-weighted return from the previous close to 12:00 minus SPY; member returns over the same span.
  R: at 12:00 rank industries by residual return since the previous close. Long the laggard half (by residual versus `b_i` × industry) of the top 3 industries, short the laggard half of the bottom 3 (no-news names only). Enter `V2` at 12:00, exit `MOC`.

[LL13] `etf_jump_member_catchup` — a sector ETF jumps, slow members follow | lead-lag · event-triggered · 5-45 min (H) | PA
  T: Sector views are increasingly expressed through the ETF first (it is the cheapest instrument). An ETF jump on volume is then passed to members by arbitrageurs, heaviest and most liquid members first; small or lightly weighted members follow last.
  U: members of the 22 sector and industry ETFs (by SIC mapping), ranks 300-2,000 as followers.
  I: ETF 5-minute return and volume to `T`; SPY's return in the same window; members' returns.
  R: trigger when the ETF's 5-minute SPY-residual `|z| >= 4` and its 5-minute volume is at least 3× its time-of-day norm. Followers = mapped members whose move over the window is under 30% of `b_i` × ETF move. Enter `V2` at `T`, exit `V2` at `T+30`; hedge with the ETF itself.

[LL14] `heavyweight_drag_fade` — unrelated members dragged by a heavyweight's own news | reversal · event-triggered · hours to next close (O) | PA
  T: When a top holding of a sector ETF moves on its own news (earnings, a lawsuit), the ETF moves mechanically, and ETF arbitrage and sector-basket hedging push every member the same way, including members whose business is unrelated. That pressure is non-fundamental and reverses.
  U: members of the same sector SPDR that are *not* economic peers of the heavyweight (different SIC2 and not among its 100 `tnic3` peers), `L1000`; hedged with SPY (not the sector ETF, which carries the heavyweight).
  I: heavyweight = a member with an estimated ETF weight of at least 5% (cap share among estimated S&P 500 members of that sector; previous session) with a news-day move of `|z_daily| >= 4` from the previous close to `T`; non-peers' residual returns versus SPY to `
  R: at 11:00 on a trigger day: among non-peers with no news, rank by the residual move in the heavyweight's direction; fade the top quintile (those dragged most). Enter `V2` at 11:00, exit next day's `MOC`.

[LL15] `heavyweight_true_peer_follow` — the same event, for real peers | lead-lag · event-triggered · to close (C) | PB
  T: The mirror of LL14: true peers of the heavyweight deserve to move, yet their first reaction is dominated by the mechanical ETF beta (too uniform across members). Peers with high economic similarity should move more than their ETF beta implies, and that excess arrives later.
  U: the heavyweight's 10 closest `tnic3` peers in `L1000`, hedged with the sector ETF.
  I: as LL14; `tnic3` weights (known from 1 July of the following year).
  R: at 10:30 on a trigger day, long (short) the peers in the heavyweight's direction if their residual to the sector ETF is still within ±0.5 sigma; exit `MOC`.

[LL16] `index_etf_leadlag` — SPY, QQQ, IWM, DIA and MDY against each other | lead-lag · time series · 5-30 min (M) | PB
  T: The index ETFs stand in for futures. Common shocks reach SPY and QQQ first; IWM and MDY, whose baskets are slower and whose arbitrage is costlier, complete the move over the next minutes.
  U: IWM and MDY, hedged with SPY.
  I: 1-minute and 5-minute returns of SPY, QQQ, IWM, MDY; rolling 60-session lag betas by time of day.
  R: every 5 minutes: gap = `beta_IWM,SPY × r_SPY(15 min) - r_IWM(15 min)`; if `|gap|` is at least 2.5 sigma of its history, buy (sell) IWM against SPY, `V2`, exit when the gap closes by half or after 30 minutes.

[LL17] `etf_fresher_than_basket` — small-cap members lag their own ETF | lead-lag · event-triggered · 15-60 min (H) | PB
  T: IWM (and KRE, XBI) reprices instantly; the hundreds of small members reprice as they trade. After an ETF-specific move (ETF versus SPY), the basket of its least liquid members should drift toward the ETF's level.
  U: estimated Russell 2000 members within our ranks 800-2,000; KRE and XBI members by SIC; hedged with the ETF.
  I: ETF minus beta × SPY return over 15 minutes; basket return (members that traded in the window) over the same span.
  R: trigger when the ETF's SPY-residual 15-minute `|z| >= 3`; trade the 30 members with the largest shortfall versus `b_i` × ETF move; `V2`; exit at +45 min.

[LL18] `macro_release_stock_lag` — 10:00 releases reach single stocks after the index | lead-lag · calendar-triggered · 5-60 min (H) | PB
  T: At a scheduled 10:00 release (ISM, consumer sentiment, home sales, JOLTS) the index and rate ETFs react within seconds. Stocks with high sensitivity to that kind of news (cyclicals to ISM, homebuilders to home sales, banks and utilities to the rate reaction) complete their relative move over 5-30 minutes because the cross-sectional mapping takes analysis.
  U: `L1000`; long-short by sensitivity; SPY-neutral.
  I: release calendar (times known in advance); the reaction of SPY, TLT and the relevant sector ETF in `[10:00, 10:03)`; each stock's "release beta": slope of its SPY-residual return on TLT's and the sector ETF's residual return in the 30 minutes after past releas
  R: at 10:03 on release days with TLT's or SPY's 3-minute move `|z| >= 3`: predicted relative move_i = release beta × the ETFs' reaction; long the top decile, short the bottom decile of (predicted - realised since 10:00); `V2` at 10:03; exit 10:45.

[LL19] `fomc_rate_sensitive_lag` — after 14:00, the cross-section sorts itself slowly | lead-lag · calendar-triggered · 15:00 to next close (O) | PC
  T: On FOMC days the first 30 minutes are index-level noise (statement, then press conference at 14:30). The rates reaction (TLT, KRE) is cleaner than the equity index reaction; rate-sensitive stocks follow TLT's net move with a lag of tens of minutes and into the next day.
  U: `L1000` sorted on the trailing 252-session beta of SPY-residual daily returns to TLT returns; XLU, XLRE, KRE, ITB as the ETF version.
  I: TLT return 13:55-15:00 (covers the statement and most of the press conference); stock residual returns over the same span.
  R: at 15:00 on statement days when TLT's move `|z| >= 1.5`: expected_i = rate beta × TLT move; trade the top and bottom decile of (expected - realised), `V2` at 15:00, exit next `MOC`.

[LL20] `late_day_leader_shock_overnight` — leader shocks near the close finish overnight | lead-lag · event-triggered · close to next open (O) | PA
  T: When a leader's shock comes after 15:15, followers have no time to adjust before the close, and closing-auction flows are price-insensitive. The followers' catch-up shows up in the overnight gap.
  U: followers as in LL1 (small same-industry names and `tnic3` peers); hedged with the sector ETF at the same auctions.
  I: leader's residual move over 15:15-15:44; followers' moves in the same window. Decision at 15:44.
  R: at 15:44, leader's 30-minute residual `|z| >= 4`: followers with a shortfall trade `MOC` in the leader's direction; exit `MOO` next session.

[LL21] `afterhours_leader_move_peer_open` — large after-hours moves of big names and their peers' next day | event · event-triggered · open to close (C) | PA
  T: A big name's after-hours move (earnings, guidance, a deal) is seen by everyone, but peers barely trade after hours. Peers' opening auction absorbs the news in one print set by overnight orders; if those orders under-react (inattention) peers drift from the open, if they over-react (sympathy) peers fade.
  U: peers (`tnic3` top 10 and the SIC2 small tier) of any `L300` name with an after-hours move; sector-ETF hedged.
  I: mover's return from the official close to its last after-hours trade before 20:00 (bars with `regular = false`), requiring at least 30 after-hours bars; its pre-market move 04:00-09:25; peers' opening gap.
  R: trigger: mover's after-hours `|return| >= 4%`. At 09:25 compute the peer's expected gap = peer's 60-session beta to the mover × mover's close-to-09:25 move. Base case: enter `V2` at 09:35 in the mover's direction for peers whose gap is under half of expected; exit `MOC`.

[LL22] `premarket_leader_move_open_drift` — pre-market discovery in liquid names, opening drift in the rest | lead-lag · cross-sectional at 09:35 · 30-60 min (H) | PB
  T: Between 08:00 and 09:25 only the most liquid names and the ETFs trade. Their pre-market moves relative to SPY reveal the sector and factor news of the day; names with no pre-market trading open on stale order books and adjust in the first 30-60 minutes.
  U: followers = names with fewer than 5 pre-market bars today; leaders = sector ETFs and each industry's names with at least 30 pre-market bars.
  I: leaders' return from the previous close to their last trade before 09:25, minus beta × SPY's; follower's opening gap; the follower's no-news flag.
  R: at 09:35: expected_i = `b_i,industry` × the industry's pre-market residual move (liquid members and ETF); shortfall = expected - follower's SPY-residual gap. Trade the top and bottom decile of shortfall when the industry move `|z| >= 2`; `V2` at 09:35; exit 10:30.

[LL23] `preopen_earnings_peer_drift` — peers of a pre-open reporter drift through the day | event · event-triggered · 09:45 to close (C) | PA
  T: 38% of earnings releases arrive before 09:30. The reporter's own reaction is immediate; peers' opening prices reflect only part of the read-across, since analysts publish the industry implications during the morning and the conference call (usually 08:30-11:00) adds detail. Peers then drift in the direction of the reporter's reaction.
  U: top 10 `tnic3` peers (SIC3 where TNIC is missing) of each reporter, excluding peers that report within ±1 session; hedged with the sector ETF.
  I: item 2.02 8-K `accepted` between the previous 16:00 and 09:25 (plus the Benzinga calendar for releases whose 8-K comes later); reporter's return from the previous close to 09:45 minus beta × sector ETF; peer's residual over the same span.
  R: at 09:45: for each reporter with residual reaction `|z_daily| >= 2`, signal for peer j = sum over reporters of `w_ij × reaction_i`. Long peers with a signal in the top quintile, short the bottom quintile, restricted to peers whose own residual so far is under half of `beta_ji × reaction_i` (60-session daily beta of j o

[LL24] `insession_earnings_peer_minutes` — releases during the session, traded through peers within minutes | event · event-triggered · 2-60 min (H) | PB
  T: About 7.5% of releases (roughly 10,000 in 2012-2023) arrive during the session, when peers are trading and can be bought seconds later. The reporter is often paused or gapping; peers are liquid and their response takes minutes because the release must be read.
  U: top 5 `tnic3` peers and the industry's small tier; sector-ETF hedged.
  I: item 2.02 8-K `accepted` in 09:30-15:30 (+1 min); the Benzinga `earnings` channel article time as an alternative timestamp (use the earlier of the two); the reporter's price move from the minute before the earliest timestamp to `T`.
  R: `T` = the first minute, at least 3 minutes after the timestamp, at which the reporter's residual move since the timestamp reaches 5 sigma of its 15-minute moves (checked for up to 20 minutes). Enter peers `V2` at `T` in the same direction; exit at `T+45`, or `MOC` if later than 15:15.

[LL25] `afterclose_earnings_peer_open` — after-close reporters, peers traded from the next open | event · event-triggered · open to close (C) | PA
  T: 54% of releases come after 16:00. By the next open the reporter's after-hours and pre-market trading has priced its own news; peers' opening prints under-react when the peer has little pre-market trading, and continue during the day.
  U: as LL23.
  I: item 2.02 8-K accepted 16:00-20:00 on `t-1` (or the Benzinga calendar time); reporter's return from the `t-1` close to its last trade before 09:25 on `t`; peers' opening gap (opening auction price).
  R: at 09:25 compute signal_j as in LL23 from reporters' close-to-09:25 reactions. Main: enter `MOO` on `t` (order placed 09:25, blind to the peer's gap), exit `MOC` on `t`. Second: enter `V2` at 09:35 only where the peer's gap is under half of expected.

[LL26] `sympathy_gap_fade` — peers that gap too much on someone else's firm-specific news | reversal · event-triggered · 09:35 to close (C) | PA
  T: Retail and momentum traders buy or dump "sympathy plays" at the open. When the trigger firm's news is firm-specific, or the peer link is superficial (same theme, different economics), the peer's gap is noise and fades during the session.
  U: `L1000` no-news names with a gap, hedged with the sector ETF.
  I: peer j's SPY- and sector-residual opening gap `|z_daily| >= 2.5` with no news of its own; an identified trigger: some linked firm i (any graph) with news and a same-direction gap at least twice as large; link strength; optionally the LLM class of i's news (LL2
  R: at 09:35 fade j's gap (`V2`), exit `MOC`, when the expected gap (beta of j on i × i's move) is less than half of j's actual gap, or the LLM says firm-specific.

[LL27] `pending_reporter_peer_signal` — firms yet to report, priced off those that have | event · event-triggered · 1-5 sessions (D) | PB
  T: In the days before a firm's own release, the cumulative reactions of its already-reported peers are the best public forecast of its surprise. If the market under-uses them, the firm drifts in that direction into its own release; if it over-uses them (Thomas and Zhang), the firm's own announcement reverses the borrowed move.
  U: firms whose expected report date (same quarter last year + 364 days; the scheduled date is not point in time) is within 5 sessions; sector-ETF hedged.
  I: peers' announcement-window residual returns (close before to close after) for releases in the past 20 sessions, `tnic3`-weighted; the firm's own residual return on those days.
  R: daily at 15:44: borrowed_j = the firm's summed residual return on its peers' announcement days; peer_signal_j = weighted peers' reactions. Version U (under-reaction): long firms with a high peer_signal and low borrowed, `MOC`, exit at the last close before the expected date. Version O (overreaction): short high borrowe

[LL28] `early_announcer_sector_etf` — the morning's reporters move their sector ETF all day | event · time series on ETFs · 09:45 to close (C) | PB
  T: When several members of a sector report before the open with reactions of the same sign, the sector's cash-flow news is positive, but the sector ETF at 09:35 mainly reflects the reporters' own weights. The non-reporting members and the ETF drift the same way during the day.
  U: the 22 sector and industry ETFs against SPY; also the equal-weighted non-reporting members.
  I: reporters since the previous close (item 2.02 8-Ks); their residual reactions to 09:45; estimated cap weights.
  R: at 09:45: score_s = sum over the sector's reporters of `sqrt(cap weight) × sign × min(|z_daily|, 5)`; require at least 3 reporters or one with a weight above 5%. If the score is in the top or bottom decile of its history, long or short the ETF versus SPY, `V2`, exit `MOC`.

[LL29] `customer_shock_supplier_intraday` — a customer's shock reaches its suppliers late | lead-lag · event-triggered · same day to 5 sessions (D) | PA
  T: Customer-supplier links are less visible than industry membership; in monthly data suppliers respond to their customers' news with a delay. With intraday timestamps we can enter minutes after the customer's news instead of at the month end, capturing the whole drift.
  U: suppliers from the `customer` graph (57-89 member suppliers a day: sparse but precise, weight = % of revenue) and the text `sc` graph (broader, noisier); hedged with the supplier's own sector ETF.
  I: customer event = an earnings release (LL23-LL25 timing) or a news-day residual move `|z_daily| >= 3`, measured at `T` in {09:45, 12:00, 15:44}; supplier's own residual move so far.
  R: on a customer event at `T`: long or short each supplier in the customer's direction, sized by revenue share × customer move, if the supplier has no news and has moved less than a quarter of (share × customer move). Enter `V2` at `T` (or `MOC` at 15:44); exit after 3 sessions at `MOC`.

[LL30] `supplier_shock_customer` — supply news flows downstream too | lead-lag · event-triggered · same day to 3 sessions (D) | PB
  T: A supplier's guidance or shock (a chip maker's outlook, a parts shortage) carries news about its customers' volumes and costs. Customers are usually larger and more efficiently priced, so the effect should be weaker and faster than LL29 — but sign and speed are empirical.
  U: customers via the reversed `customer` graph and the `cs` text graph; sector-ETF hedged.
  I: as LL29 with roles reversed; the supplier's share of the customer's costs is unknown, so weight by the number of suppliers moving the same way.
  R: at `T` in {09:45, 15:44}: customer signal = mean residual reaction of its suppliers with events today; trade if at least 2 suppliers agree or one supplier's move `|z_daily| >= 4`. Enter `V2` or `MOC`, exit next `MOC`.

[LL31] `second_order_supply_links` — co-suppliers and co-customers | lead-lag · event-triggered · close to 3 sessions (D) | PB
  T: Two suppliers of the same customer share a demand source without being industry peers. When one moves on news about that demand, the other — in a different industry, covered by different analysts — reacts slowly.
  U: `sib` (co-supplier) and `cocust` neighbours in different SIC2; sector-ETF hedged.
  I: event firm's news-day residual `|z_daily| >= 3` at 15:44; neighbour's residual so far.
  R: at 15:44, neighbours with no news and a small own move: trade `MOC` in the event firm's direction weighted by graph weight; exit after 3 sessions.

[LL32] `competitor_cojump_sign_memory` — learn each pair's sign from its own history | event · event-triggered · 15 min to close (C) | PA
  T: For some rival pairs bad news for one is good for the other (duopolies, market-share fights); for others it is contagion. The sign is stable per pair. Learn it from past co-movement on the event firm's news days and trade the peer immediately with that sign.
  U: named competitors (`comp` graph, the `mut` subset first) and `tnic3` top 5; sector-ETF hedged.
  I: for each ordered pair (i, j): the average of `sign(res_i) × res_j` on i's past news-shock days (`|z_daily| >= 3` with news, last 5 years, at least 6 events), known the day before. Today's trigger on i at `T`.
  R: when i has a news shock at `T` (30-minute residual `|z| >= 4` with news, or an earnings gap at 09:45): for each j whose pair-sign t-statistic is at least 2 in absolute value, trade j with the learned sign if j has not yet moved that way by half the historical ratio. `V2` at `T`; exit `MOC`.

[LL33] `analyst_action_peer_spillover` — a rating change moves the industry next | event · event-triggered · 09:45 to close, and 2 sessions (C) | PB
  T: When a broker downgrades or upgrades one firm, the reasoning is often about the industry, and the same analyst covers the peers. Peers under-react on the day because the note is about someone else.
  U: `tnic3` top 10 peers of the rated firm in `L1000`; sector-ETF hedged.
  I: Benzinga analyst action (`action` = ±1) with its publication time (most are pre-open, some intraday); the rated firm's residual reaction to `T`.
  R: `T` = 09:45 for pre-open actions, publication + 15 minutes for intraday ones. Trigger: the rated firm's residual reaction `|z_daily| >= 1.5` in the action's direction. Trade peers in that direction if their residual is within ±0.5 sigma; `V2`; exit `MOC`.

[LL34] `guidance_and_preannouncement_peer` — off-season guidance changes hit peers unprepared | event · event-triggered · minutes to 2 sessions (D) | PB
  T: A guidance cut or raise outside the earnings season arrives when nobody is modelling the industry; it is the most informative kind of peer news and the least anticipated. Peers should under-react more than to scheduled earnings.
  U: `tnic3` peers; sector-ETF hedged.
  I: a Benzinga `guidance` channel article (time `published`) or an item 2.02 8-K outside the firm's usual window (more than 15 sessions from the expected date); the reporter's reaction.
  R: at `T` = publication + 10 min (or 09:45 if pre-open), reporter's residual `|z_daily| >= 3`: trade peers with no news in the same direction, `V2`, exit next `MOC`.

[LL35] `takeover_rival_targets` — a bid re-rates the remaining targets | event · event-triggered · same day to 5 sessions (D) | PB
  T: When a firm receives a bid at a large premium, small peers in the same niche are re-rated as potential next targets. The first-day peer reaction is partial because the buyer universe and the deal logic take time to analyse.
  U: the target's 10 closest `tnic3` peers with market cap between 0.3× and 3× the target's; sector-ETF hedged; long only.
  I: target identified by a jump of at least 15% versus the previous close with a Benzinga `m&a` article, an 8-K item 1.01 or a `merger_terms` row; `T` = max(article time + 5 min, 09:45).
  R: at `T`, buy peers whose own residual gain is under 2%; `V2`; exit after 5 sessions at `MOC`.

[LL36] `biotech_readout_competitors` — trial and FDA news for one drug, traded in its competitors | event · event-triggered · hours to 3 sessions (D) | PB
  T: A trial failure helps direct competitors in the indication (less competition) and hurts firms using the same mechanism (shared scientific risk). The market's first reflex moves the whole biotech group one way; sorting peers into "same mechanism" and "competing mechanism" gives a long-short that the reflex misprices.
  U: biotech and pharma (SIC 2834, 2836; XBI and IBB members) in the universe.
  I: the event firm's move of at least ±20% with a Benzinga article in the biotech or FDA channels; a language model reads the article and each candidate peer's latest 10-K business section (public long before): "Which indication and mechanism? Does this peer's lea
  R: at `T` = article + 15 min (or 09:45): on a failure, long class (b) and short class (a); on a success, the reverse; equal weight, XBI-hedged; exit after 2 sessions.

[LL37] `news_comention_spillover` — news about one firm, drift in the firms the press pairs it with | lead-lag · event-triggered · 30 min to next close (O) | PB
  T: Firms repeatedly named together in articles are linked in readers' minds and often in economics (partners, rivals, holdings) even when no database links them. A news shock at one predicts the other's return over the following hours.
  U: `news_bz` neighbours (trailing 12 months, `known` the session after the month end); sector-ETF hedged.
  I: the event firm's news-driven residual `|z| >= 4` over 30 minutes at `T`, where today's article does **not** tag the neighbour (if it does, the neighbour has news of its own).
  R: trade neighbours by PMI-weighted exposure in the event direction, `V2` at `T`, exit next `MOC`.

[LL38] `shared_broker_coverage_graph` — peers defined by who covers them | lead-lag · cross-sectional at 15:44 · to next close (O) | PC
  T: Firms covered by the same analysts are linked by a common information channel; shared-coverage momentum subsumes many other link effects at monthly frequency. An approximate coverage graph can be built from the broker names in Benzinga's analyst items.
  U: `L1000` (coverage in Benzinga items is thin for small names).
  I: graph: for each pair, the number of brokers with an item on both firms in the trailing 24 months (known the previous session), normalised per firm. Signal: weighted residual return of connected firms from the previous close to 15:44.
  R: at 15:44 rank names by connected-firm residual return minus own residual return; long the top decile, short the bottom, `MOC`; exit next `MOC`.

[LL39] `common_owner_crash_contagion` — a holder's wounded position spills into its other positions | reversal · event-triggered · close to 3 sessions (D) | PB
  T: When a stock held in concentrated size by active funds collapses, those funds cut risk the same day, selling their other positions; those stocks dip for non-fundamental reasons and recover over the next days.
  U: stocks most connected to the crashed name through the `press` matrix (holder-portfolio exposure) among concentrated active filers; `L1000`; sector-ETF hedged.
  I: crash = a fall of at least 15% from the previous close at 14:00 in a stock where concentrated active filers held at least 10% of the shares at the last 13F known (47 or more days old); connected names' residual returns for the day to 15:44.
  R: at 15:44: among the 20 most connected names (no news), those with a day residual below -1 sigma are bought `MOC`; exit after 3 sessions. Optional first leg: short the connected names at 10:30 on a crash already visible at the open, cover `MOC` (the pressure leg).

[LL40] `activist_filing_sibling_drift` — a new 13D lifts the activist's other holdings | event · event-triggered · same day to 5 sessions (D) | PC
  T: A new activist stake that jumps on filing raises the market's assessment of the activist's skill and resources; its other disclosed positions get attention and small inflows over the next sessions.
  U: other live 5% blocks of the same filer (holders with at most 100 live blocks); sector-ETF hedged; long only.
  I: `stake_13d` filing `accepted` (+1 min) during the session or since the previous close; target's residual jump of at least 5% at `T`; sibling list from the shared-blockholder table (known the previous session).
  R: at `T` = max(accepted + 15 min, 09:45) (or 15:44 for late filings, entering `MOC`): buy the siblings, weighted by the filer's stake percentage; exit after 5 sessions.

[LL41] `pseudo_conglomerate_intraday_lag` — multi-industry firms update last | lead-lag · cross-sectional at 15:44 · to next close (O) | PB
  T: A firm that behaves like a mix of industries is harder to value from any one industry's news; its price lags the mix of its component industries' moves.
  U: names whose pseudo-conglomerate weights (non-negative regression on SIC2 portfolios, rebuilt every 21 sessions) put less than 60% on any one industry; SPY-hedged.
  I: industry portfolio residual returns from the previous close to `T` (leave-one-out, pure-play members only); the firm's own residual return.
  R: at 15:44: implied_i = sum of weights × industry residual returns; gap = implied - own. Long the top decile of gap, short the bottom, `MOC`, exit next `MOC`.

[LL42] `technology_link_lag` — firms sharing technology, not products | lead-lag · event-triggered · close to 3 sessions (D) | PC
  T: Firms whose R&D text is similar share technology shocks even when they sell into different markets; investors organised by product industry miss the link.
  U: `rx_sim` `rd` neighbours outside the source's SIC2; `L1000`; sector-ETF hedged.
  I: event firm's news-day residual `|z_daily| >= 3` at 15:44; neighbour's residual.
  R: at 15:44 trade the 10 nearest out-of-industry technology neighbours in the event direction, `MOC`; exit after 3 sessions.

[LL43] `peer_group_horse_race` — which group definition makes the best residual | relative value · cross-sectional · 60 min to close (C) | PA
  T: Every relative-value rule in this file needs a "group". The same residual-fade and residual-follow rules, run with different groups, tell us which definition captures common information best intraday: the best group leaves residuals that revert most cleanly when there is no news.
  U: `L1000`; long-short residual baskets.
  I: the group return for each name at `T` under: (1) SIC2, (2) SIC3/4, (3) sector ETF with beta, (4) `tnic3` top 10, (5) `rx_sim` `bus` top 10 (monthly), (6) the 10 most correlated names over the trailing 252 sessions, (7) the 10 most correlated on 5-minute residu
  R: at 11:00 and 14:00: residual_i,g = own return since the open minus group g's weighted return; for no-news names with `|z| >= 2.5`, fade to the close (`V2` in, `MOC` out). Compare across g on the identical event set and on each g's own event set.

[LL44] `fast_cluster_leader` — today's cluster and today's leader | lead-lag · event-triggered · 15-60 min (H) | PB
  T: Themes come and go (reopening trades, rate-sensitive growth, a commodity squeeze). Clusters estimated from the last few days of 5-minute returns capture the grouping the market is using *now*; within such a cluster the name with the most volume and news today leads the rest.
  U: `L1000`; clusters of 5-25 names from hierarchical clustering of trailing 5-session 5-minute SPY-residual correlations (previous session).
  I: today's leader per cluster at `T` = the member with the highest relative volume since the open among those with news, else the highest relative volume; its 15-minute residual move.
  R: when the leader's 15-minute SPY-residual `|z| >= 3.5`, trade the other members that have not moved (LL1's shortfall rule) in its direction, `V2`, exit +45 min; SPY-hedged.

[LL45] `retail_theme_leader_spillover` — the attention leader of a retail theme pulls its cluster | momentum · event-triggered · 15 min to close, then overnight reversal (C) | PB
  T: In retail-driven themes (electric vehicles, cannabis, crypto-linked, SPAC, "meme" names), buying spreads from the name in the headlines to related tickers as traders look for the "next one". The spillover takes tens of minutes and then reverses by the next day.
  U: retail-heavy names (trailing `retail_volume_share` in the top quintile), grouped by Benzinga co-mention among retail-heavy names and by channel (`cannabis` and similar thematic labels where present).
  I: leader = a group member up at least 8% since the open with relative volume of at least 5× at `T` (10:00-14:00); followers' moves; optionally per-5-minute retail order imbalance from a trades rebuild.
  R: at `T` buy followers up less than a quarter of the leader's move, `V2`, exit `MOC`; second leg: short at `MOC` the followers that rose at least 4% after `T`, cover next `MOC`.

[LL46] `parent_subsidiary_stub_pairs` — listed parents and their listed stakes | relative value · time series on pairs · 30 min to 2 sessions (H) | PB
  T: When a listed company owns a large stake in another listed company (or two tracking stocks share assets), their prices are tied by arithmetic. Intraday the tie loosens: the larger, more liquid leg moves first, and the stub reverts.
  U: pairs found by (1) 13D/13G filings where the filer is itself a universe company holding at least 20%, (2) `tnic3` edges flagged `shared_text`, (3) two securities with different CIKs whose 60-session daily return correlat
  I: 5-minute log-price spread with the hedge ratio from stake value / parent cap (or a 60-session regression); spread z-score on a trailing 5-session window.
  R: enter when `|z| >= 2.5` and neither leg has news; long the cheap leg, short the rich one, `LMT` on the less liquid leg then `V2` on the other; exit at `|z| <= 0.5` or after 2 sessions.

[LL47] `stock_merger_spread_intraday` — target versus acquirer × exchange ratio inside the day | lead-lag · time series on pairs · 5-60 min (H) | PC
  T: In a stock-for-stock deal the target should track ratio × acquirer. Arbitrageurs keep the spread in line at the close; intraday, when the acquirer moves fast, the target lags by minutes.
  U: deals in `merger_terms` (about 900 rows; the stock deals with a parsed exchange ratio), from the session after the 8-K until completion or break.
  I: the exchange ratio from the 8-K (public at `accepted`); 5-minute spread = target - ratio × acquirer (plus cash); trailing 5-session mean and deviation of the spread.
  R: when the acquirer's 15-minute move `|z| >= 3` and the spread deviates by at least 2.5 sigma from its 5-session mean without deal news: trade the target toward the mean (`LMT`), hedge with the acquirer; exit at the mean or +60 min.

[LL48] `ticker_confusion_fade` — the wrong ticker moves | reversal · event-triggered · 30 min to next close (O) | PC
  T: Big news on a famous company sometimes moves a small company with a similar ticker or name, as inattentive traders buy the wrong symbol. The move has no information and reverses within hours.
  U: small names (`S`) whose ticker differs by one character from, or whose name's first word equals that of, a name with a news shock; unhedged.
  I: confusable-pair list from the point-in-time ticker and name tables (previous session); the famous firm's shock at `T`; the small firm's same-direction abnormal move (`|z| >= 4`) and volume (5×) with no news of its own.
  R: at `T` fade the small firm's move, `LMT` then `V2`; exit next `MOC`.

[LL49] `offering_window_peer_pressure` — one firm's offering warns of the neighbours' | event · event-triggered · 1-5 sessions (D) | PC
  T: In capital-hungry industries (biotech, small-cap energy, early-stage technology) an equity offering by one firm after a sector rally signals that the financing window is open; peers with short cash runways are likely to follow within days, and their prices weaken in anticipation and under the supply.
  U: same-SIC3 peers with cash below 4 quarters of trailing burn (point-in-time fundamentals) and a shelf registration in the last 3 years; XBI- or sector-hedged; short only.
  I: an `offering` event (424B5 `accepted`; 58% arrive after the close) by a peer in the last 2 sessions; the sector ETF's 20-session return (a window-open proxy).
  R: at 15:44 on the first session that can see the filing: short qualifying peers `MOC` if the sector ETF's 20-session return is positive; cover after 5 sessions.

[LL50] `short_squeeze_contagion` — a squeeze in one heavily shorted name spreads to the others | momentum · event-triggered · 30 min to close, then 1-3 sessions of reversal (C) | PB
  T: Short sellers run books of many crowded shorts. A violent squeeze in one forces risk reduction across the book: other high-short-interest names in the same sector are bought to cover in the following hours, then give the move back.
  U: names in the top decile of short interest / shares outstanding (2018 on; before 2018 use the trailing 20-session short-volume share as a proxy), same sector as the squeezed name; SPY-hedged.
  I: squeeze trigger at `T`: a top-decile-short-interest name up at least 10% since the previous close with relative volume of at least 4×; peers' moves.
  R: at `T` (10:00-14:30) buy same-sector high-short-interest names up less than 2%, `V2`, exit `MOC`; second leg: short at `MOC` those that gained at least 3% after `T`, cover after 2 sessions.

[LL51] `residual_reversal_no_news` — fade a no-news move away from the group | reversal · event-triggered · 30 min to close (C) | PA
  T: A stock that departs sharply from its sector within the hour with no news and ordinary volume has most likely been pushed by one large order. Liquidity providers who absorb it are paid by the reversion once the order ends.
  U: `L1000`, sector-ETF hedged (or hedged with the best group from LL43).
  I: 30-minute residual return ending at `T`; relative volume over the window (versus the same window's 20-session median); no-news flag; no earnings within ±1 session.
  R: every 5 minutes 10:00-15:00: if residual `|z| >= 3.5`, relative volume under 3 and no news: fade. Enter `LMT` at the last price for 3 minutes, else `V2`; exit when half the move is retraced, or `MOC`; stop if the residual extends by another 2 sigma.

[LL52] `residual_continuation_on_news` — follow a residual move that has a reason | momentum · event-triggered · 30 min to next close (O) | PA
  T: The same residual move with a fresh article or filing behind it is information being absorbed; news takes longer than a few minutes to be priced, more so for complex news and inattentive hours.
  U: `L1000`, sector-ETF hedged.
  I: as LL51 plus a Benzinga article or 8-K timestamp inside `[T-30 min, T)`; article novelty (no article with the same channels for this ticker in the previous 5 sessions).
  R: residual `|z| >= 3.5` with news in the window: enter `V2` at `T` in the move's direction; exit `MOC` (or next `MOC`).

[LL53] `volume_conditioned_residual` — volume tells whether a residual move is information | other · cross-sectional at fixed times · 60 min to close (C) | PB
  T: With no news feed at all, volume does the same sorting: a residual move on heavy volume reflects informed trading and continues; the same move on light volume is a liquidity gap and reverts.
  U: all 2,000 in two liquidity halves; sector-neutral long-short.
  I: residual return since the open and relative volume since the open, both at `T` in {11:00, 13:00, 14:30}.
  R: signal = `z_residual × (relative-volume rank - 0.5)` within sector (positive for big-volume movers, negative for low-volume movers); long the top decile, short the bottom; `V2`; exit `MOC`.

[LL54] `intraday_sscore_vs_sector_etf` — Avellaneda-Lee at 5 minutes | relative value · time series per stock · hours to 2 sessions (H) | PB
  T: A stock's cumulative residual against its sector ETF behaves like a mean-reverting process with a half-life of hours. Trading its standardised deviation (the s-score) at 5-minute resolution harvests reversion systematically, not only after large shocks.
  U: `L300` (frequent trading), each stock against its sector ETF.
  I: trailing 3 sessions of 5-minute returns (overnight gaps as one step, from adjusted daily returns across sessions); regression on the ETF; an Ornstein-Uhlenbeck fit on cumulative residuals; refit every 30 minutes.
  R: enter long at `s <= -2`, short at `s >= +2`, if the fitted half-life is under 1 session and there is no news today; exit at `|s| <= 0.5`; hard exit after 2 sessions. `V2` both ways; ETF hedge netted across names.

[LL55] `pca_residual_intraday` — statistical factors from 5-minute returns | relative value · cross-sectional at fixed times · 60 min to close (C) | PB
  T: Sector ETFs miss factors that move stocks intraday (momentum unwinds, rate sensitivity, retail themes). Residuals to the top principal components of recent 5-minute returns are purer idiosyncratic noise and should revert better.
  U: `L1000`; dollar- and factor-neutral long-short.
  I: PCA (15 components) of the trailing 10 sessions of 5-minute returns (previous session); today's factor returns to `T` from the eigenportfolios; residual since the open.
  R: at 11:00, 13:00, 14:30: long the bottom decile of residual z, short the top decile, no-news names, `V2`, exit at the next rebalance or `MOC`.

[LL56] `dual_class_share_pairs` — two share classes of one company | relative value · time series on pairs · minutes to hours (H) | PA
  T: Two classes of the same company (the universe keeps both) have near-identical cash flows; their intraday spread moves only on liquidity. One class is usually far more liquid and leads; the spread reverts within minutes to hours.
  U: all same-CIK pairs in the universe on the day (a few dozen: companies with voting and non-voting classes); market-neutral by construction.
  I: 1-minute last prices of both classes (both must have traded in the last 2 minutes); spread = log price ratio minus its trailing 5-session median; deviation scaled by its trailing 5-session median absolute deviation (MAD).
  R: when `|deviation| >= max(4 MAD, combined half-spreads + 2 bp)`: buy the cheap class and sell the rich one; `LMT` in the less liquid class at its last price for 2 minutes, then `V2` the other on a fill; exit at the median or `MOC`.

[LL57] `cointegrated_pairs_intraday_entry` — daily pairs, intraday divergence | relative value · time series on pairs · hours to 3 sessions (H) | PB
  T: Pairs that are cointegrated on daily closes diverge and converge within the day far more often than across days. Entering on an intraday divergence that the daily relationship says is extreme gives more trades with shorter holds.
  U: within-SIC2 Engle-Granger pairs from the price-learned graph (rebuilt every 21 sessions, up to 5 per stock), both legs in `L1000`.
  I: hedge ratio and spread volatility from daily closes (previous session); today's spread at 5-minute resolution; no-news flags for both legs.
  R: enter when today's change in the spread since the previous close exceeds 2 daily spread sigmas and the level is beyond 1.5 sigma from its mean in the same direction, with no news on either leg; `V2`; exit at half reversion of today's change, else `MOC` on day 3.

[LL58] `opening_dislocation_fade` — no-news opening prints out of line with the sector | reversal · cross-sectional at 09:35 · 30-90 min (H) | PA
  T: The opening auction clears overnight retail and index orders in one print with little competition; a no-news stock that opens far from its sector-implied price has been moved by order imbalance, and the dislocation decays in the first 30-60 minutes.
  U: `L1000` no-news names; sector-ETF hedged.
  I: residual gap = opening auction price / previous close - `b_i` × sector ETF gap; `open_auction_volume` relative to its median; first-5-minute return.
  R: at 09:35: residual gap `|z_daily| >= 2.5`, no news, auction volume above 1.5× median (an imbalance really printed): fade; `V2` at 09:35; exit 10:30.

[LL59] `day_residual_moc_reversal` — the day's residual, traded at the close | reversal · cross-sectional at 15:44 · overnight to 1 session (O) | PA
  T: The classic one-day industry-relative reversal, executed properly: decide at 15:44 on the day's residual, trade in the closing auction (no spread), hold overnight or one day. Splitting by news turns the news half into continuation.
  U: all 2,000 (auctions make small names affordable); industry-neutral.
  I: return from the previous close to 15:44 minus the industry's (SIC3, or the best LL43 group); today's news flag; relative volume to 15:44.
  R: at 15:44 rank the residual within industry; no-news names: long the bottom decile, short the top decile; news names: the opposite. `MOC` in; exit next `MOO` or next `MOC`.

[LL60] `stock_first_last_halfhour` — the first half hour predicts the last, relative to the industry | momentum · cross-sectional at 15:30 · 30 min (M) | PB
  T: Institutions that start a large order at the open finish it into the close; day traders and option hedgers trade in the direction of the day's move near the end. So a stock's first-half-hour return relative to its industry predicts its last-half-hour relative return.
  U: `L1000`; industry-neutral long-short.
  I: r1 = previous close to 10:00, residual to industry (includes the overnight gap, as in the paper); r12 = 15:00-15:30 residual; `ofi_tick_first30` (known at 10:00) as confirmation.
  R: at 15:30: long the top decile of r1, short the bottom decile; `V2` at 15:30; exit `MOC`.

[LL61] `same_halfhour_periodicity` — yesterday's winners at 13:00 win again at 13:00 | flow · cross-sectional every half hour · 30 min (M) | PC
  T: Stocks have persistent return patterns at fixed times of day, driven by institutions that trade the same names at the same clock times on successive days. A stock's relative return in a given half hour over past days predicts its relative return in that half hour today.
  U: `L300` (it must be cheap); market-neutral long-short.
  I: for half hour k: the mean market-residual return in the same half hour over the previous 1, 5, 20 sessions.
  R: just before each half hour, long the top decile and short the bottom decile of the 5-session same-interval mean; hold the half hour. Practical version: trade only the first interval (enter at the opening auction, exit 10:00) and the last (15:30 to `MOC`).

[LL62] `overnight_intraday_tug_of_war` — names that rise at night and fall by day | flow · cross-sectional daily · close-to-open and open-to-close (O) | PB
  T: Different clienteles trade overnight and intraday. Stocks whose recent returns came overnight (retail and momentum demand at the open) keep earning overnight and losing intraday, and the reverse. The persistence is in the *components*, tradable through auctions.
  U: all 2,000; industry-neutral.
  I: trailing 20-session sums of overnight (close to opening auction) and intraday (open to close) residual returns, known at the previous close; decisions at 15:44 for the overnight leg and 09:25 for the intraday leg.
  R: overnight leg: `MOC` long the top decile of trailing overnight return, short the bottom; exit `MOO`. Intraday leg: `MOO` short the top decile of trailing overnight-minus-intraday, long the bottom; exit `MOC`.

[LL63] `peer_relative_vwap_gap` — distance from VWAP, judged against peers | reversal · cross-sectional at 14:30 · to close (C) | PC
  T: A stock trading well above its day VWAP while its peers sit at theirs has had buyers who are now in profit on average, and a VWAP-benchmarked seller who will lean on it; the peer-relative gap closes by the close.
  U: `L1000`; industry-neutral.
  I: VWAP from 09:30 to 14:30 (exact bar VWAP where available, the hlc3 approximation elsewhere — test on the exact subset first); gap = last price / VWAP - 1; peer median gap (SIC3); the gap residual z-scored by the stock's own history at 14:30.
  R: at 14:30: long the bottom decile, short the top decile of peer-relative gap among no-news names; `V2`; exit `MOC`.

[LL64] `market_shock_beta_gap` — who over- and under-shot their beta in a fast market move | relative value · event-triggered · 30-90 min (H) | PB
  T: In a fast index move, liquid high-beta names overshoot (they are the hedging instruments and the stop-loss targets), while illiquid names undershoot (they have not traded). In the following hour the overshoot retraces and the undershoot completes.
  U: all 2,000 by liquidity half; SPY-neutral.
  I: trigger: SPY 30-minute `|z| >= 3.5` ending at `T`; gap_i = the stock's move - beta × SPY move over the window; relative volume in the window.
  R: at `T`: within `L300`, fade the top and bottom decile of gap (overshooters) with relative volume above 2; within ranks 600-2,000, follow the beta-implied move for names in the lowest quintile of `|move| / |beta × SPY move|`. `V2`; exit +60 min.

[LL65] `etf_vs_member_basket` — a sector ETF against a synthetic basket of its members | relative value · time series per ETF · 5-30 min (M) | PB
  T: A sector ETF and its basket are tied by arbitrage, but at minute level the ETF can lead (index-level flow) or lag (stock-level news in a heavyweight). The deviation between the ETF and a cap-weighted basket of its liquid members predicts which side moves next.
  U: the 11 sector SPDRs plus SMH, KRE, XBI, XOP; trade the ETF (cheap) against SPY, not the basket.
  I: basket = estimated S&P 500 members in the sector with market-cap weights (previous session); basket return over 5 and 15 minutes from last trades; ETF return over the same window. **True holdings and weights are not in our data**: check the approximation by re
  R: deviation = ETF return - basket return over 15 minutes, scaled by its history. If `|z| >= 3`: (i) if the deviation came from the basket side (one or two heavy members with news moved), trade the ETF toward the basket; (ii) if from the ETF side with volume, trade the laggard members toward the ETF (this is LL13). Exit w

[LL66] `etf_sibling_pairs` — near-duplicate ETFs against each other | relative value · time series on pairs · 15 min to close (C) | PB
  T: Several of our ETFs hold overlapping baskets (KBE/KRE/XLF, XBI/IBB, XOP/XLE/OIH, SMH/XLK/QQQ, ITB/XHB, SPY/DIA, HYG/LQD). Flows hit one of a pair at a time; the spread reverts as arbitrageurs transmit them, and the more liquid one leads.
  U: the ETF pairs above.
  I: hedge ratio from 60 sessions of 5-minute returns; intraday spread change since the previous close and over the last 30 minutes; z versus history.
  R: at any 5-minute mark 10:00-15:30: last-30-minute spread change `|z| >= 3`: fade; `V2` both legs; exit at half reversion or `MOC`.

[LL67] `sector_residual_trend_intraday` — sector rotation persists through the day | momentum · cross-sectional (ETFs) at 11:30 · to close (C) | PA
  T: Rotation between sectors is executed by large allocators over hours through ETFs and baskets. A sector ETF's residual to SPY by late morning tends to continue to the close.
  U: the 11 SPDRs plus SMH, KRE, XBI, XOP, XRT, ITB, GDX, IYR; long-short, SPY-beta-neutral.
  I: each ETF's return from the previous close to 11:30 minus beta × SPY; its 20-session residual volatility for scaling.
  R: at 11:30: long the 3 highest z, short the 3 lowest; `V2`; exit `MOC`.

[LL68] `sector_first_last_halfhour` — Gao et al. sector by sector | momentum · time series per ETF · 15:30 to close (M) | PB
  T: The index-level first-to-last half-hour effect should be stronger in sectors with heavy option and leveraged-product hedging (technology, financials, energy, biotech, gold miners) and absent in others.
  U: all 33 ETFs, each alone; and SPY-residual versions.
  I: r1 = previous close to 10:00; r12 = 15:00-15:30; both known at 15:30.
  R: at 15:30: position = sign(r1) if `|r1|` exceeds its 20-session median (optionally requiring sign(r12) to agree); `V2`; exit `MOC`.

[LL69] `relative_strength_on_market_down_days` — who holds up when everything falls | momentum · cross-sectional at 15:44 on trigger days · 1-3 sessions (D) | PB
  T: A stock that stays green, on volume, while its sector and the index fall hard is being accumulated by a buyer who does not care about the tape. That buyer is usually not finished at the close.
  U: `L1000`; sector-neutral.
  I: trigger day: SPY down at least 1.5 daily sigmas at 15:44. Residual return (to the sector ETF, beta-adjusted) from the open to 15:44; relative volume; news flag; `ofi_tick_1530`.
  R: at 15:44 on trigger days: long no-news names with residual z in the top 5%, relative volume above 1.5 and a positive raw return; `MOC`; exit after 2 sessions. Mirror: short names that are red on strong up days.

[LL70] `intraday_factor_momentum` — style factors trend within the day | momentum · time series on factor baskets · midday to close (C) | PB
  T: Style rotations (value versus growth, momentum, low volatility, size) are executed as baskets over hours. A factor's return by midday predicts its return to the close; factors also have characteristic overnight and end-of-day signs.
  U: long-short decile baskets within `L1000` on 12-1 momentum, book-to-market, size, beta, idiosyncratic volatility, 1-month reversal and profitability (all known the previous session); sector-neutral.
  I: each factor basket's return from the previous close to 12:30, scaled by its 60-session half-day volatility.
  R: at 12:30: for factors with `|z| >= 1.5`, hold the factor basket in the direction of its morning move; `V2`; exit `MOC`. Net trades across factors before sending.

[LL71] `crowded_factor_unwind_day` — detect a deleveraging by 11:00 | other · event-triggered (market-wide) · same day, then 2-5 sessions (D) | PC
  T: When quantitative long-short books are cut (August 2007, and smaller episodes since), the standard factors lose together in the morning with unusually high cross-factor correlation, selling continues through the day and the next, then reverses sharply. Detecting the day early lets us trade with the unwind first and against it after.
  U: a composite "consensus quant book": long-short on momentum, value, quality, low volatility and one-week reversal within `L1000`.
  I: the composite's return from the previous close to 11:00 versus its 250-session history at 11:00; the number of component factors with negative returns; SPY's move.
  R: trigger at 11:00 when the composite is below -3 sigma and at least 4 of 5 components are negative while SPY's move is under 1 sigma (not a market event). Leg 1: short the composite from 11:00 to `MOC`. Leg 2: at the first 15:44 at which the composite shows a positive day after the trigger, go long the composite `MOC` f

[LL72] `beta_night_and_day` — high beta earns at night, low beta by day | calendar · cross-sectional daily · close-to-open and open-to-close (O) | PB
  T: The security market line slopes up overnight and down intraday: high-beta stocks outperform from close to open and underperform from open to close. A beta-sorted long-short that flips sign at the two auctions earns both.
  U: `L1000` beta quintiles, sector-neutral; or the ETF version: long IWM, XBI, SMH versus short XLU, XLP overnight, reversed intraday.
  I: trailing 252-session daily beta (previous session).
  R: `MOC`: long the top beta quintile, short the bottom (dollar-neutral, so net long market beta overnight); `MOO`: reverse; `MOC`: reverse again.

[LL73] `correlation_breakdown_pairs` — a tight pair that stops co-moving today | relative value · event-triggered on pairs · to close or next close (O) | PB
  T: Two names that normally move together minute by minute and decouple today without news on either are being separated by a one-sided flow in one of them. Convergence follows once the flow ends — and the leg with abnormal volume is the one that is wrong.
  U: pairs with a trailing 20-session 5-minute residual correlation above 0.6 (previous session), `L1000`.
  I: today's spread change since the open in units of its 20-session intraday sigma; each leg's relative volume; no-news flags.
  R: at 13:00 and 15:00: spread `|z| >= 3`, no news on both legs: trade the leg with the higher relative volume back toward the other (hedged with the other leg at half weight); `V2`; exit next `MOC`.

[LL74] `peer_confirmed_breakout` — a breakout is real when the peers break too | momentum · event-triggered · 60 min to close (C) | PB
  T: A single stock crossing its opening range or prior-day high is often a stop run. When a meaningful share of its industry does the same within the hour, the move is industry information and the remaining names follow; a lone breakout without peers fails more often.
  U: `L1000`; hedged with SPY (not the sector, which is the signal).
  I: opening range = high and low of 09:30-10:00; breakout = a 5-minute close beyond the range; confirm_k(T) = share of the industry's members (SIC2, at least 12 names) that broke the same side in the last 60 minutes.
  R: (i) when confirm rises above 30% at `T`: buy the members that have not yet broken out but are within 0.3 sigma of their range edge, `V2`, exit `MOC`; (ii) lone breakouts (confirm under 5%, no news): fade, exit when price returns to the middle of the range or `MOC`.

[LL75] `best_sector_laggards_into_close` — the day's strongest sector and its stragglers at 15:30 | momentum · cross-sectional at 15:30 · 30 min (M) | PC
  T: In the last half hour, sector-level flows (leveraged and inverse sector products rebalancing in the direction of the day's move, momentum day traders) push the day's extreme sectors further; members that lagged their sector all day are bought as substitutes into the close.
  U: sector ETFs with a day return `|z_daily| >= 2` at 15:30; their no-news members in the bottom third of residual performance for the day; hedged with SPY.
  I: ETF return from the previous close to 15:30; member residuals.
  R: at 15:30: for an up-sector, buy laggard members (residual z between -2 and -0.5); for a down-sector, short the members that fell least; `V2` at 15:30; exit `MOC`.

[LL76] `fundamental_twin_divergence` — statistical twins outside the industry | relative value · cross-sectional at 15:44 · overnight to 2 sessions (O) | PC
  T: Two firms with near-identical fundamentals, macro betas and style exposures but in different industries are priced by different analysts and traded by different desks. Their divergence on no-news days is noise that industry-relative rules cannot see.
  U: `L1000`; each stock against the weighted basket of its 10 nearest other-industry neighbours.
  I: the neighbour graph, rebuilt every 21 sessions (previous session); residual = own return since the previous close minus the neighbours', at 15:44, after removing the own-industry return.
  R: at 15:44: long the bottom decile, short the top decile of this double residual among no-news names; `MOC`; exit next `MOC`.

[LL77] `resting_limit_residual_bands` — be the liquidity provider, with the sector as the fair-value anchor | liquidity provision · time series per stock, continuous · 30 min to close (C) | PA
  T: Instead of waiting for a residual move and then crossing the spread to fade it, rest limit orders in no-news stocks at prices that are only reached if the stock diverges from its sector-implied value. Fills happen exactly when someone is paying for immediacy; the sector anchor protects against market-wide moves, the usual adverse selection of resting orders.
  U: ranks 200-1,000 (spreads of 2-5 bp, where immediacy is worth something); sector-ETF hedged on a fill.
  I: fair value_t = the previous 30-minute VWAP × (1 + `b_i` × the sector ETF's return since then), updated each minute; bands at ±k sigma of the 30-minute residual.
  R: each minute 10:00-15:15, for no-news names: rest a buy at fair × (1 - 2.5 sigma) and a sell at fair × (1 + 2.5 sigma), re-centred each minute. A fill is counted when the following minute's bar low (high) is strictly below (above) the limit. On a fill, hedge with the ETF (`V2`); exit with a resting order at fair value, 

[LL78] `dispersion_regime_switch` — stock-picker days follow, macro days fade | other · cross-sectional at 12:00, regime-switched · to close (C) | PA
  T: On days when stocks move apart (high cross-sectional dispersion, low average correlation) residual moves are information and continue; on days when everything moves together (macro days) residual moves are noise around the common factor and revert. One morning measurement decides which residual rule to run in the afternoon.
  U: `L1000`; sector-neutral long-short on the morning residual.
  I: at 12:00: D = cross-sectional standard deviation of sector-residual returns since the open, divided by its 60-session median at 12:00; C = average pairwise correlation of 5-minute returns since the open among the 100 largest names (or the ratio of SPY variance
  R: at 12:00: if D is in its top third and C in its bottom third → long the top decile of morning residuals, short the bottom (follow); if D is in its bottom third and C in its top third → the opposite (fade); else no trade. `V2`; exit `MOC`.

[LL79] `correlation_spike_rebound` — sold with the market, not because of anything | reversal · event-triggered (market-wide) · to close and next session (O) | PB
  T: In an index-driven sell-off (futures and ETF selling), every stock is sold in proportion to its weight and beta. Stocks that had positive stock-specific news or strong residual strength before the sell-off are sold "for no reason" and recover their relative strength first.
  U: `L1000`; long-short, beta-neutral.
  I: trigger at `T`: SPY's 60-minute return below -3 sigma and the average pairwise 5-minute correlation of the top 100 names in that hour above its 95th percentile. Per stock: residual return from the previous close to `T-60 min` (pre-shock strength) and during th
  R: at `T`: long names with pre-shock residual z of at least 1.5 (ideally with positive news today) whose shock-hour residual is negative (they gave back relative strength); short the mirror set (pre-shock losers that outperformed in the shock). `V2`; exit next `MOC`.

[LL80] `breadth_divergence_index_timing` — the index says up, most stocks say down | lead-lag · time series on ETFs · 60 min to close (C) | PB
  T: SPY is cap-weighted and can be held up by a few mega-caps while most stocks decline. Breadth is information about the common factor that the cap-weighted index has not yet shown: when breadth diverges from SPY, SPY (and even more IWM) moves toward breadth.
  U: SPY alone, or IWM or MDY against SPY (the pair expresses breadth cheaply).
  I: breadth_T = share of `L1000` names (traded in the last 5 minutes) above their open, and its 60-minute change; SPY's return over the same windows; a 60-session regression of breadth on SPY's return gives expected breadth; divergence = breadth - expected.
  R: at 11:00, 13:00, 14:30: if `|divergence z| >= 2`: trade SPY in the direction of the divergence (breadth weak → short SPY); or long IWM / short SPY when small-cap breadth is strong relative to IWM's price. `V2`; exit `MOC`.

[LL81] `megacap_leads_the_rest` — from a few heavy members to the index, then to everyone else | reversal · event-triggered · 30 min to close (C) | PB
  T: News about the largest companies moves the index mechanically; index arbitrage and basket hedging then transmit the index move to all other members whether or not the news concerns them. For true peers that is information; for the rest it is noise that reverts.
  U: `L1000` excluding the 10 largest names and their `tnic3` peers; trade the 30 highest-beta non-peers as a basket.
  I: megacap contribution_T = sum over the 10 largest names of estimated index weight × their 30-minute return in excess of the equal-weighted return of ranks 11-500; the non-peer basket's 30-minute return in excess of its beta × the same equal-weighted benchmark.
  R: when the megacap contribution over 30 minutes exceeds 3 sigma of its history (the index moved because of them) and the non-peer basket moved the same way by more than 1 sigma: fade the basket (`V2`), hedged with an opposite position in an equal-weighted basket of ranks 11-200 that excludes the traded names; exit `MOC`.

[LL82] `sector_breadth_vs_etf` — cap-weighted sector up, most members down | relative value · cross-sectional (sectors) at 12:00 and 14:30 · to close (C) | PC
  T: LL80 one level down: when a sector ETF's move is carried by one or two heavyweights while the median member disagrees, either the heavyweights have firm news (the ETF is "wrong" for the sector and small members should not follow) or the small members are stale. News on the heavyweights tells which.
  U: sector ETFs versus an equal-weighted basket of below-median-cap members; KRE, XBI, XOP excluded (already equal- or modified-weighted).
  I: ETF return since the previous close; equal-weighted member return; spread z; whether the top-3 weights have news today.
  R: at 12:00: spread `|z| >= 2`: if the heavyweights have no news → trade the member basket toward the ETF; if they have news → no trade. `V2`; exit `MOC`.

[LL83] `cojump_versus_lone_jump` — a jump shared by the sector is information, a lone jump is a liquidity hole | other · event-triggered · 5-30 min (M) | PA
  T: When several industry members jump in the same minute, a common piece of information has arrived and the names that jumped less will follow. A single-name 1-minute jump with no news and no companions is usually a large market order sweeping a thin book and reverts within minutes.
  U: `L1000`; unhedged for the lone-jump fade (short horizon), sector-hedged for the co-jump follow.
  I: jump = a 1-minute return beyond 6× the stock's trailing median absolute 1-minute return at that time of day, with at least 3 trades in the bar; co-jump = at least 3 industry members (or 15% of the industry) jump the same way within 2 minutes; news flags.
  R: lone jump, no news: fade with `LMT` at the jump bar's close for 2 minutes, exit when half is retraced or after 15 minutes. Co-jump: buy the industry members that did not jump (moved under 20% of the average jump), `V2`, exit +30 min.

[LL84] `failed_leader_follower_unwind` — when the leader's move fails, followers give back more | lead-lag · event-triggered (second stage of LL1) · 15-60 min (H) | PB
  T: Followers that copied a leader's move did so on borrowed conviction. If the leader retraces most of its shock (the news was misread), followers are left with a move that has no foundation and nobody defending it; they unwind with a lag, as they followed with a lag.
  U: followers that moved at least half of the beta-implied amount after an LL1 or LL13 trigger; sector-ETF hedged.
  I: the leader's price path after its shock; trigger when the leader has retraced at least 60% of the shock within 90 minutes; the follower's retained move.
  R: at the retrace time `T2`: fade followers that still retain more than 50% of the move they made; `V2`; exit +45 min or `MOC`.

[LL85] `tlt_shock_rate_sensitive_equities` — a bond move reaches rate-sensitive stocks late | lead-lag · event-triggered · 15-60 min (H) | PA
  T: Treasury futures (proxied by TLT) lead on rates news. Equity sectors with clear rate sensitivity — utilities, real estate, homebuilders (duration), banks (opposite sign, see LL86), high-multiple growth — reprice relative to SPY over the next 15-60 minutes because equity desks react to rates with a delay.
  U: XLU, XLRE or IYR, ITB, XHB against SPY; and `L1000` stocks sorted by rate beta (LL19's definition), SPY-neutral.
  I: TLT's 15-minute return `|z| >= 3` at `T` (10:00-15:15) with SPY's `|z|` under 1.5 (a rates shock, not a risk shock); each instrument's intraday rate beta (slope of its 5-minute SPY-residual return on TLT's 5-minute return and 3 lags, trailing 120 sessions).
  R: at `T`: expected relative move = total (contemporaneous + lag) beta × TLT move; trade instruments whose realised relative move is under half of expected; `V2`; exit +45 min.

[LL86] `tlt_shock_banks` — yields and bank stocks | lead-lag · event-triggered · 15-90 min (H) | PB
  T: Bank margins rise with yields and curve steepness, so banks move against TLT; regional banks (KRE members), numerous and small, follow the large banks and the rate move with a lag.
  U: KRE and KBE versus XLF or SPY; individual regional banks (SIC 602x, ranks 500-2,000) versus KRE.
  I: as LL85; additionally the residual move of a basket of the 6 largest banks.
  R: on a TLT shock at `T`: trade KRE versus SPY by its total rate beta if it has under-reacted; then, 15 minutes later, trade regional banks whose move is under half of `b_i` × KRE's move; exit +60 min.

[LL87] `hyg_leads_small_caps` — credit moves first on the way down | lead-lag · time series · 30 min to next close (O) | PB
  T: High-yield credit and small-cap equity are claims on the same weak balance sheets. On stress days informed selling may appear in credit instruments first; HYG's move relative to its usual relation with SPY and TLT would then predict IWM's relative move over the next hour and into the next day.
  U: IWM versus SPY; and a basket of high-leverage small caps versus low-leverage ones.
  I: HYG residual = HYG's 30-minute return - a × SPY - b × TLT (60-session coefficients); z at `T`.
  R: when the HYG residual `z <= -3` (credit weak for no equity or rates reason): short IWM / long SPY, `V2`, exit next `MOC`. Mirror for `z >= 3` at half size.

[LL88] `late_credit_weakness_next_gap` — a soft credit close warns of the next morning | lead-lag · time series daily at 15:44 · overnight (O) | PC
  T: Credit ETFs see end-of-day institutional de-risking that equity closes, propped by closing-auction index flows, do not yet show. HYG's relative weakness in the last 90 minutes predicts the equity overnight gap.
  U: SPY and IWM, `MOC` to next `MOO` or 10:30.
  I: the HYG residual (as LL87) over 14:15-15:44; SPY's return in the same window.
  R: at 15:44: if the HYG residual z is at most -2, sell SPY or IWM `MOC` and buy back at the next `MOO`; if at least +2, buy.

[LL89] `credit_move_leverage_sort` — a credit move sorts stocks by leverage | lead-lag · cross-sectional on trigger · 60 min to next close (O) | PB
  T: When high-yield spreads move (HYG versus LQD and TLT), the equity of highly levered, low-coverage firms should move more than that of unlevered firms, beyond what market beta implies. The cross-sectional sorting takes longer than the index reaction.
  U: `L1000` non-financials; long-short by leverage within sector, beta-neutral.
  I: credit factor move = HYG - LQD return from the previous close to `T` (12:00 or 15:44), `|z_daily| >= 2`; leverage score = rank of net debt/EBITDA and interest coverage (point-in-time fundamentals), plus the stock's trailing beta to the credit factor.
  R: at `T`: expected_i = credit beta × credit move; trade the top and bottom decile of (expected - realised sector-residual return); `V2` or `MOC`; exit next `MOC`.

[LL90] `uso_shock_energy_lag` — crude moves, energy equities follow in order of size | lead-lag · event-triggered · 10-60 min (H) | PA
  T: Crude oil futures (USO as proxy) lead; XLE's integrated majors react in seconds, exploration and production names (XOP) and oil-service names (OIH) with higher oil beta and less liquidity take longer; small producers longest.
  U: XOP and OIH versus XLE; energy stocks (SIC 13xx, 29xx) of ranks 300-2,000 versus XOP.
  I: USO's 10-minute return `|z| >= 3.5` at `T`; each stock's total oil beta (5-minute SPY-residual returns on USO with 3 lags, trailing 120 sessions).
  R: at `T`: trade names with a realised move under half of expected (total beta × USO move); `V2`; exit +30 min; hedge with XLE.

[LL91] `eia_inventory_minute` — Wednesday 10:30, a scheduled oil shock | lead-lag · calendar-triggered · 2-45 min (H) | PB
  T: The weekly petroleum status report (Wednesday 10:30 ET; a day later in holiday weeks) moves crude within seconds. It is a scheduled, repeated, exogenous shock to one input: the cleanest natural experiment for how fast energy equities absorb oil news.
  U: XOP, OIH, XLE, energy stocks; airlines and refiners for cross-effects (LL92).
  I: the release time (not in our macro calendar: it must be added; see Open questions); USO's return over 10:30-10:33.
  R: at 10:33 if USO's 3-minute `|z| >= 3`: trade XOP (and small producers with a shortfall) in USO's direction; `V2`; exit 11:15.

[LL92] `oil_shock_negative_beta_names` — the losers from higher oil react last | lead-lag · event-triggered · 30 min to close (C) | PB
  T: Everyone watches energy stocks when oil moves; fewer traders immediately adjust airlines, cruise lines, truckers, chemicals and packaging (the cost side). The negative-beta names lag the positive-beta ones.
  U: `L1000` names with a significantly negative oil beta over the trailing 250 sessions (daily SPY-residual on USO), typically SIC 45xx (airlines), 44xx, 42xx and parts of 28xx; hedged with XLI or SPY.
  I: as LL90; beta sign stability across two consecutive years required.
  R: on a USO shock (15-minute `|z| >= 3.5`, or a day move at 12:00 of `|z_daily| >= 2`): trade negative-beta names with a shortfall; `V2`; exit `MOC`.

[LL93] `gld_shock_gold_miners` — bullion to miners | lead-lag · event-triggered and relative value · 10-60 min (H) | PB
  T: Gold futures (GLD) lead; GDX follows with leverage of about 2-3; individual miners follow GDX. Miners also carry equity-market beta, so on days when SPY and GLD diverge, miners are torn and misprice more.
  U: GDX versus GLD and SPY; US-listed miners in the universe (few once foreign listings are excluded: possibly under 10 names) versus GDX.
  I: GLD's 10-minute `|z| >= 3.5`; GDX's 5-minute regression on GLD and SPY with lags (120 sessions).
  R: shock form: at `T` trade GDX toward expected if its realised move is under half; exit +30 min. Spread form: GDX's residual (to GLD and SPY) over 60 minutes `|z| >= 3` → fade; exit `MOC`.

[LL94] `real_rate_shock_style_rotation` — bonds and gold together signal a real-rate move; growth and value follow | lead-lag · event-triggered · 60 min to close (C) | PB
  T: When TLT and GLD rise together and the move is not a risk-off episode (SPY flat or up), real yields have fallen: long-duration growth stocks should outperform value and financials. The style rotation in single stocks completes after the ETF-level move.
  U: QQQ or XLK versus XLF or XLE as the ETF expression; `L1000` long-short on a duration score (low earnings yield, high sales growth, no dividends) within sector as the stock expression.
  I: real-rate proxy move = average of z(TLT 60-minute return) and z(GLD 60-minute return) when both have the same sign and each `|z| >= 1.5`; SPY `|z|` under 1.5.
  R: at `T` (hourly 10:30-14:30): trade the duration long-short in the implied direction if its realised move is under half of expected (beta of the long-short to the proxy, 250 sessions); `V2`; exit `MOC`.

[LL95] `equities_lead_the_commodity` — do energy stocks know before oil? | lead-lag · time series daily at 15:44 · overnight to next close (O) | PC
  T: The reverse direction: equity investors in producers aggregate demand information; on days when XOP's SPY-residual diverges strongly from USO, either the commodity catches up by the next session or the equities give in. Either result fixes the direction of information flow.
  U: USO; XOP versus XLE; the same test for GDX → GLD.
  I: divergence = XOP's SPY-residual day return to 15:44 - oil beta × USO's day return; z versus 120 sessions.
  R: at 15:44 if `|z| >= 2`: (i) trade USO toward XOP's implication (`MOC` → next `MOC`); (ii) alternatively trade XOP toward USO. Report both; they are mutually exclusive bets.

[LL96] `cross_asset_risk_score_beta_sort` — a midday risk-on/off reading, traded through the beta spread | lead-lag · time series on a long-short basket · midday to close (C) | PB
  T: A composite of non-equity signals (HYG versus LQD, TLT, GLD, USO) and equity internals (IWM versus SPY, XLY versus XLP, SMH versus XLU, KRE versus XLF) measures risk appetite more robustly than SPY's own move. When the composite is strong but the high-minus-low beta spread in stocks has not moved, the beta spread follows.
  U: long-short beta quintiles in `L1000` (or IWM + SMH + XLY versus XLP + XLU as the ETF expression).
  I: each component's return from the previous close to 12:00 in z-units; composite = equal-weighted average with fixed signs; the beta-spread return over the same span; the regression gap.
  R: at 12:00: gap = expected beta-spread return given the composite - realised; if `|gap z| >= 1.5`, trade the beta spread toward closing the gap; `V2`; exit `MOC`.

[LL97] `banks_lead_on_stress_days` — when banks break, the market follows | lead-lag · event-triggered · 60 min to next close (O) | PC
  T: Financial-system stress shows first in bank stocks (funding, credit). A sharp SPY-residual fall in KRE and KBE that the index ignores is followed by index weakness later in the day or the next.
  U: SPY (short on signal), or IWM.
  I: KRE and KBE 60-minute SPY-residual return z; trigger: z at most -3 on both; TLT up as confirmation.
  R: at `T`: short SPY `V2`; exit next `MOC`. No mirror.

[LL98] `semis_lead_tech` — semiconductors as the fast end of technology | lead-lag · time series and cross-sectional · 30 min to close (C) | PB
  T: Semiconductors are the most cyclical and most globally informed part of technology; their supply-chain news (orders, inventories, Asian suppliers overnight) arrives first. SMH's SPY-residual move leads the residual move of hardware and software names and of XLK or QQQ.
  U: XLK or QQQ versus SPY; hardware names (SIC 357x, 366x) that are customers of chip makers; SPY- or QQQ-hedged.
  I: SMH's SPY-residual return over 30 minutes and since the previous close; lag betas of the targets (120 sessions).
  R: hourly 10:30-14:30: if SMH's since-close residual `|z_daily| >= 2` and the target's residual is under half of expected: trade the target; `V2`; exit `MOC`.

[LL99] `homebuilders_and_rates` — ITB and XHB against TLT, with scheduled inputs | lead-lag · event-triggered · 30 min to close (C) | PC
  T: Homebuilders are the equity most tied to long rates. Their response to TLT moves is quick at the ETF level but slow for small builders and building-products names; the weekly mortgage-rate survey (Thursday 12:00) and monthly housing data (08:30 and 10:00) add scheduled shocks.
  U: ITB versus SPY; builders and building products (SIC 152x, 153x, 24xx, 5211) versus ITB.
  I: TLT's day move at `T`; ITB's residual; members' shortfall versus `b_i` × ITB; the release calendar for housing starts and new and existing home sales.
  R: when ITB's SPY-residual 30-minute `|z| >= 3` (whatever the cause): trade members with a shortfall; `V2`; exit `MOC`. And: when TLT's day move `|z_daily| >= 2` at 12:00 and ITB's residual is under half of its rate-beta-implied move: trade ITB versus SPY to the close.

[LL100] `premarket_cross_asset_open_drift` — the overnight macro move, finished after the open | lead-lag · cross-sectional at 09:35 · 30-90 min (H) | PA
  T: By 09:25, TLT, GLD, USO, HYG and the index ETFs have traded on overnight and 08:30 news. Single stocks' opening prices reflect their market beta well but their sensitivity to rates, oil, gold and credit poorly. The cross-asset part of each stock's fair gap arrives during the first hour.
  U: `L1000`; long-short, SPY- and sector-neutral where possible.
  I: returns of TLT, USO, GLD, HYG from the previous 16:00 close to the last pre-market trade before 09:25 (require at least 20 pre-market bars each), minus their betas × SPY's; each stock's multi-factor daily betas (trailing 250 sessions of SPY-residual returns on
  R: on mornings when at least one cross-asset residual `|z_daily| >= 1.5` (typical after 08:30 releases): expected_i = sum of betas × moves; shortfall = expected - own residual gap; long the top decile, short the bottom decile of shortfall; `V2` at 09:35; exit 10:30.

[LL101] `stock_bond_regime_duration_stocks` — which way do stocks and bonds co-move this week? | other · conditioner tested as a rule · to close (C) | PB
  T: When stocks and bonds fall together (a rate-shock regime), rate-sensitive equities are the transmission channel and under-react intraday; when bonds rise as stocks fall (a flight-to-quality regime), the same stocks are defensive. The sign of the recent intraday SPY-TLT correlation tells which playbook applies and fixes the sign of LL85, LL86 and LL94.
  U: XLU, XLRE, XLP versus SMH, XLY, KRE.
  I: rho = correlation of SPY and TLT 5-minute returns over the trailing 5-20 sessions (previous session); today's TLT move to 12:00.
  R: at 12:00 if TLT's `|z_daily| >= 1.5`: in the negative-rho regime (flight to quality), TLT up → long defensives versus cyclicals to the close; in the positive-rho regime (rate shock), TLT up → long long-duration growth and builders versus banks. `V2`; exit `MOC`.

[LL102] `etf_network_var` — all 33 ETFs predicting one another | lead-lag · time series (multivariate) · 5-30 min (M) | PB
  T: Rather than guess which asset leads which, estimate a sparse vector autoregression of the 33 ETFs' 5-minute returns on each other's lags and trade the forecasts where they are large relative to costs. The cross-asset set is small enough to estimate well and cheap enough to trade.
  U: the 33 ETFs; SPY-hedged for equity ETFs.
  I: trailing 60 sessions of 5-minute returns; a LASSO or elastic-net VAR with 3 lags, re-estimated weekly; separate models for the open hour, midday and the close hour.
  R: every 5 minutes: forecast each ETF's next 15-minute return; trade when `|forecast|` exceeds 2× the ETF's round-trip cost; `V2`; exit after 15 minutes or on a sign flip; at most 6 positions.

[LL103] `sector_etfs_lead_the_index` — which sectors lead SPY inside the day | lead-lag · time series on SPY · 60 min to next open (O) | PC
  T: Some sectors carry information about the aggregate before it is visible in the index: financials and semis (the cycle), retail (the consumer), industrials, homebuilders (rates). Their SPY-residual moves predict SPY's subsequent move.
  U: SPY (or IWM).
  I: SPY-residual returns of XLF, KRE, SMH, XRT, XHB, XLI, XLY versus XLP and XLU from the previous close to `T`; a fixed-sign composite ("cyclical minus defensive residual").
  R: at 12:00 and 15:44: if the composite `|z_daily| >= 2`: trade SPY in its direction; `V2` (or `MOC`); exit `MOC` (or next `MOO`).

[LL104] `industry_first30_flow` — the industry's opening order flow, excluding your own | flow · cross-sectional at 10:00 · to close (C) | PA
  T: Institutions rotating into an industry buy many of its names at once, starting at the open. The signed order flow of a stock's industry peers in the first half hour reveals that programme; the stock's own price has only partly responded by 10:00 if its own flow happened to be light.
  U: all names with tick features (old top 1,000 now; top 2,000 once the download ends); industry-neutral variant and industry-timing variant.
  I: `ofi_tick_first30` (09:30-10:00, usable at 10:00) for every name; industry flow_i = dollar-volume-weighted mean over SIC3 peers excluding i; own flow; own and industry return to 10:00.
  R: at 10:00: (i) industry timing: long the industries in the top quintile of industry flow, short the bottom quintile (all members, or the sector ETF where one maps); (ii) within industry: long names whose own return to 10:00 is lowest relative to `b_i` × industry return in high-flow industries (laggards of a bought indus

[LL105] `cross_impact_5min` — peers' order flow in the last minutes moves you next | flow · cross-sectional every 15-30 min · 15-30 min (M) | PB
  T: At 5-minute resolution, the lagged order-flow imbalance of a stock's close peers predicts its next return beyond its own lagged flow: basket and pairs traders hit the liquid names first and the rest afterwards.
  U: `L1000`.
  I: **new build**: per security and 5-minute bucket, tick-rule signed dollar volume / total dollar volume (continuous trades only). Peer flow = weighted mean over the 10 nearest peers (5-minute correlation graph or `tnic3`).
  R: every 30 minutes: signal = peer flow over the last 15 minutes minus own flow, both z-scored; long top 5%, short bottom 5% if `|signal|` exceeds a threshold; `V2`; hold 30 minutes.

[LL106] `etf_flow_leads_members` — signed flow in 33 ETFs as a market-wide sensor | flow · time series per ETF and cross-sectional (sectors) · 30 min to close (C) | PB
  T: Aggressive buying in a sector ETF (trade-signed flow, block prints) precedes the transmission to members through creation baskets and hedging over the next 30-90 minutes. Building 5-minute flow features for only 33 ETFs is cheap and gives sector- and asset-level flow signals for everything else.
  U: sector ETFs versus SPY; members' laggard baskets.
  I: **new build for ETFs only**: 5-minute signed dollar volume, block share, trade count, TRF share. Flow z = cumulative signed flow since the open / its 60-session dispersion at that time.
  R: at 11:00 and 14:00: rank sector ETFs by SPY-flow-adjusted flow z; long the top 3, short the bottom 3 *when their price residual has not moved* (flow not in price: residual `|z|` under 0.5); `V2`; exit `MOC`. Member version: buy laggard members of the top-flow ETFs.

[LL107] `etf_driven_day_residual_reversal` — when the basket is doing the trading | reversal · cross-sectional at 14:00, conditioned · to close / next close (O) | PA
  T: On days when a sector ETF's volume is unusually high relative to its members' volume, members are being moved as a basket by ETF arbitrage. Their moves relative to each other are then mostly mechanical (proportional to weights and liquidity, not to information), so intra-sector residuals revert; on stock-driven days residuals are information.
  U: members of each sector ETF in `L1000`; sector-neutral.
  I: ETF share = ETF dollar volume since the open / summed member dollar volume since the open, relative to its 60-session median at that time; member residuals to the ETF since the open.
  R: at 14:00 in sectors with ETF share above 1.5× normal: long the bottom decile of member residuals, short the top decile (no-news names); `V2`; exit next `MOC`. In sectors with ETF share under 0.75×: no trade, or the reverse at half size.

[LL108] `peer_retail_flow_spillover` — retail buying spreads across related tickers | flow · cross-sectional at 15:30 · overnight to 3 sessions (D) | PB
  T: Retail traders chase themes: net retail buying in one name today spreads to its co-mentioned and same-theme names within hours and the next day. Marketable retail flow predicts next-week returns positively in the literature; its *peer* component is untested.
  U: all names with tick features; emphasis on ranks 300-2,000 where retail matters.
  I: `retail_oib_1530` (usable at 15:30 on the day) for every name; peer retail imbalance = weighted mean over `news_bz` co-mention peers and 5-session correlation-cluster peers; own imbalance.
  R: at 15:44: long the top decile of (peer retail imbalance, orthogonal to own imbalance and to own day return), short the bottom; `MOC`; exit after 2 sessions.

[LL109] `peer_volume_surge_precursor` — the industry is busy, this stock is not yet | lead-lag · cross-sectional at 11:30 · to close (C) | PB
  T: When most of an industry trades at abnormal volume by late morning and one member is still quiet and unmoved, it is likely to "wake up" in the afternoon in the industry's direction: the news is common, the attention has not arrived.
  U: all 2,000; sector-hedged.
  I: relative volume since the open per stock (versus its 20-session median for the window); industry median relative volume; industry residual return to SPY; own residual return and relative volume.
  R: at 11:30: industries with median relative volume above 1.5 and residual `|z| >= 1.5`. Within them, names with own relative volume below 0.9 and own residual within ±0.5 sigma: trade in the industry's direction; `V2`; exit `MOC`.

[LL110] `quote_staleness_follower` — the follower's quote, not its last trade | lead-lag · event-triggered · 10 seconds to 5 min (M) | PB
  T: The capturable part of every lead-lag trade here is the time during which a follower's best bid or offer stays stale after its leader (or ETF) has moved. Measuring this directly from NBBO quotes — how long, how often, in which names — gives a strategy that hits stale quotes and a map of where the other lead-lag theses are real.
  U: ranks 300-2,000 followers; triggers from LL1, LL13, LL90.
  I: **quote build on a sample**: for the 2,000 largest trigger events of LL1/LL13/LL90 in 2012-2023, the follower's NBBO at 1-second resolution in `[T-2 min, T+15 min]` (a targeted streaming job, far smaller than the full history).
  R: at trigger second `s`: fair mid = follower's mid at `s-60s` × (1 + beta × leader move). If ask < fair mid - 1 half-spread (after an up-move), lift the ask; exit at the new mid when quotes have moved, or after 5 minutes at the bid.

[LL111] `block_print_sector_rotation` — large prints in the leaders foreshadow the sector | flow · cross-sectional at 13:00 · to close and 2 sessions (D) | PC
  T: Institutional rotation shows up as clusters of block trades (at least 10,000 shares or $200,000) in an industry's liquid names. A burst of buyer-initiated blocks across several leaders, without news, precedes buying in the smaller names later in the day and over the next sessions as the programme works down the liquidity ladder.
  U: industries with at least 5 names in `L300`; trade the industry's smaller half; sector-neutral across industries.
  I: **new build**: per security and 30-minute bucket, signed block dollar volume (tick rule; TRF-reported blocks are often late prints — keep on-exchange and TRF separately and test both). Industry block flow = sum over leaders / their normal block volume.
  R: at 13:00: long the smaller half of the top-quintile industries by block flow since the open, short the bottom quintile; `V2`; exit after 2 sessions at `MOC`.

[LL112] `sector_volatility_spillover_gate` — a leader's volatility burst as a "stand aside" and "get ready" signal | liquidity provision · event-triggered · 5-30 min (M) | PB
  T: Volatility spreads faster than direction: a burst of realised volatility and trade count in a leader predicts wider spreads and larger moves in its followers within minutes, even when the sign is unclear. Resting orders in followers should be pulled (protecting LL77) and re-posted wider, where fills then earn more.
  U: followers of LL1 leaders, ranks 200-1,000.
  I: leader's 5-minute realised volatility (from 1-minute bars) and trade count, each at least 4× its time-of-day norm at `T`; follower's own volatility still normal.
  R: at `T`: cancel LL77 orders in the followers; re-post at ±4 sigma for 30 minutes (instead of ±2.5); count fills and post-fill returns as in LL77.

[LL113] `late_sector_move_overnight` — sector moves in the last half hour, small members next morning | lead-lag · event-triggered · close to next open (O) | PB
  T: As LL20 but triggered by a sector ETF: a strong ETF move between 15:30 and 16:00 (rebalancing flows, late news) leaves small members' closing prices behind; they gap the next morning. The 15:44 decision can only use the first 14 minutes, so the trade is a bet that the late move continues to the close and that members lag it.
  U: small members (ranks 800-2,000) of the sector ETFs; hedged with the ETF, both at auctions.
  I: ETF SPY-residual return 15:15-15:44 with `|z| >= 3`; member shortfall over the window.
  R: at 15:44: `MOC` in the ETF's direction for members with shortfall, opposite `MOC` in the ETF; exit both at next `MOO`.

[LL114] `where_daily_leadlag_accrues` — the big-to-small daily lag, split into night and day | lead-lag · cross-sectional daily at 15:44 · overnight, and next open to close (O) | PA
  T: The documented daily lead-lag (large caps' return today predicts small caps' return tomorrow, within industry) must accrue either at the next open (a gap we can buy at today's close) or during the next day (which we can enter at the open). Knowing which tells us how to trade a well-established effect cheaply.
  U: bottom-half-cap names per SIC2 industry; industry-level long-short.
  I: industry large-cap tier's SPY-residual return from the previous close to 15:44.
  R: at 15:44: long the small tier of the top-quintile industries, short the bottom quintile, `MOC`. Leg N: exit next `MOO`. Leg D: enter next `MOO`, exit next `MOC`.

[LL115] `pause_reopen_fair_value_from_peers` — peers price a paused stock | relative value · event-triggered · 5-30 min after reopening (M) | PC
  T: During a volatility pause or news halt in one stock, its peers and its sector ETF keep trading. Their move during the pause, plus the pre-pause relation, gives a fair reopening level; reopening prints often overshoot it (the reopening auction is thin and one-sided) and converge within minutes.
  U: `L1000` stocks with an inferred pause: a gap of at least 5 minutes without bars during regular hours in a normally continuous name, bracketed by abnormal volume and a move of at least 5%. No halt flags exist, so this is 
  I: last price before the gap; peers' (top 5 `tnic3`) and sector ETF's return during the gap; first 2 minutes of prints after reopening.
  R: at reopening + 2 min: overshoot = reopening 2-minute VWAP versus (pre-pause price × (1 + peer-implied move) adjusted by the pre-pause move's direction). For LULD-type pauses without news: fade the overshoot when it exceeds 2 sigma; `LMT` then `V2`; exit +20 min.

[LL116] `untagged_beneficiaries` — the article names one company; a model names the others | event · event-triggered · 15 min to 2 sessions (D) | PA
  T: A news article about a policy, a product shortage, a court ruling or a large contract tags the company in the headline. Other listed companies affected by the same fact are not tagged, are not in the same industry code, and are found only by a reader who knows the economy. A language model can list them within seconds; the market takes hours.
  U: all 2,000; sector-ETF hedged.
  I: Benzinga articles during the session or pre-open with a tagged ticker whose 15-minute residual move after `published` has `|z| >= 3` (so the news matters). LLM prompt (article text only, anonymisation not required for the mapping step but the model must not be
  R: at `T` = `published` + 20 min: trade the listed names with the model's sign; `V2`; exit next `MOC`.

[LL117] `leader_trend_alignment` — trade followers only with the leader's intraday trend | lead-lag · cross-sectional at 13:00 · to close (C) | PC
  T: The persistent version of LL1: beyond shocks, a leader's intraday *trend state* (above its VWAP and rising, or below and falling) for the last two hours carries the slow accumulation of sector information. Followers out of line with their leader's state converge toward it.
  U: each industry's 3 leaders (by cap) and the other members; sector-neutral across industries (long followers in up-state industries, short in down-state).
  I: leader state = sign of (last price - session VWAP) if it has held for at least 80% of the last 24 five-minute buckets and the leader's SPY-residual return since the open has the same sign; follower residual since the open.
  R: at 13:00: industries where at least 2 of 3 leaders share a state: trade followers whose residual to SPY is opposite in sign or under a quarter of beta-implied; `V2`; exit `MOC`.

[LL118] `earnings_cluster_second_mover` — within a day's reporters in one industry, the later ones are forecastable | event · event-triggered · hours, through the second release (O) | PB
  T: When two or more firms of the same industry report on the same day at different times (one before the open, one after the close; or 16:05 and 16:30), the first reaction is a public forecast of the second surprise. The second firm's price before its release under-uses it.
  U: second (later) reporters in `L1000`; sector-ETF hedged.
  I: first reporter's reaction (pre-open release: previous close to 12:00 residual); second reporter's expected time is after today's close (expected date from last year's pattern, plus Benzinga's calendar date *as a caveat*: the calendar is not point in time, so u
  R: at 15:44: for firms expected to report after today's close whose close `tnic3` peer reported this morning with residual reaction `|z_daily| >= 2`: trade `MOC` in the peer's direction (scaled by similarity); exit next `MOC`.

[FL1] `letf_rebalance_index` — leveraged-ETF rebalancing pushes the index in the last half hour | flow · time series · 15:30 (or 15:00) to the close. | PA
  T: Leveraged and inverse ETFs must trade in the direction of the day's move near the close to reset their leverage, in an amount proportional to assets × L(L−1) × the day's return. On big-move days this demand is large against last-half-hour volume and pushes the index further in the day's direction.
  U: SPY, QQQ, IWM (most leveraged assets sit on the Nasdaq-100, S&P 500, Russell 2000).
  I: previous close (daily bar, known), ETF minute bars to 15:30, known at 15:30. Optional: trailing dollar volume of the leveraged ETFs (TQQQ, SQQQ, SSO, SDS, UPRO, SPXU, TNA, TZA) from daily bars, previous session, as a proxy for their assets.
  R: at 15:30 compute `m = r(prev close, 15:30)` for the ETF. If `|m| > 1.0 σ_d`, trade in the sign of `m` with vVWAP(3) from 15:30; exit MOC. Size ∝ `|m|/σ_d`, capped at 3. No hedge.

[FL2] `letf_rebalance_sector_stocks` — leveraged sector products push illiquid sector constituents | flow · cross-sectional within sector · 15:30 to close. | PA
  T: Leveraged sector and industry ETFs (semiconductors, biotech, gold miners, regional banks, oil and gas, small caps) are large against the liquidity of their underlying stocks. On a big sector day their rebalance hits the constituents in the last half hour, most where the stock's index weight is large against its own volume.
  U: stocks mapped to SMH, XBI, GDX, KRE, XOP, OIH, IWM (small caps), XLF; long-short within the sector against the sector ETF.
  I: sector ETF `r(prev close, 15:30)` at 15:30; each stock's market cap and trailing dollar volume (previous session); SIC industry.
  R: at 15:30, for each sector ETF with `|m| > 1.5 σ_d`: compute per stock `pressure = sign(m) × (cap weight in sector) / (trailing dollar volume share in sector)`. Long (if m > 0) the top third by pressure, hedge with the sector ETF, beta-weighted; reverse for m < 0. Enter vVWAP(3) at 15:30, exit MOC.

[FL3] `letf_pressure_overnight_reversal` — fade the rebalance push from the close to the next open | reversal · time series and cross-sectional · close to next open or 10:30. | PB
  T: If the last-half-hour move on big days is price pressure and not information, part of it should come back overnight or next morning.
  U: SPY, QQQ, IWM; the sector baskets of FL2.
  I: as FL1/FL2 plus `r(15:30, T_cut − 2 min)`, known before the cut-off.
  R: on days when FL1 fired and `r(15:30, T_cut − 2)` has the same sign as `m` (the push happened), send MOC against `m`; exit at the next open auction (MOO). For stocks: MOC against the FL2 high-pressure third, hedged with the sector ETF MOC.

[FL4] `market_intraday_momentum` — the first half hour predicts the last half hour | momentum · time series · 30 minutes. | PA
  T: The return from the previous close to 10:00 predicts the 15:30-16:00 return of the index, because late-informed traders, option hedgers and leveraged funds trade near the close in the direction set at the open.
  U: SPY, QQQ, IWM, DIA, MDY and the 11 sector SPDRs, industry ETFs, TLT, GLD, USO, HYG.
  I: previous close; minute bars to 10:00 and to 15:30.
  R: `s1 = r(prev close, 10:00)`, `s2 = r(prev close, 15:30)`. At 15:30 take the sign of `s1` (main) with vVWAP(3); exit MOC. Size ∝ `|s1|/σ_w`.

[FL5] `gamma_regime_intraday_autocorrelation` — hedging regime decides whether intraday moves trend or revert | momentum or reversal by regime · time series · 30-60 minutes. | PB
  T: When option dealers are net long gamma (calm, rising markets, heavy call overwriting) their hedging damps moves and intraday returns mean-revert; when they are short gamma (after sell-offs, high VIX) hedging amplifies moves and returns trend, most in the last hour. Without options data the regime can be proxied.
  U: SPY, QQQ, IWM.
  I: regime from the previous session: VIX level against its 1-year median, SPY distance from its 20-day high, VIX9D/VIX ratio, the sign of the last 5 days' return (all known at the open). Intraday: 30-minute SPY returns.
  R: regime `short_gamma = VIX > 1-year median and SPY more than 3% below its 20-day high`; `long_gamma = VIX below its median and SPY within 1% of the high`. At each half hour from 11:00 to 15:30: in short-gamma regimes go with the last 60-minute return if it exceeds 0.75 σ_w; in long-gamma regimes go against it. Hold 30 m

[FL6] `stock_last_half_hour_momentum` — single stocks continue their day's sector-relative move into the close | momentum · cross-sectional · 15:30 to close. | PB
  T: Institutions working a large order through the day finish it near the close, where liquidity is deepest; a stock's sector-relative move by 15:30 with abnormal volume marks such an order, and the remainder trades in the last half hour and the auction.
  U: L1000, sector-neutral long-short.
  I: minute bars to 15:30; volume to 15:30 against the same window's 20-day median; no news since the previous close (Benzinga `published`) as a filter variant.
  R: at 15:30 rank stocks within sector by sector-relative `r(open, 15:30)/σ_d`, among those with volume-so-far above 1.5× normal. Long the top decile, short the bottom, equal weight; enter vVWAP(3), exit MOC.

[FL7] `same_half_hour_periodicity` — a stock's return in a half hour repeats at the same half hour on later days | calendar / flow · cross-sectional · 30 minutes. | PA
  T: Institutions split orders over days and trade at the same time each day, so a stock that did relatively well in a given half hour tends to do so again in the same half hour on the next days, for up to 40 days. The first and last half hours carry most of it.
  U: L1000, dollar-neutral, sector-neutral.
  I: 5-minute panel of prior sessions (known), nothing from today except the entry price.
  R: for half-hour slot *k*, signal = the stock's mean sector-relative return in slot *k* over the previous 5 sessions (main; also 1, 20, 40). At the start of the slot long the top decile and short the bottom; exit at the end of the slot. Main slots: 15:30-16:00 (enter vVWAP(2) at 15:30, exit MOC) and 09:30-10:00 (enter MOO

[FL8] `same_time_signed_flow_periodicity` — yesterday's signed flow in a slot predicts today's flow and return in that slot | flow · cross-sectional · 30 minutes. | PB
  T: If the periodicity of FL7 comes from repeated institutional trading at fixed times, the signed order flow in a slot should be a cleaner signal than the return: returns mix flow with news.
  U: L1000.
  I: *(build)* tick-rule signed volume over total volume per stock and half-hour slot, for prior sessions (known next session; for the slot ending 15:30 the existing `ofi_tick_1500_1530` works).
  R: signal = mean signed-flow imbalance in slot *k* over the previous 3 sessions, XS z within sector. Trade as FL7 for the 15:30-16:00 slot using the prior days' 15:30-16:00 flow (`ofi_tick_last30`, known next session), and for 09:30-10:00 using prior `ofi_tick_first30`.

[FL9] `imbalance_publication_jump` — the price jump when closing imbalances are published continues to the close | flow · event-triggered time series · 5-10 minutes. | PB
  T: Exchanges publish closing-auction imbalances at a fixed time (NYSE 15:45 until March 2019, then 15:50; Nasdaq 15:50, then 15:55). We don't have the feed, but the first-minute price and volume reaction reveals the imbalance side, and the imbalance must still be absorbed over the remaining minutes.
  U: L1000, split by listing exchange (`listing_exchange`).
  I: minute bars around the publication time `T_pub` of the stock's exchange and date; the bar starting at `T_pub` is complete one minute later.
  R: `j = r(T_pub, T_pub + 1 min)` sector-relative; trigger if `|j| > 3 ×` the stock's median absolute 1-minute return for 15:30-15:45 that day and the minute's volume is above 3× the earlier minutes' median. Enter at `T_pub + 1 min` with a marketable order in the sign of `j`; exit with a marketable order at 15:59.

[FL10] `post_cutoff_drift_reversal` — the last ten minutes' imbalance drift comes back overnight | reversal · cross-sectional · 15:59 to next open or 10:00. | PB
  T: The move between the imbalance publication and the close is compensation to those absorbing the auction imbalance; it reverts by the next morning.
  U: L1000; stronger expected on index-event days and for stocks with a high trailing closing-auction share.
  I: minute bars to 15:58 (complete at 15:59); trailing `close_auction_share` (previous sessions).
  R: at 15:59 compute sector-relative `d = r(T_pub, 15:59)`; if `|d| > 2 σ_w`, enter against it with a marketable order in the 15:59 minute; exit MOO next session. Equal weight, hedged with SPY in the after-hours or left sector-neutral by construction (long-short).

[FL11] `moc_fade_late_day_move` — fade the 15:00-to-cut-off move with a closing-auction order | reversal · cross-sectional · close to next open. | PA
  T: Brokers who guarantee the close pre-hedge and institutions rush to finish before the cut-off, so sector-relative moves in the 45 minutes before the cut-off with no news are mostly price pressure. A MOC order against them buys at the auction (no spread) and sells at the next open.
  U: L1000, sector-neutral long-short.
  I: minute bars to `T_cut − 2 min`; Benzinga and EDGAR timestamps since 14:00 for the no-news filter.
  R: at `T_cut − 2` rank sector-relative `r(15:00, T_cut − 2)/σ_w` among names with no article or filing since 14:00. MOC long the bottom 5%, short the top 5%; exit MOO.

[FL12] `loc_liquidity_provision` — resting limit-on-close orders away from the market | liquidity provision · time series per stock · close to next open. | PA
  T: Auction imbalances are absorbed by whoever left price-sensitive orders in the book. Resting LOC orders a fixed distance from the pre-cut-off price on both sides fill only when the auction dislocates, and earn the reversal.
  U: all 2,000 names; expected best in S1000 and on index-event days, where dislocations are largest.
  I: price at `T_cut − 2 min`; `close_auction_price` to judge fills (a LOC buy at limit *p* fills at the auction price if that price ≤ *p*; treat equality as unfilled to be conservative); sector ETF move from the cut-off to 15:59 to adjust for market moves ex post 
  R: at `T_cut − 2` place LOC buy at `P × (1 − k σ_30)` and LOC sell at `P × (1 + k σ_30)`, where `σ_30` is the stock's normal 30-minute volatility and `k = 2` (main). If filled, exit MOO next day; hedge the net filled book with SPY in the after-hours session or at the open.

[FL13] `close_dislocation_next_day` — fade the closing print's gap to late-day VWAP from the next open | reversal · cross-sectional · next open to next close (or 1-3 days). | PB
  T: When the closing-auction price sits far from the last half hour's VWAP on heavy auction volume, the auction absorbed a large one-sided order. Whatever is left of the dislocation at the next open keeps reverting during the day.
  U: L1000.
  I: `close_auction_price`, `vwap_last30`, `close_auction_share` (whole-session fields: by the card's rule known the next session; physically public minutes after 16:00, see open questions); the next open.
  R: `g = close_auction_price / vwap_last30 − 1`, sector-relative, XS z; require `close_auction_share` above its own 60-day 90th percentile. Next session: MOO against `g` if the overnight return has not already reversed more than half of `g`; exit MOC. Long-short.

[FL14] `day_flow_into_close` — the day's signed flow predicts the direction of closing demand | flow · cross-sectional · 15:30 to close. | PB
  T: A stock bought persistently all day (tick-rule imbalance to 15:30) is likely being accumulated by an institution with more to do; the last half hour and the auction see the same sign.
  U: L1000, sector-neutral.
  I: `ofi_tick_1530`, `ofi_tick_1500_1530`, `volume_1530` (usable on the day at 15:30).
  R: at 15:30 signal = XS z of `ofi_tick_1530` within sector, among names with `volume_1530` above the same-window 20-day median. Long top decile, short bottom; vVWAP(3) entry, MOC exit.

[FL15] `parent_order_footprint` — a smooth, volume-heavy drift marks a working order | flow · time series per stock · 13:00 to close, then 1-2 days the other way. | PB
  T: A large VWAP or participation order leaves a footprint: volume above the usual curve all morning, a steady one-way drift with little noise (high "efficiency ratio"), and signed flow of one sign in most 5-minute buckets. Such orders usually run to the close; the price impact then decays over the next day or two.
  U: L1000 without news since the previous close (news days drift for other reasons).
  I: 5-minute panel to 13:00; *(build)* tick-rule signed volume per 5-minute bucket; Benzinga and EDGAR timestamps.
  R: at 13:00 trigger if (i) volume since 09:45 ≥ 2× the same window's 20-day median, (ii) efficiency ratio `|r(09:45,13:00)| / Σ|5-min returns| ≥ 0.35`, (iii) at least 70% of 5-minute buckets have flow in the drift's sign, (iv) sector-relative drift ≥ 1 σ_w. Enter with the drift, vVWAP(3); exit MOC. Second leg: MOC against

[FL16] `multi_day_metaorder_and_exhaustion` — persistent multi-day flow continues, and its first break marks the reversal | flow · time series per stock · 10:00 to close; exhaustion leg 1-5 days. | PB
  T: Large institutional programmes run for several days. Three or more sessions of same-signed flow and morning flow of the same sign today mean the programme is live; the first day the morning flow flips, the buyer is done and impact starts to decay.
  U: L1000.
  I: `ofi_tick` of prior sessions (known next session), `ofi_tick_first30` (known at 10:00), daily sector-relative returns.
  R: *live* if `ofi_tick` had the same sign and was in its own top (or bottom) tercile on each of the last 3 sessions and `ofi_tick_first30` agrees today: enter with it at 10:00 vVWAP(3), exit MOC. *Exhausted* if the 3-day condition holds but `ofi_tick_first30` has the opposite sign beyond 1 XS σ: enter against the 3-day se

[FL17] `end_of_day_arbitrageur_retreat` — mispriced stocks get more mispriced into the close | flow · cross-sectional · 15:30 to close, then close to open. | PB
  T: Arbitrageurs avoid overnight risk and trim positions before the close: they cover shorts in overpriced, hard-to-arbitrage stocks (high idiosyncratic volatility, high short interest, lottery-like) and sell their longs. So overpriced stocks outperform in the last half hour and give it back overnight and next morning.
  U: all 2,000; long-short deciles on a mispricing score.
  I: daily-library characteristics from the previous session: idiosyncratic volatility, maximum daily return of the past month, short interest (2018+; short-volume ratio as proxy before), 12-month momentum, profitability, issuance.
  R: score = average XS rank of "overpricing" characteristics. At 15:30 long the most overpriced decile, short the least; vVWAP(3) in, MOC out. Second leg: MOC short the overpriced decile, cover MOO.

[FL18] `retail_day_trader_flatten` — retail favourites that ran intraday sag into the close | reversal / flow · cross-sectional event · 15:30 to close. | PB
  T: Day traders don't hold overnight. A stock that surged intraday on heavy retail buying carries day-trading inventory that must be sold before the close, so it underperforms in the last half hour.
  U: all 2,000, price under $50 emphasised (retail-heavy).
  I: `retail_volume_share_1530`, `retail_oib_1530` (usable at 15:30), `r(open, 15:30)`, `volume_1530` against normal.
  R: at 15:30 trigger if `r(open,15:30) > +2 σ_d`, `volume_1530 > 3×` normal, and the retail share of volume is in the top quintile of the stock's own history with positive `retail_oib_1530`. Short via vVWAP(3), cover MOC; hedge with the sector ETF. Mirror for crashes with retail net selling (weaker; shorting by retail is r

[FL19] `intraday_short_cover_bounce` — beaten-down, heavily shorted names bounce late as day shorts cover | flow · event · 15:15 to close. | PC
  T: Intraday short sellers who pressed a falling stock must buy back before the close, and under Rule 201 new shorts can't hit bids. A stock down sharply with heavy shorting gets net buying in the last 30-45 minutes.
  U: all 2,000.
  I: `r(prev close, 15:15)`, the minute-bar low so far (Rule 201 trigger: a trade at or below 90% of the previous adjusted close), prior-session short-volume ratio and its 20-day z (known), short interest (2018+).
  R: at 15:15 trigger if the stock is down more than 2.5 σ_d and more than 6%, no reversal yet (`r(14:15,15:15) ≤ 0`), and the trailing 5-day short-volume ratio z > 1. Long via vVWAP(3), exit MOC, sector-ETF hedge.

[FL20] `close_pressure_overnight_drift` — dealers are paid overnight for inventory taken at a weak close | reversal · time series · close to next open. | PB
  T: The equity premium is earned mostly overnight, and more so after sell-offs into the close, when dealers end the day long and are paid to hold the inventory until foreign buyers arrive.
  U: SPY, QQQ, IWM; sector ETFs as variants.
  I: `r(15:00, T_cut − 2)`, tick-rule flow of the ETF for 15:00-15:30 (`ofi_tick_1500_1530`, known 15:30), the day's return so far.
  R: at `T_cut − 2` if `r(15:00, T_cut − 2) < −0.75 σ_w` (main) buy MOC, sell MOO. Size ∝ the size of the late sell-off.

[FL21] `quarter_end_marking_the_close` — funds' big holdings are pushed in the last minutes of a quarter | calendar · cross-sectional · last 30 minutes of the quarter, then overnight to next close. | PB
  T: At quarter ends some funds push the closing prices of stocks they hold a lot of, and funds add to winners to dress their books; the last minutes' gains reverse on the first day of the new quarter.
  U: all 2,000; expected in S1000 and in quarter-to-date winners with high institutional ownership.
  I: quarter-to-date sector-relative return to the previous close; 13F ownership concentration (lagged per its card); minute bars on the day.
  R: last session of each quarter (and month, weaker). Leg 1 at 15:30: long the top decile of `QTD return rank × institutional concentration rank`, short the sector ETF; exit MOC. Leg 2 at `T_cut − 2`: MOC short the names of that decile with `r(15:30, T_cut − 2) > 0`, cover MOO or MOC of the first session of the new quarter

[FL22] `vol_control_deleveraging_close` — volatility-targeting funds sell at the close the day after a shock | flow · time series · 15:00 to close on day t+1. | PC
  T: Volatility-control and risk-parity strategies cut exposure after realised volatility jumps, with a one-day lag and mostly at the close. After a large index move, the next session's last hour carries their selling (after a calm stretch, slow buying).
  U: SPY, QQQ, IWM.
  I: SPY daily returns through the previous session (known at the open); VIX previous close.
  R: if `|SPY return|` yesterday exceeded 2 σ_d(60-day) and yesterday's 20-day realised volatility rose by more than 15% in one day: short SPY at 15:00 vVWAP(3), cover MOC.

[FL23] `overnight_return_persistence` — stocks that earn their returns overnight keep doing so | momentum (in the overnight component) · cross-sectional · close to open. | PA
  T: Different clienteles trade at the open and during the day. A stock whose past month's return came overnight (bought by the clientele that trades at the open) keeps earning overnight and losing intraday, and the reverse. The pattern is very persistent.
  U: L1000 (auction liquidity), dollar- and sector-neutral.
  I: daily opens and closes of the last 21-63 sessions (adjusted; known at the previous close; today's value is not needed).
  R: signal = sum of `r_on` over the last 21 sessions (to yesterday), XS z within sector. At `T_cut − 2`: MOC long the top decile, short the bottom; exit MOO next session.

[FL24] `intraday_return_persistence` — the mirror: past intraday winners keep winning from open to close | momentum · cross-sectional · open to close. | PB
  T: As FL23, for the intraday component: names with high trailing open-to-close returns continue to earn open to close.
  U: L1000.
  I: past 21 sessions' `r_oc` (known at the previous close).
  R: signal = `Σ r_oc` over 21 sessions, XS z within sector. MOO long top decile, short bottom; exit MOC.

[FL25] `beta_by_night_and_day` — high beta is paid overnight and charged during the day | calendar · cross-sectional · close to open, and open to close. | PB
  T: High-beta stocks earn positive returns overnight and negative returns intraday; the security market line slopes up at night and down by day. Whatever the cause (leverage-constrained investors buying beta at the open, or day-time speculation), it implies a book that flips sign at each auction.
  U: L1000; beta-sorted deciles, dollar-neutral (so net long beta at night, net short by day) or hedged with SPY to isolate the convexity.
  I: market beta from the daily library (previous session).
  R: MOC long the top beta quintile and short the bottom, exit MOO; at the same open MOO the opposite book, exit MOC. So each name is traded only at auctions, and the two books net: the position simply flips.

[FL26] `attention_open_overpricing` — attention stocks open too high and fade through the day | reversal · cross-sectional · open to close (or to 11:00). | PA
  T: Retail investors place buy orders overnight for stocks that caught attention the day before (extreme return, volume spike, news); these execute at the open, lifting the opening price, which then reverts during the day.
  U: all 2,000; short leg must be borrowable, so exclude the threshold list and (2018+) the top short-interest decile as a variant.
  I: yesterday's absolute sector-relative return, volume against 20-day median, Benzinga article count yesterday and overnight (`published` before 09:25), yesterday's `retail_volume_share` (known today); today's `r_on` is only known at the open, so the auction entr
  R: attention score = average XS rank of yesterday's `|return|`, abnormal volume and article count. MOO short the top 5% by attention, long the bottom half (or short SPY-beta hedge instead); exit MOC.

[FL27] `retail_flow_open_pressure` — yesterday's retail buying predicts a rich open | reversal · cross-sectional · open to midday or close. | PB
  T: Retail order flow is persistent from day to day. Stocks with extreme retail net buying yesterday get more of it queued for today's open, so they open rich and fade; the mirror for net selling is weaker.
  U: all 2,000.
  I: `retail_oib`, `retail_volume_share` of the previous session (known today), their 20-day z-scores.
  R: signal = z of yesterday's `retail_oib` × rank of `retail_volume_share`. MOO short the top 5%, long the bottom 5%; exit 11:00 vVWAP(3) (main) or MOC.

[FL28] `opening_auction_liquidity_provision` — resting limit-on-open orders away from the pre-market price | liquidity provision · time series per stock · open to 10:00-10:30. | PB
  T: The opening auction absorbs the overnight accumulation of market orders with little price-sensitive interest. LOO orders placed away from the last pre-market price fill only on dislocated opens and earn the first hour's reversion.
  U: all 2,000; names with pre-market trades in 09:00-09:27 so a reference price exists; no news or filing since the previous close.
  I: last pre-market trade before 09:27 (minute bars), SPY pre-market move over the same span, `open_auction_price` to judge fills (LOO buy at *p* fills at the auction price if it is below *p*), Benzinga and EDGAR timestamps.
  R: at 09:27 reference `P = last pre-market price`. Place LOO buy at `P (1 − k σ_on)` and LOO sell at `P (1 + k σ_on)`, `σ_on` = the stock's overnight volatility × sqrt of the share of the night remaining (a small number; main `k` such that the offset is about 40-60 bp for a typical mid cap). If filled, exit at 10:00 vVWAP

[FL29] `gap_liquidity_vs_information` — thin-volume gaps fade, heavy-volume gaps go | reversal and momentum by condition · cross-sectional event · 09:35 to 10:30 (fade) or to close (go). | PB
  T: An overnight gap made on little pre-market volume and no news is a liquidity artefact of the opening auction and fades in the first hour; a gap with heavy pre-market volume and news reflects information that the auction has only partly absorbed, and continues.
  U: L1000.
  I: sector-relative `r_on` using `open_auction_price` (known at the print), pre-market volume 04:00-09:29 against its 20-day median, `open_auction_volume` against its median, Benzinga and EDGAR items between the previous 16:00 and 09:30.
  R: at 09:35, among names with sector-relative `|r_on| > 1.5 σ_on`: *fade* those with pre-market volume below the median, open-auction volume below 1.5× median and no news (enter against the gap, vVWAP(3) from 09:35, exit 10:30); *go* with those with pre-market volume above 5× median and news (enter with the gap, exit MOC)

[FL30] `delayed_open_imbalance_fade` — a late opening print signals an imbalance that overshoots | reversal · event · 5-30 minutes after the print. | PC
  T: On NYSE a stock with a large opening imbalance opens late, while the DMM looks for the other side. A print well after 09:30 with a gap is a sign of one-sided market-on-open flow; the auction price overshoots and reverts over the next minutes.
  U: NYSE-listed names in L1000.
  I: `open_auction_time`, `open_auction_price`, `open_auction_volume` (known at the print); sector ETF move from 09:30 to the print.
  R: trigger if the opening print comes later than 09:32:00 (main; tune 09:31-09:35), no news since the previous close, and the gap net of beta × the sector ETF move up to the print exceeds 1 σ_on. Enter against the gap with vVWAP(2) starting the minute after the print; exit 30 minutes later.

[FL31] `first_half_hour_flow_continuation` — one-sided opening flow keeps coming | flow · cross-sectional · 10:00 to 13:00 or close. | PB
  T: Institutions start the day's orders at the open. A strongly one-sided first half hour (tick-rule imbalance) with the price not yet moved much means a patient buyer or seller who will keep working for hours.
  U: L1000, sector-neutral.
  I: `ofi_tick_first30` (known 10:00), `r(open, 10:00)`, first-half-hour volume against normal.
  R: at 10:00, signal = XS z of `ofi_tick_first30` within sector minus the part explained by `r(open,10:00)` (cross-sectional regression residual computed at 10:00 on that day's data only). Long top decile, short bottom; vVWAP(3) from 10:00, exit 13:00 (main) or MOC.

[FL32] `intraday_loser_overnight_bounce` — the day's sector-relative losers are bought back overnight | reversal · cross-sectional · close to next open. | PB
  T: Intraday selling pressure is absorbed by liquidity providers who are paid through the overnight return: the cross-section of the day's open-to-cut-off returns reverses from the close to the next open.
  U: L1000, sector-neutral.
  I: `r(open, T_cut − 2)` sector-relative; no-news filter from Benzinga and EDGAR timestamps for the session.
  R: at `T_cut − 2` rank sector-relative `r(open, T_cut − 2)/σ_d`. MOC long the bottom decile, short the top; exit MOO.

[FL33] `expiry_open_dislocation` — the special opening on monthly and quarterly expiries distorts single-stock opens | calendar · cross-sectional · open to 10:00. | PB
  T: Index options and futures settle on the opening prices of the third Friday (the special opening quotation). Index arbitrageurs unwind stock baskets at the open, so opening-auction volume is huge and S&P 500 members' opening prices are pushed together in one direction; the push reverts within the first half hour.
  U: estimated S&P 500 members against matched non-members in L1000; SPY.
  I: expiry calendar; `open_auction_price`, `open_auction_volume`; pre-market reference (last trade before 09:27) and SPY pre-market move; estimated membership (`sp500_members_pit`).
  R: on third Fridays, at 09:32 compute for each member `x = open_auction_price / P_0927 − 1 − beta × SPY move(09:27 → 09:31)`. The cross-sectional mean of `x` over members is the basket push. Trade against it: if positive, short SPY (or the 50 members with the largest `x` and abnormal auction volume) at 09:32 vVWAP(2), cov

[FL34] `margin_call_morning_capitulation` — forced selling peaks the morning after a multi-day slide | flow · time series and cross-sectional · 10:30 to close. | PB
  T: Margin calls go out overnight after large falls and are met or liquidated the next morning. After a multi-day slide, selling is forced and price-insensitive in the first 60-90 minutes; once it is done the market recovers in the afternoon.
  U: SPY, IWM; and the stocks most exposed: retail-heavy, high-beta, biggest 3-day losers.
  I: 3-day returns to the previous close; today's `r(prev close, 10:30)`; retail share (previous session).
  R: if SPY fell more than 4% over the previous 3 sessions and is down again at 10:30 by more than 0.5 σ_d: buy SPY at 10:30 vVWAP(3), sell MOC. Stock version: same days, long the decile of names with the worst 3-day return × highest retail share, hedged with SPY.

[FL35] `weekend_short_covering` — short sellers cover late on Friday and re-short on Monday | calendar · cross-sectional · Friday 14:00 to close; Monday open to 12:00. | PC
  T: Speculative short sellers dislike unbounded weekend risk: they cover on Friday afternoon and re-open on Monday morning. Heavily shorted stocks outperform late Friday and underperform early Monday.
  U: L1000; top against bottom short-interest quintile (2018+), or trailing 20-day short-volume ratio rank (2012+).
  I: short interest by its `known` date; short-volume ratio (previous session).
  R: Fridays (and the session before a holiday) at 14:00: long the top quintile by short interest, short the bottom, sector-neutral; exit MOC. Mondays: MOO the opposite book, exit 12:00.

[FL36] `open_auction_volume_surprise` — abnormal opening-auction volume without a gap marks an institutional programme | flow · event · 09:45 to close. | PC
  T: A stock with several times its normal opening-auction volume but a small gap has a large, price-insensitive but matched open order: typically a fund rebalance or a transition trade that continues through the day in the direction revealed by the first minutes.
  U: L1000, no news.
  I: `open_auction_volume` against its 20-day median (known at the print), `r(open, 09:45)`, *(build, optional)* signed flow 09:30-09:45.
  R: trigger if open-auction volume > 4× median, sector-relative `|r_on| < 0.5 σ_on`, no news. At 09:45 go with the sign of sector-relative `r(open auction price, 09:45)` if it exceeds 0.5 σ_w; exit MOC.

[FL37] `split_day_retail_open` — the first day at a lower price draws retail buying at the open | calendar · event · open to close on the execution day. | PC
  T: On the execution day of a forward split, retail investors who wanted a lower price buy at the open, and the stock opens rich and fades; over the next days retail ownership rises and intraday reversal strengthens.
  U: universe names with a forward split of at least 2-for-1 (`execution_date`; no announcement date is needed).
  I: split table (execution day known in advance in reality; in our data only the day itself, which is enough for a same-day trade decided before the open if the split is treated as known from the prior session's close: flag this assumption).
  R: on the execution day MOO short, cover MOC, hedged with the sector ETF.

[FL38] `european_close_inflection` — the morning trend loses its sponsor when Europe closes | calendar · time series · 11:30 to 13:00. | PC
  T: European investors and dealers are active in US stocks until the European close at 11:30 New York time. Morning trends partly driven by their flow stall or reverse after it. For three to four weeks a year the clocks differ and the European close falls at 12:30: a natural experiment.
  U: SPY, QQQ, IWM; stocks with high foreign revenue or sector tilt as a variant.
  I: `r(09:30, 11:30)` and its last-hour part; the calendar of US and European daylight-saving switches (public rule).
  R: at 11:30 (12:30 in mismatch weeks): if `|r(10:00, 11:30)| > 1 σ_w`, enter against it; exit 13:00.

[FL39] `sp500_add_announcement_to_effective` — buy additions at the first open, sell to index funds at the effective close | event · event-triggered · days (median 6 calendar days). | PB
  T: S&P announces changes after the close; index funds buy at the close before the effective date. Between the two, additions drift up as arbitrageurs position and demand curves slope down; deletions drift down.
  U: S&P 500 additions and deletions in `events_sp500` with `announce_basis = 'citation'`; hedge with SPY or the sector ETF.
  I: `known` (session after `announced`), `last_before`, `effective`. Never `trade_day` or the `sp_change` flag (hindsight).
  R: additions: MOO long on `known`, exit MOC on `last_before`. Deletions (not acquisition-related: filter on `reason`): MOO short on `known`, cover MOC on `last_before`. Skip rows with `known = effective`.

[FL40] `sp500_effective_day_path` — the intraday path on the index trade day, and the reversal after | event · event-triggered · 13:00 to close on `last_before`; then close to +1 to +5 days. | PB
  T: On the last day before the change, index funds buy additions at the close in enormous size. Arbitrageurs who hold the stock for them sell into the auction; the price runs up during the afternoon, peaks at the close, and falls over the next days. Deletions mirror it.
  U: as FL39.
  I: `last_before` (known in advance when `known < effective`), minute bars on the day.
  R: leg 1 on `last_before`: additions long at 13:00 vVWAP(3), exit MOC, hedged with SPY; deletions short. Leg 2: additions MOC short on `last_before`, cover MOC 3 sessions later; deletions MOC long, exit 3 sessions later (skip acquisition deletions).

[FL41] `sp500_announcement_after_hours` — trade the announcement in the after-hours session | event · event-triggered · minutes after the announcement to the next open. | PB
  T: The announcement comes around 17:15, when only the thin after-hours session is open. Part of the jump is made there and part at the next open; if after-hours prices under-react (few participants) there is a drift from the first after-hours trades to the next open, and if they over-react (retail chasing) there is a fade.
  U: S&P 500 additions (and deletions).
  I: `announced` date; the minute comes from the first Benzinga article naming the change (`published`) or, without one, the first after-hours minute after 17:00 with volume above 10× the stock's normal after-hours minute. After-hours minute bars to 20:00.
  R: at the detected time *t0* + 2 min, buy additions with a limit at the last after-hours price + 0.3% (fill judged from later after-hours trades at or below the limit); exit MOO next session.

[FL42] `russell_reconstitution_migrations` — predicted movers between the Russell 1000 and 2000 | event · cross-sectional · rank day to effective close (weeks), plus the effective day's afternoon. | PB
  T: A stock moving down from the Russell 1000 to the 2000 goes from a tiny weight in a big index to a large weight in a small one: net index buying. Moving up is the reverse. The flows are predictable from market caps on the rank day and are executed at the close of the reconstitution Friday.
  U: predicted migrants from the existing proxy (`russell_migrations`); long down-movers, short up-movers, hedged with IWM against SPY.
  I: `rank_day`, `preliminary`, `effective` (calendar public in advance); point-in-time market caps on the rank day.
  R: at the open after `rank_day`, MOO long predicted 1000→2000 movers and short 2000→1000 movers, weight ∝ predicted demand / dollar volume; exit MOC on `effective`. Intraday leg: on `effective`, enter at 14:00, exit MOC.

[FL43] `russell_day_close_reversal` — reconstitution-day closing dislocations revert on Monday | reversal · cross-sectional · Friday 15:59 to Monday open or close. | PB
  T: The reconstitution close is the heaviest auction of the year. Any stock whose price is pushed between the cut-off and the close, whatever the reason, reverts when normal trading resumes.
  U: all 2,000 on the reconstitution Friday.
  I: as FL10/FL12 on `effective`.
  R: run FL12 (LOC offsets) and FL10 (15:59 entry against the post-publication drift) on this day with wider offsets (k = 3) and exit at Monday's open (main) or close.

[FL44] `index_event_day_auction_reversal` — the same on MSCI days, quarterly expiries and S&P quarterly rebalances | reversal · cross-sectional · close to next open or close. | PB
  T: MSCI's four rebalance days and the four quarterly expiry Fridays (which carry the S&P quarterly share and float rebalance) have closing auctions several times normal size. Closing dislocations on these days are larger and revert more.
  U: L1000.
  I: event flags from `calendar.calendar` (MSCI, quarterly expiry; never `sp_change`); otherwise as FL11/FL12.
  R: run FL11 (MOC against the 15:00-to-cut-off sector-relative move) and FL12 on flagged days only, with exit MOO or MOC next session.

[FL45] `quarterly_share_rebalance` — index funds trade buybacks and issuance at the quarterly rebalance | flow · cross-sectional · days before the rebalance to its close; reversal after. | PB
  T: Index providers update share counts at the quarterly rebalance (third Friday of March, June, September, December): companies that bought back stock in the quarter get index-fund selling at that close, issuers get buying. The direction is predictable from share-count changes in filings.
  U: estimated S&P 500 members and large caps in L1000.
  I: shares outstanding from the cover pages of 10-Q/10-K filings (EDGAR, by `accepted`), the change between the last two filings public by the Friday a week before the rebalance; quarterly expiry calendar.
  R: signal = − change in shares outstanding (%) over the last reported quarter, for changes between 0.5% and 5% in absolute value (larger changes are handled by the index within the quarter). Five sessions before the rebalance: MOC short the top decile of net buyback (index will sell), long net issuers; exit MOC on the reb

[FL46] `equal_weight_etf_rebalance` — equal-weight funds sell the quarter's winners and buy its losers at one close | flow · cross-sectional within index · days to the rebalance close, reversal after. | PB
  T: Equal-weight indices (the S&P 500 Equal Weight; the S&P Select Industry indices behind XBI, KRE, XOP, XRT, XHB, KBE) reset to equal weights after the close of the third Friday of the quarter-ending month. They must sell what outperformed and buy what underperformed since the last rebalance, in amounts that are large for small constituents.
  U: estimated members of each index: S&P 500 estimate; industry members from SIC codes within the industry ETFs' scope (biotech, regional banks, oil and gas exploration, retail, homebuilders), hedged with the ETF itself.
  I: returns since the previous rebalance date (to the decision day's previous close); each fund's assets proxied by its trailing dollar volume and price (daily bars), or held constant per fund (see data we lack); stock dollar volume.
  R: `demand_i = −(r_i − r_index)` since the last rebalance, × fund assets / n members / stock dollar volume. Three sessions before the rebalance, MOC long the top decile of demand, short the bottom, within each index; exit MOC on the rebalance day. Reversal leg: opposite at that close, exit +3 days.

[FL47] `rule_based_index_front_run` — predict low-volatility and momentum index changes from their own rules | flow · event, cross-sectional · days to the rebalance close. | PB
  T: Rule-based indices publish their formulas. The S&P 500 Low Volatility index holds the 100 least volatile S&P 500 stocks over the past year and rebalances quarterly; MSCI's momentum and minimum-volatility indices rebalance in May and November. Changes can be predicted days ahead, and the funds (SPLV, USMV, MTUM) trade them at one close.
  U: predicted additions and deletions among estimated S&P 500 members (SPLV) and large caps (MTUM).
  I: 252-day realised volatility to the index's reference date (a daily input), the schedule, estimated membership; for momentum, 6- and 12-month risk-adjusted returns.
  R: on the reference date rank members by trailing 1-year volatility; predicted adds = names entering the lowest 100, deletes = names leaving (with a buffer of ranks 90-110 treated as uncertain). MOC long adds and short deletes from the reference date; exit MOC on the rebalance day. Reversal leg after.

[FL48] `nasdaq100_reconstitution_proxy` — predict the annual Nasdaq-100 changes | event · cross-sectional · weeks. | PC
  T: The Nasdaq-100 reconstitutes once a year (announced in the second week of December, effective after the third Friday), ranking Nasdaq-listed non-financial companies by market cap. QQQ and its trackers are large; changes are predictable from market cap and listing exchange.
  U: Nasdaq-listed non-financials ranked 80-125 by market cap.
  I: `listing_exchange`, SIC code (exclude financials), point-in-time market cap at the end of November.
  R: at the first December session, rank eligible names. Predicted adds: names ranked ≤ 75 that ranked > 100 a year earlier; predicted deletes: names ranked > 125 that ranked ≤ 100 a year earlier. Long adds, short deletes from the first December session's close to the third Friday's close.

[FL49] `share_issuance_index_catch_up` — index funds must buy new shares after stock-financed deals and big offerings | flow · event · 1-5 days, plus the implementation day's afternoon. | PC
  T: When a member issues many new shares (a stock-financed acquisition closing, a large follow-on), index funds must buy their share of the new shares at a set close: the merger's completion day or the next weekly share update (changes of 5% or more are applied weekly, announced on a Friday for the next Friday's close).
  U: estimated S&P 500 members that are acquirers in stock deals or issuers of large follow-ons.
  I: merger terms table (stock component, completion 8-K item 2.01 by `accepted`); 424B filings with offering size; shares outstanding.
  R: stock mergers: on the completion day (8-K 2.01 accepted, or the target's last trading day), long the acquirer from 14:00, exit MOC; variant from the previous close. Offerings above 5% of shares: long from the Monday after pricing to the close of the second Friday.

[FL50] `etf_flow_to_small_constituents` — heavy one-way ETF trading lands on the least liquid constituents at the close | flow · cross-sectional within industry · 15:30 to close; reversal next day. | PB
  T: When an industry ETF is bought heavily all day, authorised participants create shares and buy the basket, largely near the close. In an equal-weighted ETF every constituent gets the same dollars, so the small ones take the most pressure relative to their liquidity.
  U: stocks in the scope of XBI, KRE, XOP, XRT, XHB (equal-weight) and SMH, GDX, IBB (cap-weight) by SIC code.
  I: the ETF's `ofi_tick_1530` and `volume_1530` against normal (usable 15:30); the ETF's premium can't be seen; stock dollar volume.
  R: at 15:30, if the ETF's signed flow is beyond ±1.5 σ of its own history and its volume above 1.5× normal: long (flow positive) the least liquid third of constituents and short the most liquid third, beta-matched; vVWAP(3) in, MOC out. Reverse for negative flow.

[FL51] `etf_basket_gap_convergence` — an ETF away from its own basket is pulled back by the close | relative value · time series per ETF · 30 minutes to close. | PC
  T: Intraday, an ETF can drift from the value of its constituents; arbitrage closes the gap, usually by moving the less liquid side. With a synthetic basket we can see the gap and trade the side that will move.
  U: sector SPDRs and industry ETFs against baskets built from estimated members (S&P 500 estimate × sector, cap-weighted; SIC-based equal weight for the Select Industry ETFs).
  I: minute bars of the ETF and the basket names; the basket-to-ETF tracking regression from the previous 20 sessions.
  R: residual `e = r_ETF(open, t) − b × r_basket(open, t)`; at 14:30, if `|e| > 2.5 ×` the trailing standard deviation of the same quantity, short the ETF and buy the 10 most liquid basket names (or the reverse); exit MOC or when `e` halves.

[FL52] `month_end_pension_rebalance` — rebalancers sell the month's winner between stocks and bonds | calendar · time series · last 1-3 sessions of the month, concentrated 15:00 to close; reversal over 1-3 days. | PB
  T: Pension funds and balanced funds rebalance to fixed weights at month and quarter end. When stocks beat bonds over the month they sell stocks and buy bonds in the last days, heavily at the last close; the effect reverses in the first days of the new month.
  U: SPY against TLT (both have minute data); IWM, QQQ, LQD as variants.
  I: month-to-date total returns of SPY and TLT to the previous close and to 15:00 on the day.
  R: `g = MTD return(SPY) − MTD return(TLT)` at 15:00 on the last session. If `|g| > 3%`: short SPY and long TLT (if g > 0) at 15:00 vVWAP(3), exit MOC; then reverse at that close (MOC) and hold to the close of the second session of the new month.

[FL53] `turn_of_month_decomposition` — where in the day the turn-of-month return is earned | calendar · time series · overnight and intraday legs on sessions −1 to +3. | PB
  T: Stocks earn most of their return from the last day of the month through the third day of the next, driven by payment-cycle flows (salaries, pension contributions) and month-end liquidity needs before. If the inflows are invested by funds at the close or by retail at the open, the premium sits in specific legs.
  U: SPY, IWM, MDY.
  I: the calendar only.
  R: hold SPY from the close of session −2 to the close of session +3 as the baseline. Test legs: (i) overnight only (MOC to MOO), (ii) intraday only, (iii) last hour only. Trade the leg(s) the mechanism implies: my main is overnight legs plus the last hour of sessions −1 and +1.

[FL54] `sector_month_end_rebalance` — the month's best sectors are sold into month end | calendar · cross-sectional over ETFs · last session 15:00 to close; reversal 1-2 days. | PC
  T: Model portfolios and sector-rotation funds reset sector weights at month end; the month's outperforming sectors face selling into the last close and bounce after.
  U: the 11 sector SPDRs and 12 industry ETFs.
  I: month-to-date returns relative to SPY to 15:00 on the last session.
  R: at 15:00 on the last session, short the top 3 sectors by MTD relative return and long the bottom 3; exit MOC. Then the opposite at that close, held 2 sessions.

[FL55] `month_end_duration_extension` — bond index funds buy duration at the month-end close | calendar · time series · last session 13:00 to close. | PC
  T: Bond indices extend in duration at month end as bonds roll out and new issues enter; index funds buy long bonds into the last close of the month. TLT should drift up in the last hours of the month and give some back.
  U: TLT (LQD, HYG as variants).
  I: the calendar. (Bond indices are priced at 15:00; test both 15:00 and 16:00 exits.)
  R: last session of the month: long TLT at 13:00, exit 15:00 (main) or MOC; hedge none.

[FL56] `target_date_contrarian_flow` — balanced funds trade against large market moves over the following days | flow · time series · the last hour on the 1-5 sessions after a large relative move. | PC
  T: Target-date and balanced funds hold fixed stock-bond mixes and trade against moves: after stocks rise sharply against bonds they sell stocks over the next days and weeks, mostly at the close.
  U: SPY against TLT.
  I: 5-session relative return SPY − TLT to the previous close.
  R: if the 5-session relative return exceeds +4% (−4%): short (long) SPY against TLT at 15:00, exit MOC, on each of the next 3 sessions.

[FL57] `window_dressing_quarter_turn` — quarter-end losers are dumped before the holdings date and bounce after | calendar · cross-sectional · last 3 sessions and first 3 of the quarter. | PC
  T: Funds sell embarrassing losers and buy winners before quarter-end holdings are recorded. The quarter's worst performers are pressed in the last sessions and rebound in the first sessions of the new quarter.
  U: L1000 with high institutional ownership.
  I: quarter-to-date sector-relative returns to the previous close; 13F ownership (lagged).
  R: at the close 3 sessions before quarter end: MOC short the bottom decile of QTD sector-relative return, long the top; exit MOC on the last session. At that close reverse: long losers, short winners; exit MOC on session +3.

[FL58] `tax_loss_selling_turn` — year-to-date losers stop being sold in the last sessions of December | calendar · cross-sectional · last 5 sessions of the year (and of October) into the first 5 of the next period. | PC
  T: Tax-loss selling presses year-to-date losers through December; individual selling ends with the last trade date that settles in the tax year, and mutual funds' tax year ends on 31 October. Losers rebound once the selling stops.
  U: all 2,000; small caps and retail-heavy names (retail share from the trade features) emphasised.
  I: year-to-date returns to the previous close; retail volume share (previous sessions).
  R: at the close 4 sessions before year end: MOC long the bottom decile of YTD return among names with above-median retail share, short IWM; exit MOC on session +5 of January. Intraday form: in the last 10 sessions of December, losers are sold intraday by retail and recover overnight: MOC long, MOO out each night.

[FL59] `dividend_pay_date_reinvestment` — dividend reinvestment buys the stock on the pay date | calendar · event, cross-sectional · previous close (or the open) to the pay-date close; reversal 1-3 days. | PA
  T: On the pay date, dividend reinvestment plans and brokers' automatic reinvestment buy the stock with the cash just paid, whatever the price. The buying is predictable in day and rough size (yield × the share of holders who reinvest) and lifts the price on the pay date, with a reversal after.
  U: all dividend payers in the universe with `pay_date`; hedge with the sector ETF.
  I: `pay_date`, `cash_amount` (declared weeks earlier; usable from the session after `declaration_date`), price, retail share of volume (previous sessions), 13F institutional ownership (low ownership means more individuals).
  R: signal = quarterly dividend yield (cash amount / price) × (1 − institutional ownership). On the pay date: MOO long names in the top quintile of the signal among that day's payers (at least 0.5% quarterly yield); exit MOC. Reversal: MOC short, cover MOC 2 sessions later.

[FL60] `aggregate_dividend_payment_days` — market-wide dividend cash lifts the index | calendar · time series · the pay day (previous close to close), with intraday legs tested. | PB
  T: A large share of dividends is reinvested in the market on the day it is paid, through index funds and plans. Days when aggregate dividend payments are high see higher market returns; the money comes in at predictable times.
  U: SPY, IWM; the cross-section as a variant (stocks with high index weight get the passive part).
  I: for each session, the sum over all payers of `cash_amount × shares outstanding` with that `pay_date` (declared in advance), as a fraction of total market cap; known days ahead.
  R: if the day's aggregate payment is in the top decile of the trailing year's daily values: MOC long SPY the session before, exit MOC on the pay day.

[FL61] `ex_dividend_intraday_shape` — dividend seekers buy before the ex-date and leave at the ex-day open | calendar · event · cum-day 14:00 to close; ex-day open to close. | PB
  T: Investors who want the dividend buy in the days before the ex-date, most at the last cum-dividend close, and sell from the ex-day open. So the stock is rich at the cum-day close, the ex-day open is weak (beyond the dividend) and the stock recovers part during the ex-day.
  U: payers with quarterly yield of at least 0.5%; sector-ETF hedge.
  I: `ex_dividend_date`, `cash_amount`, known from the session after `declaration_date` (2013+; missing in 2012 for most).
  R: leg 1: on the last cum-dividend session, long at 14:00 vVWAP(3), exit MOC. Leg 2: ex-day MOO long, exit MOC (the return is measured on traded prices within the session, so no dividend adjustment is needed).

[FL62] `buyback_bid_support` — companies buying back stock lean against intraday weakness | flow / liquidity provision · event · 11:00 to 15:45. | PB
  T: Under the safe harbour (Rule 10b-18) an issuer can't open the stock, can't buy in the last 10 minutes (30 for less liquid names), can't pay above the highest independent bid, and may buy up to 25% of average daily volume. In practice desks and plans buy more when the stock is weak. So a company with an active programme supports its stock on down days in mid-session, outside its blackout window.
  U: L1000 names whose share repurchases in the last reported quarter exceed 0.5% of market cap (fundamentals, by filing time).
  I: repurchase amounts from the latest 10-Q/10-K (public at `accepted`); earnings dates to define the blackout (from two weeks before quarter end to two sessions after the earnings release); minute bars.
  R: at 11:00, among active repurchasers outside the blackout with no news today: long those with sector-relative `r(prev close, 11:00) < −1.5 σ_w`; vVWAP(3) in, exit 15:45 vVWAP(3) (before the support must stop), sector-ETF hedge.

[FL63] `buyback_safe_harbour_gap` — the issuer's bid is absent at the open and in the last ten minutes | flow · event · 15:50 to close; overnight rebound. | PC
  T: The same rule keeps issuers out of the opening trade and the last 10 minutes. For heavy repurchasers on weak days, support is present from just after the open to 15:50 and then vanishes: the last ten minutes and the closing auction should be relatively weak, and the next morning's support returns.
  U: as FL62.
  I: as FL62, plus `r(open, T_cut − 2)`.
  R: active repurchasers outside the blackout, down more than 1 σ_d sector-relative at `T_cut − 2`: MOC long (buy the unsupported close), exit 10:30 next session (after the issuer is back). Control: non-repurchasers with the same move.

[FL64] `overnight_offering_flip_pressure` — follow-on shares sold by flippers in the first hour | event · event-triggered · first day 10:30 to close, and 1-5 days. | PB
  T: A follow-on offering priced overnight is allocated at a discount; allocants who wanted the discount sell at the open and through the first hour, while short sellers who shorted before pricing can't cover with offering shares (Rule 105) and cover in the market later. The stock is pressed early on the first day and recovers.
  U: universe names with a 424B prospectus supplement or pricing press release accepted between 16:00 and 09:30.
  I: EDGAR `accepted` for 424B2/B3/B4/B5 and 8-K pricing items; Benzinga offering articles (`published`); the offer price needs parsing or a language model (ask: offer price, shares offered, primary or secondary, bought deal or marketed). Without the offer price: u
  R: on the first session after pricing, if the stock is below its open at 10:30 and sector-relative `r_on < −3%`: long at 10:30 vVWAP(3), exit MOC (main) or +3 sessions; sector-ETF hedge.

[FL65] `lockup_expiry_supply` — insiders' shares arrive at the open of the unlock day | event · event-triggered · close of day −3 to the unlock-day close; intraday leg open to 11:00. | PC
  T: At the end of an IPO lock-up (usually 180 days) insiders and venture funds can sell. The supply is known in advance; prices fall into and on the unlock day, with selling concentrated at the open, and stabilise after.
  U: universe names within 200 days of an IPO (424B4 after an S-1), which requires the stock to have reached the top 2,000 by dollar volume: mostly large, hot IPOs.
  I: IPO date from the first 424B4 `accepted` or the first daily bar; unlock = IPO date + 180 calendar days (the exact date is in the prospectus: a language model can read it; early releases happen).
  R: MOC short 3 sessions before the unlock date, cover MOC on the unlock day, hedged with the sector ETF or IWM. Intraday leg: MOO short on the unlock day, cover 11:00.

[FL66] `rule201_magnet_and_bounce` — the run to the short-sale trigger, and the relief after it | market rule · event · minutes to the close. | PB
  T: At a 10% fall from the previous close, Rule 201 bans short sales at the bid until the next day's close. Short sellers who want in must act before the trigger, so a stock at −8% to −9% is pulled toward −10% (a magnet), and once triggered, aggressive shorting stops and the stock bounces.
  U: all 2,000.
  I: previous close adjusted for splits and dividends (known), minute bars; trigger = first minute whose low ≤ 0.90 × adjusted previous close (complete one minute later).
  R: bounce leg: one minute after the trigger minute completes, if the trigger happened between 09:45 and 15:00 and there was no earnings release or news since the previous close (variant: any), long vVWAP(3), exit 60 minutes later (main) or MOC; sector-ETF hedge. Magnet leg: when the stock first trades at ≤ −8.5% with the 

[FL67] `rule201_second_day_and_lift` — the restricted day, and what happens when shorts may return | market rule · event · close of the trigger day to close of day +1; then close of +1 to 11:00 on +2. | PB
  T: The restriction lasts through the next session's close. On that day shorts can only sell passively, so downward pressure is muted and the stock drifts up; at that close the restriction lifts, and delayed shorting arrives the morning after.
  U: stocks that triggered Rule 201 on day *t* (from minute-bar lows, regular hours and pre-market: the rule also applies to pre-market trades).
  I: the trigger flag of day *t* (known when it happens).
  R: leg 1: MOC long on *t*, exit MOC on *t*+1, sector-ETF hedge. Leg 2: MOC short on *t*+1, cover 11:00 on *t*+2. Skip names that trigger again on *t*+1 (the restriction extends).

[FL68] `halt_reopen_overshoot` — volatility pauses reopen at stretched prices | market rule · event · 5-30 minutes after the reopen. | PC
  T: A limit-up/limit-down pause stops trading for at least 5 minutes and reopens with an auction. Liquidity is thin at the reopen and the auction often overshoots in the direction of the move; prices revert over the next 10-30 minutes when there is no news, and continue when there is.
  U: all 2,000, from 2013 (LULD fully phased in).
  I: pause proxy from minute bars: a gap of at least 5 consecutive missing minutes in a stock that normally trades every minute (median trades per minute above 20), preceded by a move of more than 4% in 5 minutes; the reopening bar is the first bar after the gap. N
  R: at the close of the reopening minute, if no article or filing appeared in the 60 minutes before the pause: enter against `r(pre-pause price, reopen bar close)` when it exceeds a further 2% in the move's direction; exit 30 minutes later. With news: enter with the move, exit 60 minutes later.

[FL69] `luld_band_proximity` — prices near the band are pinned or pulled | market rule · event · 1-10 minutes. | PC
  T: Limit-up/limit-down bands are 5% (large caps) or 10% around a 5-minute average reference price, and double in the first 15 and last 25 minutes. Near a band, liquidity providers pull back (a pause would trap them), so a fast move that has covered most of the band either runs to it (magnet) or snaps back. The band widths change at 09:45 and 15:35, which shifts where this happens.
  U: L1000 (5% band names: S&P 500 and Russell 1000 members, approximated by our rank and membership estimate).
  I: 1-minute bars; reference price ≈ mean price of the previous 5 minutes; band = 5% (10% for other names; doubled 09:30-09:45 and 15:35-16:00).
  R: when the last minute's close is within 1% of a band after a move of at least 3% in 5 minutes, enter against the move for 10 minutes (the reference price catches up and the band moves away, so a pause is avoided if the move slows); no-news names only.

[FL70] `threshold_list_forced_buy_ins` — close-outs of delivery failures are bought at the open | market rule · event · previous close to 09:45-10:00. | PC
  T: Regulation SHO requires brokers to close out persistent delivery failures by buying shares, and the close-out must be done by the start of regular trading on the deadline day. Stocks on the threshold list have such failures; forced buying hits the open.
  U: universe names on the Reg SHO threshold list (few at a time).
  I: threshold list (daily, known the next session); days on the list (close-out after 13 consecutive settlement days); fails-to-deliver arrive too late to use (2-6 weeks).
  R: for names on the list for 10-14 consecutive days: MOC long each day, exit 09:45 next session with vVWAP(3). Sector-ETF hedge.

[FL71] `short_squeeze_cascade` — forced covering continues into the close and peaks the next morning | flow · event · trigger to close; next day's first half hour fade. | PB
  T: When a heavily shorted stock jumps on volume, shorts hit risk limits during the day and margin calls overnight; brokers buy in at the next open. The squeeze continues into the close and tops out in the first half hour of the next session.
  U: all 2,000 with short interest above 15% of shares outstanding (2018+; before that, the top decile of the trailing 20-day short-volume ratio as a weak proxy).
  I: short interest by `known`; shares outstanding; minute bars; news timestamps.
  R: trigger at any 5-minute mark between 10:00 and 15:00 when `r(prev close, now) > +8%` and volume so far > 3× normal. Leg 1: long vVWAP(3), exit MOC. Leg 2: next session, short at 10:00 if the stock gapped up again by more than 3%, cover MOC.

[FL72] `block_print_pressure` — sell blocks leave a temporary dent, buy blocks a permanent mark | liquidity provision · event · 15-60 minutes. | PB
  T: Large blocks demand liquidity. Classic evidence: prices recover after seller-initiated blocks (the discount was a liquidity concession) but stay up after buyer-initiated ones (buyers pick their stocks; sellers sell for many reasons).
  U: L1000.
  I: *(build)* per minute: number and volume of block prints (at least 10,000 shares or $200,000), each signed by the tick rule against the last price-eligible trade, with the print's price gap to that trade, and a flag for off-exchange (TRF) prints. Late-reported 
  R: trigger when signed block volume in the last 5 minutes exceeds 2% of the stock's average daily volume, the block printed at least 10 bp through the prior price, and there is no news. After down-tick blocks: long one minute after, exit 30 minutes later. After up-tick blocks: long as well (continuation), exit 60 minutes 

[FL73] `odd_lot_slicing_flow` — informed algorithms hide in odd lots | flow · cross-sectional · 30-120 minutes. | PC
  T: Informed traders slice orders into odd lots, which were invisible on the tape before December 2013 and still don't set the national best quote. A burst of one-signed odd-lot trading carries more information per share than round-lot flow.
  U: L1000, with emphasis on high-priced stocks (above $100), where odd lots are most of the trading.
  I: *(build)* per 5 minutes from 2014: odd-lot signed volume (tick rule; odd lots are not price-eligible, so sign each against the last price-eligible trade) and round-lot signed volume.
  R: at each half hour from 10:00 to 15:00: signal = odd-lot imbalance over the last 30 minutes minus round-lot imbalance, XS z within sector, among names with at least 100 odd-lot trades in the window. Long the top 5%, short the bottom 5%; hold 60 minutes.

[FL74] `retail_contrarian_absorption` — retail buying of falling stocks marks the end of a liquidity-driven fall | reversal / flow · cross-sectional · 15:30 to close, overnight and next day. | PB
  T: Retail investors are contrarian within the day: they buy what is falling. When a stock falls on no news and retail net buying is heavy, retail (through wholesalers) is absorbing an institutional seller; once the seller finishes, price recovers. When retail is not buying a faller, the fall is more likely informed.
  U: all 2,000.
  I: `retail_oib_1530`, `retail_volume_share_1530` (usable 15:30), sector-relative `r(prev close, 15:30)`.
  R: at 15:30 among stocks down more than 1.5 σ_d sector-relative with no news: long those in the top quintile of `retail_oib_1530`, short those in the bottom quintile (retail also selling); enter vVWAP(3) or MOC, exit MOC next session.

[FL75] `dark_share_accumulation` — a rising off-exchange share with a flat price hides an institution | flow · cross-sectional · 15:30 to 1-3 days. | PC
  T: Institutions that don't want to move the price route to dark pools. A jump in the off-exchange share of volume that is not retail (sub-penny retail prints stay normal) with a quiet price suggests accumulation or distribution in the dark; the lit market learns the direction over the following days.
  U: L1000.
  I: `trf_volume_share_1530`, `retail_volume_share_1530`, `ofi_tick_1530`, `volume_1530` (usable 15:30), each against the stock's own 20-day history.
  R: non-retail dark share = `trf_volume_share_1530 − retail_volume_share_1530`; trigger if its own-history z > 2, volume above normal and sector-relative `|r(open,15:30)| < 0.5 σ_d`. Direction = sign of `ofi_tick_1530` on the lit tape (the dark trader's hedges and the leak). MOC in that direction, exit MOC 2 sessions later

[FL76] `expiry_pinning` — optionable stocks are pulled to strikes on expiry Fridays | calendar · event, per stock · 13:00 to close on expiry Fridays. | PB
  T: On option expiry days, hedging by market makers who are long options (they sell as the stock rises above the strike and buy as it falls below) and trading by option writers pull stock prices toward the nearest heavily traded strike. Closing prices cluster at strikes on expiry Fridays and not on other Fridays.
  U: L300 (active options), price $20-$500; sector-ETF hedge.
  I: monthly expiry calendar (third Fridays; weekly Fridays as a variant from 2012); price at the decision time; strike grid assumed from the price: $1 below $50 (variant $2.50), $5 from $50 to $200, $10 above; no option data, so the "heavily traded strike" is assu
  R: at 13:00 on a monthly expiry Friday, for names with no news that day and `d = (P − K)/P` where K is the nearest $5 multiple: if `0.3% < |d| < 1.5%`, trade toward K (short if above, long if below), vVWAP(3); exit when the price touches K or MOC. Size ∝ 1/σ_d.

[FL77] `pin_release` — pinned stocks resume their earlier trend after expiry | calendar · event · Friday close to the next 1-3 sessions. | PC
  T: A stock held at a strike through expiry week has had its move suppressed by hedging. On Monday the hedges are gone and the suppressed move happens.
  U: L300.
  I: Friday's minute bars (known by `T_cut − 2` for the pin test up to that time), the 10-session sector-relative return to the Thursday before expiry week.
  R: *pinned* if on the expiry Friday the stock stayed within 0.5% of a $5 multiple from 13:00 to `T_cut − 2` and its day range was under 0.6× normal. MOC on Friday in the direction of the sector-relative return over the 10 sessions before expiry week (if beyond 1 σ); exit MOC 2 sessions later.

[FL78] `expiry_week_shape` — large caps drift up in expiry week; find the leg | calendar · time series · Monday open to Friday open of expiry week, by leg. | PC
  T: Returns of large, heavily optioned stocks are higher in the week of the third Friday, attributed to dealers' hedge rebalancing as options decay. If hedging drives it, it should sit in specific legs of the day (hedges are adjusted near the close and at the open).
  U: SPY, QQQ; the top 100 stocks by market cap against ranks 500-1,000.
  I: the calendar.
  R: long the top-100 basket (or SPY) from the close of the Friday before expiry week to the open of expiry Friday; test overnight-only, intraday-only and last-hour-only legs; trade the legs that carry it. Long-short against mid caps as the hedge.

[FL79] `index_expiry_mean_reversion` — the index is sticky on expiry afternoons when dealers are long gamma | reversal · time series · 30 minutes, 12:00-15:30 on expiry days. | PC
  T: On expiry afternoons the gamma of at-the-money index options is at its highest. If dealers are long it (calm, rising markets), their hedging sells every rise and buys every dip, and SPY mean-reverts around round strikes.
  U: SPY, QQQ, IWM.
  I: expiry calendar: monthly Fridays throughout; weekly Fridays; Monday and Wednesday SPY expiries from 2016-2018 (dates by rule); the FL5 regime proxy; minute bars.
  R: on expiry days in the long-gamma regime, from 12:00 to 15:00: when SPY's 30-minute return exceeds 0.75 σ_w, enter against it; exit after 30 minutes. In the short-gamma regime do nothing (variant: follow the move).

[FL80] `round_number_barrier` — whole-dollar and ten-dollar levels hold on first touch | price level · event · 15-60 minutes. | PC
  T: Limit orders and option strikes cluster at round prices; investors buy just below and sell just above them. A stock approaching a major round number for the first time in days meets resting supply (from below) or demand (from above) and stalls or bounces, unless news and volume carry it through, in which case stop orders beyond the level extend the move.
  U: L1000; levels: multiples of $10 for prices $20-$200, $50 above, and $5 for prices under $50.
  I: 1-minute bars; the level must not have been touched in the previous 10 sessions (daily highs and lows); news timestamps.
  R: first touch from below (minute high ≥ level − 0.05% while the previous close was at least 1% below): if no news and volume in the approach is under 2× normal, short at the touch with a limit at the level (fill if a later trade prints at or above it), exit after 30 minutes or at a stop 0.5% above. Mirror from above. Bre

[FL81] `prior_extreme_first_touch` — yesterday's high and low and the 52-week high as stop and limit clusters | price level · event · 15-60 minutes (stall) or to the close (break). | PC
  T: Traders anchor on the previous day's high and low and on the 52-week high: profit-taking limits sit just below them, stop and breakout orders just beyond. A first touch without news stalls; a break on volume triggers the stops and runs.
  U: L1000.
  I: previous session's high and low, the 252-day high (split-adjusted, from daily bars to yesterday), 1-minute bars, news timestamps.
  R: as FL80 with the level = the 52-week high (main), yesterday's high, yesterday's low. Stall: first touch after 10:00 with no news and normal volume: fade for 30 minutes. Break: a 5-minute close 0.3% beyond on volume above 3× normal: follow to MOC.

[FL82] `vwap_gap_afternoon` — distance from the day's VWAP shapes afternoon flow | reversal · cross-sectional · 14:00 to close. | PC
  T: Institutional orders are benchmarked to the day's VWAP. A buyer working an order in a stock that has run far above VWAP is behind the benchmark and slows down; sellers benchmarked to VWAP are ahead and speed up. Net: without news, a large gap to VWAP at 14:00 partly closes by the close.
  U: L1000 (exact bar VWAP exists for ranks 1-1,000 in 2012-2021; elsewhere the hlc3 approximation).
  I: running VWAP from 09:30 to 14:00 (bars complete at 14:00), price at 14:00, volume against normal, news timestamps.
  R: `g = P_1400 / VWAP_(09:30-14:00) − 1`, sector-relative, XS z. Among no-news names with normal volume (0.7-1.5× the usual): long the bottom decile, short the top; vVWAP(3) in, MOC out.

[FL83] `round_time_order_start` — a new algorithmic order starts on the hour or half hour | flow · event, per stock · 25-55 minutes. | PB
  T: Scheduled execution algorithms are launched at round clock times and slice evenly from there. A jump in volume with one-signed flow in the first minutes after :00 or :30, absent just before, marks a new parent order that will keep trading for the next half hour or more.
  U: L1000, no news in the last hour.
  I: *(build)* per-minute signed volume (tick rule) and volume; the trigger uses minutes :00-:04 after a round time T ∈ {10:00, 10:30, …, 15:00} against :50-:59 before it.
  R: at T + 5 min: trigger if volume in [T, T+5) ≥ 2.5× volume in [T−10, T−5) and [T−5, T) averaged, signed-flow imbalance in [T, T+5) beyond ±0.4, and imbalance in the 10 minutes before below 0.15 in absolute value. Enter in the flow's direction, vVWAP(2); exit at T + 30 (main) or T + 60.

[FL84] `clockwork_child_orders` — second-level periodicity reveals a time-sliced order and when it will stop | flow · event, per stock · 15-60 minutes. | PC
  T: Time-slicing algorithms send child orders at fixed intervals, so their trades bunch in the first second or two of each minute (or every 30 seconds). A stock whose share of volume in those seconds jumps is being worked by such an algorithm; its direction is the sign of those prints, and the order usually ends at a round time or the close.
  U: L1000 names with enough trades per minute (median above 30).
  I: *(build)* per stock and 5-minute bucket: the share of volume and the signed volume printed in seconds 0-1 of each minute (and at second 30), against the expected 2/60 share.
  R: every 15 minutes: `clock share` over the last 15 minutes ≥ 3× the expected share and ≥ 3× the stock's own 20-day median for that time of day, with signed volume of those prints beyond ±0.5. Enter with the sign, vVWAP(2); exit at the next round half hour at least 15 minutes away, or when the clock share drops back for 1

[FL85] `lunch_liquidity_vacuum` — midday moves on thin volume come back | liquidity provision · cross-sectional event · 30-60 minutes. | PB
  T: Between about 11:30 and 13:30 volume and depth are at the day's low, so a moderately sized order moves the price more than at other times. Such moves, when not on news and not on unusual volume, are liquidity concessions and revert within the hour.
  U: L1000, sector-neutral.
  I: 5-minute panel; volume in the move against the same clock window's 20-day median; news timestamps.
  R: every 15 minutes from 11:45 to 13:30: sector-relative `r(t − 30, t)`; trigger if `|r| > 2.5 σ_w(30 min, that time of day)`, volume in those 30 minutes under 1.5× normal, no news in the last 2 hours. Enter against the move by limit order at the last price (filled if a trade prints at or through it in the next 3 minutes;

[FL86] `early_close_and_pre_holiday` — thin half days and the session before a holiday | calendar · time series · the pre-holiday session by legs; on early closes 12:30 to 13:00. | PC
  T: Returns before holidays have been abnormally high, and on 13:00-close days the usual close mechanics (rebalancing, hedging, auctions) are compressed into a thin market. Both shift where the day's return is earned, and make close-related trades (FL1, FL4, FL11) behave differently.
  U: SPY, IWM; small caps against large.
  I: the exchange calendar (known years ahead).
  R: (i) MOC long IWM and SPY two sessions before a market holiday, exit MOC on the pre-holiday session; legs tested separately (overnight, intraday, last hour). (ii) On early-close days run FL4 at 12:30 with the 09:30-10:00 signal and exit at the 13:00 auction.

[FL87] `pre_fomc_drift` — stocks rise in the 24 hours before the FOMC statement | calendar · time series · 14:00 the day before to 13:55 on the day. | PB
  T: The index has earned a large part of its premium in the 24 hours before scheduled FOMC announcements, with no matching move in bonds; one reading is that positioning and hedges are unwound as the uncertainty nears its end.
  U: SPY, QQQ, IWM; high-beta against low-beta stocks.
  I: `fomc.parquet`: scheduled meeting statement dates and times (use only scheduled meetings: exclude unscheduled statements, which were not known in advance).
  R: long SPY at 14:00 on the day before a scheduled statement, exit 13:55 on the day (10 minutes before for 14:15 and 12:30 statements). Legs: afternoon before, overnight, morning of.

[FL88] `gold_fix_window` — gold is pressed into the London afternoon fix and recovers after | calendar · time series · 09:45 to 10:45. | PC
  T: Producers and funds sell at the London PM benchmark (15:00 London, 10:00 New York), and dealers hedge ahead of it. Gold has tended to fall into the fix and rebound after it.
  U: GLD, GDX.
  I: the clock; in weeks when UK and US daylight-saving time differ the fix is at 11:00 New York (natural experiment); the fix became an electronic auction in March 2015 (regime split).
  R: short GLD at 09:45, cover 10:00; long at 10:02, exit 10:45. Conditional form: if `r(09:30, 10:00) < −0.5 σ_w`, long at 10:02, exit 10:45.

[FL89] `oil_settlement_window` — flows into the 14:30 crude settlement reverse after it | calendar · time series · 14:30 to 15:15. | PC
  T: Crude futures settle on trading between 14:28 and 14:30 New York; index funds, the oil fund itself and hedgers who need the settlement price trade into it. A push into the settlement on no news reverses after.
  U: USO; XOP, OIH and XLE as slower followers.
  I: minute bars of USO; the clock; USO's roll days (public schedule: roughly two weeks before the front contract expires; exact dates in the fund's roll calendar, not in our data).
  R: `p = r(14:00, 14:30)` for USO; if `|p| > 1.5 σ_w`, enter against it at 14:31 vVWAP(2); exit 15:15. Energy-stock form: trade XOP against the move with the same timing.

[FL90] `large_tick_liquidity_provision` — earn the spread where one cent is wide | liquidity provision · per stock · minutes. | PB
  T: For low-priced, liquid stocks the one-cent tick is a large spread in basis points (10 bp at $10), queues are long, and the price bounces between bid and ask for long stretches. A patient limit order that joins the queue after a small adverse move earns most of a tick when the bounce comes; the tick is wider than the adverse selection for names with heavy two-way retail flow.
  U: universe names priced $5-$15 with high dollar volume and a spread locked at one cent (the data card's cost table: about 5.8 bp effective half-spread under $10).
  I: *(build, quotes)* NBBO at 1-second resolution for these names (a subset, so the job is smaller): bid, ask, sizes; trades with size and time. Fill rule: a buy limit at the bid placed at time *t* is filled when cumulative trade volume at that price after *t* exc
  R: when the mid has fallen two ticks in the last 5 minutes with no news and the bid size is at least 2× the ask size, post a buy at the bid; if filled, post the sale one tick higher; cancel the entry after 5 minutes; stop out with a marketable order if the bid drops one tick below entry. Mirror on the sell side.

[FL91] `after_hours_no_news_dislocation` — thin after-hours prints away from the close revert by the open | liquidity provision · per stock · after hours to the next open. | PC
  T: After 16:00 a few hundred shares can move a stock's last price by a percent. When there is no news or filing, an after-hours price far from the close is a liquidity artefact, and a resting limit order there gets paid by the next open.
  U: L1000 without earnings that evening or the next morning and with no article or filing after 15:00.
  I: after-hours minute bars (16:00-20:00), `close_auction_price` or the daily close (physically public minutes after 16:00), Benzinga `published` and EDGAR `accepted` up to the decision minute; SPY's after-hours move for adjustment.
  R: at 16:10 place limit orders for each eligible name: buy at close × (1 − 1%) adjusted for beta × SPY's move since 16:00 (re-priced every 15 minutes until 19:45), sell at close × (1 + 1%). Filled if an after-hours trade prints at or through the limit after the order time (assume a fill of at most the printed volume). Can

[FL92] `index_member_excess_comovement` — index members overshoot on big index-flow days | relative value · cross-sectional · `T_cut` to the next open or close. | PB
  T: When the index is driven by futures and ETF flow, arbitrage transmits the flow to member stocks in proportion to index weight, whatever their own news. Members move more than matched non-members on such days, and the excess reverts once the flow stops.
  U: estimated S&P 500 members ranked 300-500 by market cap against non-members of similar size, sector and beta in L1000 (the membership estimate is least reliable exactly here: see open questions); for IWM, estimated Russel
  I: SPY's `r(prev close, T_cut − 2)`, SPY `ofi_tick_1530` and volume against normal; membership estimate (`sp500_members_pit`), betas (previous session).
  R: on days when `|SPY move| > 1.5 σ_d` and SPY volume is above 1.5× normal: MOC short members and long matched non-members if SPY is up (reverse if down), beta-neutral; exit MOO (main) or MOC next session.

[FL93] `first_and_last_hour_divergence` — the "smart money" gap between the last hour and the first half hour | time-of-day flow · time series and cross-sectional · days. | PC
  T: The first half hour reflects overnight retail orders and emotion; the last hour reflects institutions. When the index keeps rising in the first half hour but falling in the last hour for days, informed money is leaving, and the reverse.
  U: SPY, QQQ, IWM, sector ETFs; stocks in L1000 as a cross-sectional variant.
  I: for each past session, `r(09:30, 10:00)` and `r(15:00, 16:00 close)`; all known by the next session.
  R: `SMI_t = Σ over the last 10 sessions of [r(15:00, close) − r(09:30, 10:00)]`, standardised on its own 1-year history. If z > 1.5, MOC long and hold 5 sessions; if z < −1.5, short. Stock version: XS z of the same quantity within sector, long top decile and short bottom, 5-session hold.

[FL94] `friday_afternoon_derisking` — risk is cut before weekends in stressed markets | calendar · time series · Friday 14:00 to close; close to Monday open. | PC
  T: In stressed periods dealers and leveraged funds reduce positions before the weekend, when they can't trade. On Friday afternoons after a volatile week the index is sold into the close and the selling is given back at Monday's open if nothing happened.
  U: SPY, IWM, HYG.
  I: VIX previous close against its 1-year median; the week's return to Friday 14:00.
  R: on Fridays with VIX above 1.3× its 1-year median and a negative week-to-date return: short SPY at 14:00, cover MOC; then MOC long, exit Monday MOO.

[FL95] `unexplained_auction_volume` — a closing-auction spike we can't explain marks an index trade we can't see | reversal · event · next open to 3-5 sessions. | PB
  T: We lack S&P 400/600, MSCI, FTSE and ETF-specific change lists. But their trades show up as a closing-auction volume many times normal in a single stock on a day with no calendar event for the market as a whole. The price pressure of that auction reverts over the following days, as in FL40.
  U: all 2,000 (the events are in mid and small caps).
  I: yesterday's `close_auction_volume` and `close_auction_share` (known today), `close_auction_price`, `vwap_last30`, the 3-session sector-relative return before the event; flags to exclude market-wide event days and known S&P 500 and Russell events; earnings date
  R: event if `close_auction_volume` ≥ 8× its 60-session median and ≥ 30% of the day's volume, on a session where fewer than 5% of names have such a spike, no earnings within 2 sessions. Direction of the index trade = sign of the sector-relative return over the event day and the 3 sessions before it (positioning ahead of th

[FL96] `after_hours_announcement_detector` — find index announcements from the evening tape | event · event-triggered · next open to 3-5 sessions (the effective date is unknown: usually 3-7 sessions later). | PB
  T: S&P announces additions to all its indices around 17:15. A stock that suddenly trades heavy volume with a jump between 17:10 and 18:00, without an earnings release, has very likely been added to an index (S&P 400 and 600 changes are not in our tables). The drift to the effective date is larger for smaller indices' additions.
  U: all 2,000.
  I: after-hours minute bars; Benzinga articles after 16:00 (to exclude earnings, guidance and deals: a language model can classify the evening's articles for the stock as index-related or not: ask "is this an index inclusion or deletion announcement, and for which
  R: trigger if volume between 17:10 and 18:00 ≥ 20× the stock's median for that window, the price at 18:00 is ≥ 2% above (below) the close, and there is no earnings release, filing or non-index article since 16:00. Additions (jump up): MOO long next session, exit MOC 3 sessions later; deletions the reverse. Hedge with IWM.

[FL97] `etf_open_dislocation` — sector ETFs are mispriced in the first minutes, before their stocks have opened | relative value · time series per ETF · 2-15 minutes. | PB
  T: ETFs open at 09:30:00, but their constituents open over the next seconds and minutes. Until then market makers quote the ETF wide and its first prints can sit away from fair value; the gap closes within minutes as the stocks open.
  U: sector and industry ETFs against SPY (and against their own basket, once it is open).
  I: ETF and SPY 1-minute bars; `open_auction_price` of each; pre-market last prices; betas of each ETF on SPY from the previous 60 sessions of open-to-10:00 returns.
  R: at 09:32: `e = r_ETF(prev close, 09:32) − beta × r_SPY(prev close, 09:32) − [the same quantity measured at 09:27 pre-market, if the ETF traded]`. If `|e| > 3×` its trailing standard deviation, trade the ETF against `e` and hedge with SPY; exit 09:45.

[FL98] `five_dollar_threshold` — crossing below five dollars forces some holders out | price level · event · trigger to the close; 1-3 sessions. | PC
  T: Below $5 a stock loses margin eligibility at many brokers and falls outside many institutional mandates. A stock that crosses below $5 faces forced selling for a day or two, and then a relief bounce; crossing back above brings buyers back.
  U: universe members (priced at least $5 at the monthly rebuild) that fall through $5 within the month.
  I: minute bars; the previous 20 sessions' lows (to require a first cross).
  R: trigger: first 5-minute close below $4.95 after 20 sessions above $5. Short at the trigger (borrow permitting), cover MOC; then MOC long on the second session after the cross, exit 3 sessions later. Placebo: the same rule at $6 and $4.

[FL99] `late_market_move_stale_auction` — closing auctions can't fully absorb a market move that comes after the cut-off | lead-lag · cross-sectional · close to next open. | PC
  T: After the cut-off no new market-on-close orders can enter, and the auction book was built at earlier prices. When the index moves sharply in the last ten minutes, stocks with a large share of their volume in the auction close at prices that under-react to the move; they catch up after hours and at the next open.
  U: L1000, sorted by trailing closing-auction share and beta.
  I: SPY `r(T_cut, 15:59)` (known 15:59); stock beta and trailing `close_auction_share` (previous sessions); `close_auction_price` and the stock's price at 15:59 for the after-hours variant.
  R: if `|SPY r(T_cut, 15:59)| > 0.4%`: at 16:05, for each stock compute the shortfall `u = beta × SPY move (T_cut → 16:00) − [close_auction_price / P(T_cut) − 1]`; place after-hours limit orders at the closing price in the direction of `u` for the top decile of `|u|` among high auction-share names; exit MOO. Bars-only vari

[EV1] `news_confirmed_drift` — fresh story, confirmed by price and volume, drifts to the close | momentum · time series · intraday (15 min to close) | PA
  T: Firm news is absorbed over tens of minutes, not seconds, because many holders are not watching and institutions work orders over time. A first Story whose first minutes show an abnormal move on abnormal volume keeps going in the same direction.
  U: single stocks, L1000 main (spread small against the move); S1000 as a variant.
  I: first Story at T (`published`); minute bars to T+5; RVOL and z-move from earlier sessions.
  R: at T+5 compute z = z-move of AR(T−1, T+5) and RVOL(T, T+5). If |z| ≥ 2 and RVOL ≥ 3, and |AR(T−30, T−1)| < 1 own-σ (no pre-move), enter E2 in the direction of z. Exit MOC. Hedge beta with SPY. Equal risk per trade (size ∝ 1/σ).

[EV2] `news_untouched_first_touch` — a story the price has not noticed yet | momentum · time series · intraday (30 min to close) | PB
  T: Some stories land with no move at all before or in the first minute (mid-day, small names, nobody watching). When the price then starts to move, the first sustained push is the start of the reaction, not its end.
  U: single stocks, ranks 300-2,000 (attention is scarce there).
  I: first Story at T; minute bars T−60 to T+60.
  R: require |AR(T−60, T+2)| < 0.5 own-σ and RVOL(T−30, T) < 1.5 (untouched). Watch to T+60: the first time |AR(T, t)| exceeds 1.5 own-σ of a same-length window with RVOL ≥ 2 in the last 5 minutes is the trigger. Enter E2 in that direction, exit MOC or after 90 minutes, whichever is first. SPY hedge.

[EV3] `news_explains_move_fade` — the story arrives after the move | reversal · time series · intraday (30 min to close) | PB
  T: Many Benzinga items are written because a stock is already moving. Such a story brings attention, not information: late retail buyers (or sellers) pile in and the last leg reverses.
  U: single stocks, all ranks; main test in names with high retail share (`retail_volume_share`, previous 20 sessions, top third).
  I: Story at T; AR(T−90, T) and AR(T, T+10) from minute bars; retail share known the previous session.
  R: if |z-move of AR(T−90, T)| ≥ 3 (the move came first) and AR(T, T+10) has the same sign with RVOL ≥ 2 (the chase), enter E2 against the move at T+10. Exit MOC; stop if the move extends by a further 1.5 own-σ. Sector-ETF hedge.

[EV4] `news_burst_continuation` — several stories in half an hour | momentum · time series · overnight (to the close and next open) | PB
  T: When the newsroom writes three or more items on one name within 30 minutes, something large is being digested. Large information events take longer to price, and analysts and funds react over the rest of the day and the next morning.
  U: single stocks, L1000.
  I: article timestamps (rows, not merged Stories, any ticker count ≤ 3); minute bars.
  R: trigger when the third article on a name within 30 minutes is published (T3) and the name had ≤ 1 article in the previous 5 sessions' same clock window on average. Direction = sign of AR(first article − 5 min, T3 + 2). Enter E2 if |z| ≥ 2. Exit MOC (main) or next MOO. SPY hedge.

[EV5] `news_stale_repeat_fade` — textually stale story, price reacts anyway | reversal · time series · overnight (to the close and next day) | PB
  T: A story that largely repeats one from earlier in the week carries no information, yet attention-driven traders react. The reaction reverses.
  U: single stocks, all ranks; bodies needed, so 2019-2023 is the dense sample.
  I: body text at T; similarity to the name's previous 10 Stories (bag of words or embeddings, fitted on pre-2012 text only).
  R: staleness = mean cosine similarity of the article to the name's previous 10 Stories. If staleness is in the top quintile (within year) and |z-move of AR(T−1, T+15)| ≥ 2, enter E2 against the move at T+15. Exit MOC; variant exit at the next close. Hedge SPY.

[EV6] `nonews_shock_reversal` — a large move with no information behind it | reversal · time series · intraday (30 min to close) | PA
  T: A sharp intraday move with no Story, filing or analyst item is more likely a liquidity shock (a large order, a stop run) than information, and liquidity shocks revert as providers are paid.
  U: single stocks, L1000.
  I: minute bars; all event tables (Benzinga, EDGAR, analyst items) up to the decision; sector ETF move.
  R: at each 5-minute mark, if the sector-adjusted 30-minute z-move is ≥ 4 in absolute value, RVOL ≥ 3, and there is no event on the name since the previous close and none on a top-5 linked peer in the last 2 hours, wait 5 minutes (to let a late Benzinga story appear), re-check, then enter E2 against the move. Exit after 60

[EV7] `nonews_shock_informed_continuation` — a no-news move with an institutional footprint | flow · time series · overnight (to the close and next open) | PB
  T: Not every no-news move is noise. A move built by blocks and exchange-traded signed flow, with retail on the other side, looks like someone trading ahead of news that is not yet public; it continues until the news arrives.
  U: single stocks, L1000.
  I: new per-5-minute trade features: tick-rule signed volume split by venue (TRF or exchange), block volume share, sub-penny retail imbalance. All known at the end of each bucket.
  R: same no-news trigger as EV6 but at z ≥ 2.5 over 60 minutes. Footprint score = sign-consistent exchange order-flow imbalance (≥ 0.2 of volume) + block share above the name's 80th percentile + retail imbalance of the opposite sign. If all three hold, enter E2 with the move. Exit next MOO (main) or MOC. SPY hedge.

[EV8] `news_conditioned_reversal_book` — a 15:30 book: fade no-news movers, ride news movers | relative value · cross-sectional · overnight (15:30 to next open or close) | PA
  T: The day's winners and losers are a mix of information and price pressure. Sorting the same return by whether information arrived turns a weak reversal signal into two stronger ones with opposite signs.
  U: long-short baskets, L1000, sector-neutral.
  I: return from the previous close to 15:30; event tables to 15:30 (earnings, Stories, 8-Ks, analyst items since the previous close).
  R: at 15:30 compute each name's sector-adjusted return since the previous close, r. News names (any event since the previous close): score = +r. No-news names: score = −r. Go long the top decile and short the bottom decile of the score within each group, MOC entry, exit next MOO (main) or next MOC. Dollar- and sector-neut

[EV9] `lunch_news_slow_drift` — news at lunch is priced slowly | momentum · time series · intraday (to the close) | PB
  T: Between about 11:30 and 13:30 volume and attention are lowest. News released then is priced more slowly, so drift per unit of initial move is larger and lasts into the afternoon ramp in volume.
  U: single stocks, L1000.
  I: first Story or non-earnings 8-K with T in 11:30-13:30; minute bars.
  R: at T+10, if |z-move of AR(T−1, T+10)| ≥ 1.5 (a lower bar than EV1 because volume is thin), enter E2 with the move. Exit MOC. SPY hedge. Compare with the same rule for T in 09:45-11:00 and 14:00-15:00.

[EV10] `late_day_news_overnight` — news in the last hour, priced overnight | momentum · time series · overnight (MOC to next open or 10:30) | PB
  T: News arriving after about 15:00 leaves too little time for slow investors; closing-auction flows that day are dominated by index and risk trades unrelated to the news. The rest of the reaction comes overnight and the next morning.
  U: single stocks, L1000.
  I: first Story or non-earnings 8-K with T in 15:00-15:40 (must precede the MOC cut-off of the listing exchange by 5 minutes); minute bars.
  R: direction = sign of AR(T−1, min(T+8, cut-off − 2)); require |z| ≥ 1.5. Enter MOC. Exit next MOO (main). SPY hedge held overnight.

[EV11] `after_hours_news_next_open` — after-hours stories and the next morning | momentum · time series · intraday (next open to 10:30 or close) | PB
  T: After-hours trading is thin and dominated by fast traders; price discovery is incomplete. For non-earnings news after the close, the after-hours move under-states the full reaction, and the rest shows up between the open and mid-morning.
  U: single stocks, L1000 (after-hours bars exist for most of them).
  I: first Story or 8-K (non-earnings) with T in 16:00-20:00; after-hours minute bars; the next open.
  R: r_ah = return from the 16:00 official close to the last after-hours trade (need ≥ 20 after-hours trades after T). r_gap = close to next open. If sign(r_ah) = sign(r_gap) and |r_gap| ≥ 1.5 daily-σ-scaled overnight z, enter MOO with the gap; exit 10:30 (main) or MOC. If the gap has given back more than half of r_ah, no t

[EV12] `premarket_news_open_drift` — pre-open news that the pre-market did not trade | momentum · time series · intraday (open to 10:30) | PA
  T: A story at 07:00 with real pre-market volume is mostly priced by the open. A story with little pre-market trading is priced by the opening auction alone, which is a single noisy print; the adjustment continues in the first hour.
  U: single stocks, all ranks; S1000 gets its own test.
  I: first Story or 8-K with T between the previous 20:00 and 09:25; pre-market bars (04:00-09:30) volume after T; the opening print (first regular minute); 09:30-09:45 bars.
  R: participation = pre-market dollar volume after T ÷ the name's median daily dollar volume. For names with participation in the bottom half and |overnight z| ≥ 1.5, at 09:45 require AR(open, 09:45) to have the gap's sign; enter E2 with the gap; exit 10:30 or 11:30. SPY hedge.

[EV13] `gap_news_vs_nonews` — overnight gaps with and without a reason | relative value · cross-sectional · intraday (open to close) | PA
  T: A gap with a public reason is information; a gap without one is overnight price pressure in a thin market and tends to fade after the open.
  U: long-short, L1000, sector-neutral.
  I: overnight return (previous close to the opening auction), known at the open; all events between the previous 15:30 and 09:25.
  R: at the open, take names with |overnight sector-adjusted z| ≥ 2. No-event names: trade against the gap. Event names: trade with it. Enter E2 at 09:35 (variant MOO, using the pre-market last price at 09:25 as the gap estimate), exit MOC. Equal weight within each group, sector-neutral.

[EV14] `weekend_news_monday` — weekend and Friday-evening news | momentum · time series · intraday (Monday open to close) | PB
  T: News published between Friday's close and Monday's pre-market has two days to be read but no market to trade in; Monday's open concentrates the reaction and can over- or under-shoot. Bad news is disproportionately released then, and holders react slowly.
  U: single stocks, all ranks.
  I: Stories and 8-Ks with T from Friday 16:00 to Monday 04:00 (or the session before a holiday); Monday's open.
  R: for names with such an event and |gap z| ≥ 1, enter MOO with the gap, exit MOC. Hedge SPY. Compare with Tuesday-Friday after-close events (EV11) as the control.

[EV15] `neglected_name_news` — the first story in a long time | momentum · time series · days (entry intraday, exit in 1-3 sessions) | PB
  T: A name with no coverage for a month has few people set up to react. Its first story is priced slowly, and in the small half "no news" is the normal state, so such events are informative.
  U: single stocks, ranks 500-2,000.
  I: Story at T with no article of any kind on the name in the previous 30 calendar days; minute bars.
  R: at T+15 (session) or 09:45 (pre-open stories), direction = sign of AR since the previous close or T−1, whichever is later; require |z| ≥ 1.5. Enter E2; exit MOC of the next session. Sector hedge.

[EV16] `news_volume_without_price` — heavy trading on news, little price change | flow · time series · intraday (30 min to close) | PC
  T: When a story draws heavy volume but the price barely moves, two sides disagree and one is absorbing the other. Once the absorbing side is done, the price moves in the direction of the net aggressive flow.
  U: single stocks, L1000.
  I: first Story or 8-K at T; per-minute tick-rule signed volume (new feature) T to T+20; minute bars.
  R: at T+20, if RVOL(T, T+20) ≥ 4 and |z-move| < 0.75, compute OFI = signed volume ÷ volume over the window. If |OFI| ≥ 0.15, enter E2 in the direction of OFI. Exit after 90 minutes or MOC. SPY hedge.

[EV17] `news_price_without_volume_fade` — a move on news nobody traded | reversal · time series · intraday (30-60 min) | PC
  T: A price move after a story on thin volume is quotes backing away, not investors trading. If no volume follows within minutes, the move is not validated and reverts.
  U: single stocks, ranks 300-2,000.
  I: Story at T; minute bars T−1 to T+15.
  R: if |z-move of AR(T−1, T+15)| ≥ 2 and RVOL(T, T+15) < 1.2, enter E2 against the move. Exit after 60 minutes or when half the move is retraced. Sector hedge.

[EV18] `news_retail_vs_institutions` — after news, side with the non-retail flow | flow · time series · overnight (to the close and next close) | PB
  T: After a story retail traders tend to be contrarian on bad news and attention-buyers on good news; institutions trade on the content. When the two disagree in the first half hour, the non-retail side predicts the rest of the day and the next.
  U: single stocks, L1000.
  I: first Story or 8-K at T; per-5-minute sub-penny retail imbalance and tick-rule imbalance of non-TRF volume (new features), T to T+30.
  R: at T+30, retail_oib and exch_oib over the window. If they have opposite signs and |each| ≥ its own 70th percentile, enter E2 with exch_oib. Exit MOC (main) or next MOC. SPY hedge.

[EV19] `news_day_two_morning` — the second-day reaction | momentum · cross-sectional · overnight (MOC day 1 to 10:30 day 2) | PA
  T: A news day ends with unfinished business: overnight readers, analysts' notes the next morning, funds that trade on a one-day lag. The first hour of day 2 continues day 1's news-driven move.
  U: long-short, L1000, sector-neutral.
  I: for each name with a first Story or 8-K in day 1's session before 15:00: news-window return = AR(T−1, 15:30).
  R: at 15:30 rank event names by news-window z; long the top third, short the bottom third, enter MOC, exit 10:30 next day by E2 (main) or next MOO. Sector-neutral, equal weight.

[EV20] `analyst_echo_overnight` — front-run the next morning's analyst notes | momentum · time series · overnight (MOC to next 10:00) | PB
  T: After a large news-driven move, brokers publish rating and target changes the next morning in the direction of the move. Their clients trade on them at and after the open. Holding overnight from the news day's close captures the echo.
  U: single stocks, L1000 with ≥ 5 distinct brokers in the past year (analysts must exist to echo).
  I: day-1 event names with |AR(prev close, 15:30)| ≥ 3 daily-σ-scaled z; broker counts from parsed analyst items known before day 1.
  R: at 15:30 select such names; enter MOC with the move; exit at 10:00 next day (E2). SPY hedge.

[EV21] `attention_open_fade` — yesterday's attention makes today's open too high | reversal · cross-sectional · intraday (open to close) | PA
  T: Retail buyers act on yesterday's vivid events at today's open, pushing the opening price up; the price falls back during the day.
  U: short basket against sector ETFs, all ranks; main in retail-heavy names.
  I: day t−1 attention = article count on the name (rows, incl. list channels) relative to its 60-day mean, plus |return| and RVOL of t−1; overnight return into t; all known at the open of t.
  R: at the open of t, names in the top 5% of t−1 attention with a positive overnight return above 1 z: short MOO, cover MOC. Hedge with the sector ETF. Skip names with a fresh event after the previous close (those are EV11/EV12).

[EV22] `llm_direction_materiality` — a language model reads the story | event · time series · intraday (5 min to close) | PA
  T: Most stories are immaterial; a few change the value of the firm. A reader that scores direction and materiality at T can act before the slow part of the market, and can ignore the noise that dilutes every count-based news signal.
  U: single stocks, all ranks; score only first Stories with a body (cost control: about 20-40k articles a year).
  I: title, teaser and body at T (latest version: a caveat, since under 2% of rows are edited more than an hour later).
  R: ask the model: (1) direction for the equity, −2…+2; (2) materiality, 0-3; (3) is this new information or a report of something already public, and when; (4) event class. If |direction| = 2, materiality ≥ 2 and "new", enter E2 at T+1 in the model's direction. Exit MOC. SPY hedge. Size by materiality.

[EV23] `llm_market_disagreement` — when the reader and the tape disagree | other · time series · intraday (15 min to close) | PB
  T: If a careful reading says "clearly good" and the stock falls in the first minutes (or the reverse), either the reading misses something or the first trades were noise. Testing which side wins tells us whether to follow or fade first reactions.
  U: single stocks, L1000.
  I: EV22's scores at T; AR(T−1, T+10).
  R: if |direction| = 2, materiality ≥ 2, and z-move of AR(T−1, T+10) ≤ −1 in the model's terms (price moved against the reading), enter E2 at T+10 in the model's direction. Exit MOC; stop at a further 1.5 σ against. SPY hedge. The mirror variant follows the tape.

[EV24] `llm_complexity_underreaction` — news that is hard to read | momentum · time series · days (entry intraday, 1-3 sessions) | PB
  T: News that needs work to value (a contract with staged payments, a regulatory step, a legal ruling, a change in terms of debt) is priced more slowly than news with a number in the headline.
  U: single stocks, all ranks.
  I: EV22's read, plus: "how hard is it to put a dollar value on this for shareholders, 0-3?" and "is a headline number given?".
  R: for stories with materiality ≥ 2 and complexity ≥ 2, at T+30 take the sign of AR(T−1, T+30) (or the model's direction if |z| < 1). Enter E2; exit MOC of the next session. Sector hedge.

[EV25] `llm_original_vs_recap` — is this the first telling? | event · time series · intraday (5 min to close) | PA
  T: The newsroom mixes first reports with recaps. Only first reports are worth chasing; recaps are worth fading when they draw attention. A model can tell which from the text ("announced today" against "shares are trading higher after").
  U: single stocks, all ranks.
  I: title, teaser, body at T; question: "does the text describe an announcement being made now, an announcement made earlier (how much earlier), or a price move?".
  R: label each Story original / lagged / move-recap. Originals: apply EV1 with the confirmation window cut to 2 minutes. Lagged (≥ 30 minutes old by the text): no entry on the first reaction; apply EV19. Move-recaps: apply EV3. Report the three groups side by side.

[EV26] `untagged_mention_propagation` — firms named in the text but not tagged | lead-lag · time series · intraday (30 min to close, next open) | PA
  T: A story about firm A often names a customer, supplier, partner or rival B in the body without tagging B's ticker. Traders who follow B by ticker never see it. B's price reacts late.
  U: single stocks (B), all ranks; A must have a |z| ≥ 3 reaction.
  I: body at T; entity extraction (a fixed company-name dictionary built point in time from the security master, or an LLM) for names not in `tickers`; A's reaction to T+10.
  R: when A's AR(T−1, T+10) has |z| ≥ 3, for each untagged B ask the model for B's role (customer, supplier, partner, rival, acquirer, other) and the expected sign for B. If B's own |z| over the same window is < 1, enter B by E2 in the expected sign. Exit MOC (main). Hedge with B's sector ETF.

[EV27] `rule201_news_day` — short-sale restriction triggered by bad news | reversal · time series · overnight (trigger to next close; then day 3) | PC
  T: When bad news takes a stock down 10% from the previous close, Rule 201 bars shorting at the bid for the rest of that day and all of the next. Selling pressure loses its most aggressive part; the price stabilises or bounces while the rule is on, and the decline can resume when it lifts.
  U: single stocks, all ranks.
  I: minute lows against the previous official close (trigger time = first trade at −10% or lower); event tables for whether there is news.
  R: at the trigger + 15 minutes, if a negative event exists since the previous close, enter long by E2; exit next MOC. Variant leg: short at the MOC of the day after the trigger, cover one session later (the rule lifts). Sector hedge.

[EV28] `halt_reopen_after_news` — reopening after a news halt | reversal · time series · minutes (5-30 min after reopening) | PC
  T: A halted stock reopens through an auction with a wide range of opinions and little depth; the reopening print often overshoots, and the first minutes after it give back part of the jump.
  U: single stocks, all ranks; halts approximated.
  I: a gap of ≥ 5 minutes with no bar during the session in a name that normally trades every minute (≥ 95% of minutes with a bar in the prior 20 sessions), followed by a bar whose open is ≥ 3% from the last pre-gap close; a Story or 8-K inside or just before the g
  R: at the end of the first full minute after trading resumes, enter E2 against the jump. Exit 30 minutes later or MOC. Sector hedge. Separate test for volatility pauses with no news (5-minute gaps after a fast move).

[EV29] `fda_decision_intraday` — regulatory decisions for drug and device makers | momentum · time series · overnight (to the close and next close) | PB
  T: An approval, rejection or trial read-out changes a small biotech's value by tens of percent. The first print is set by a few fast traders; specialist funds re-underwrite over hours and generalists over days.
  U: single stocks with SIC 2833-2836, 3841-3845, 8731; mostly ranks 500-2,000. XBI hedge.
  I: Story in channel `fda` (or `biotech` with an LLM topic of "regulatory decision or clinical result") at T; minute bars.
  R: at T+10, if |AR(T−1, T+10)| ≥ 5% (against XBI) with RVOL ≥ 5, enter E2 with the move. Exit MOC; variant next MOC. Hedge XBI.

[EV30] `fda_approval_sell_the_news` — approvals in small biotechs fade | reversal · time series · days (entry intraday, exit in 1-5 sessions) | PC
  T: An expected approval was bought in advance by event traders who sell into the announcement, and the company often raises equity within days. The pop fades.
  U: single stocks, biotech SICs, market cap under about $5bn (point in time).
  I: as EV29, positive events; run-up = sector-adjusted return over the 20 sessions before T (daily data); shelf on file (S-3 `shelf_registration` or EFFECT within 3 years).
  R: if AR(T−1, T+30) ≥ +5%, the 20-session run-up is ≥ +15% and a shelf is on file, short by E2 at T+30; cover at the MOC 3 sessions later. Hedge XBI. Skip hard-to-borrow names (short interest above 20% of float from 2018).

[EV31] `offering_priced_overnight_rebound` — follow-on offerings priced overnight | reversal · time series · intraday (open to close, next days) | PA
  T: An overnight follow-on is priced at a discount and allocated to funds; the stock opens near the offer price under pressure from arbitrage shorts and flippers, then recovers part of the discount as the supply is absorbed.
  U: single stocks, all ranks.
  I: a 424B5 / 424B4 / 424B7 (`offering`, `resale_offering`, not `note_program`) accepted between the previous 16:00 and 09:25, or a Story in channel `offerings` in the same window; overnight return ≤ −3%.
  R: enter long MOO; exit MOC. Sector hedge. Variant: enter at 10:00 by E2 after the first half hour's selling.

[EV32] `offering_intraday_announcement` — an offering or shelf announced during the session | momentum · time series · overnight (to the close and next open) | PB
  T: An intraday announcement of an equity raise (less common, often smaller firms or at-the-market programmes) drops the price at once, and the fall continues as the deal is marketed and shorts press toward the expected offer price.
  U: single stocks, all ranks; borrowable names.
  I: Story in `offerings` or a 424B5 / 424B3 prospectus supplement / S-3 accepted 09:30-15:30 at T.
  R: at T+5, if AR(T−1, T+5) ≤ −1.5%, short by E2. Cover MOC (main); if the deal has not priced by the close, variant holds to the next MOO (pricing is usually overnight) and then flips to EV31.

[EV33] `buyback_announcement` — repurchase announcements | momentum · time series · days (entry intraday, exit 1-5 sessions) | PB
  T: A new or enlarged repurchase authorisation is a positive signal priced only partly on the day; the daily literature finds drift for months, so the first hours should show it too.
  U: single stocks, all ranks.
  I: Story in channel `buybacks` at T (session or pre-open); LLM or a fixed regex extracts the authorised amount; market cap from the previous session.
  R: size = authorisation ÷ market cap. If size ≥ 3% (or no size but a positive first reaction of z ≥ 1), enter E2 at T+5 (09:45 for pre-open), long. Exit MOC of the 3rd session. Sector hedge. Exclude announcements inside an earnings release unless the Story is a separate item.

[EV34] `dividend_change_news` — dividend raises, cuts, initiations and specials | event · time series · days (entry intraday, exit 1-5 sessions) | PB
  T: Dividend changes carry management's view of durable cash flow. Cuts and omissions are priced fast but not fully; initiations and large raises drift up as income funds can now buy.
  U: single stocks, dividend payers (and initiators), all ranks.
  I: Story in `dividends` at T; LLM or regex gives old and new amount; the firm's dividend history from the vendor records as known the session before (to compute the change where the text gives only the new amount).
  R: change = new ÷ last regular amount − 1. Raise ≥ 10% or initiation: long. Cut or omission: short. Enter E2 at T+5 (09:45 if pre-open, MOO if after the close). Exit MOC 3 sessions later. Sector hedge.

[EV35] `stock_split_announcement` — split announcements draw buyers | momentum · time series · days (entry intraday or next open, exit 1-5 sessions) | PC
  T: A forward split changes nothing fundamental but draws retail attention and signals confidence; the announcement pop continues for days. Reverse splits signal distress and drift down.
  U: single stocks, all ranks.
  I: Story in `stock split` at T (the splits table has no announcement date, so news is the only source); LLM or regex gives the ratio and direction.
  R: forward split: long by E2 at T+5 (MOO next session if after the close); exit MOC 3 sessions later. Reverse split: short, same clock. Sector hedge.

[EV36] `mna_rumor_spike_fade` — takeover chatter | reversal · time series · days (entry intraday, exit 1-5 sessions) | PB
  T: Most takeover rumours never become bids. The spike on a rumour story is bought by momentum and retail traders; absent a confirmation within hours, it decays.
  U: single stocks, L1000 (borrow needed).
  I: Story in `rumors` (with or without `m&a`) at T; minute bars; LLM grades the source (named outlet citing people familiar, unsourced chatter, a denial).
  R: if AR(T−1, T+30) ≥ +3% and no 8-K, Rule 425 or SC TO filing has appeared, short by E2 at T+30; cover MOC 3 sessions later; stop out at once on any merger filing or a second Story citing talks. Sector hedge.

[EV37] `mna_target_rivals` — a bid for one firm reprices its rivals | lead-lag · cross-sectional · intraday (open or T+5 to close, next close) | PB
  T: A takeover bid raises the odds that similar firms are next and reveals a buyer's valuation of the industry. Rivals rise, but with a lag of minutes to hours because the link has to be made by a person.
  U: baskets of the target's closest rivals (same 4-digit SIC, 10-K competitor graph, text-similarity top 5), similar size or smaller.
  I: target event: Story in `m&a` with the target's jump ≥ +10% (z ≥ 5), or an SC TO-T / 8-K 1.01 with merger terms, at T; link graphs known the month before.
  R: at T+5 (or the open for overnight deals) buy the 3-5 closest rivals not yet up more than 1%, equal weight; exit MOC. Hedge with the sector ETF.

[EV38] `mna_acquirer_drift` — acquirers keep falling on stock deals | momentum · time series · days (entry at open or T+10, exit 1-5 sessions) | PB
  T: Acquirers paying with stock fall on the announcement (overpayment, dilution) and merger arbitrageurs short them steadily while they build the spread trade. The selling lasts days.
  U: single stocks (acquirers), L1000.
  I: our company is the acquirer in a `merger_communication` (Rule 425), `merger_registration`, or an 8-K 1.01 plus an `m&a` Story, at T; stock or mixed consideration from `merger_terms` (to 2021) or an LLM read of the Story or 8-K text; deal value ÷ acquirer marke
  R: if the deal is at least part stock, deal value ≥ 10% of the acquirer's cap and the acquirer's first reaction is negative (AR to T+10, or the gap), short by E2 (or MOO); cover MOC 5 sessions later. Sector hedge.

[EV39] `guidance_news_midquarter` — guidance changes outside the earnings release | momentum · time series · days (entry intraday or open, exit 1-3 sessions) | PA
  T: A mid-quarter guidance change is unscheduled, so fewer investors are prepared than on an earnings date, and the reaction is slower. Cuts in particular are followed by analyst revisions for days.
  U: single stocks, all ranks.
  I: Story in `guidance` at T with no 8-K item 2.02 for the firm's regular quarterly release within ±1 session; LLM (or the first reaction) gives the direction: raised, lowered, reaffirmed, withdrawn.
  R: raised: long; lowered or withdrawn: short; reaffirmed: no trade. Enter E2 at T+5 (MOO if overnight). Require the first reaction to agree in sign. Exit MOC of the next session. Sector hedge.

[EV40] `contract_award_small_cap` — contracts that are large for the winner | momentum · time series · days (entry intraday or next open, exit 1-3 sessions) | PB
  T: A contract worth a large share of a small firm's revenue is material but announced without fanfare (government awards are posted in batches late in the day). The price adjusts over a day or more.
  U: single stocks, ranks 300-2,000.
  I: Story in `contracts` at T; contract value by regex or LLM; trailing-twelve-month revenue from fundamentals as known.
  R: size = value ÷ TTM revenue. If size ≥ 5%, long by E2 at T+5 (MOO if after the close); exit MOC of the next session. Sector hedge.

[EV41] `short_seller_report` — activist short reports | momentum · time series · days (entry intraday, exit 1-5 sessions) | PB
  T: A public short report drops the target sharply; holders cannot verify the claims quickly, so selling continues for days, while companies that rebut convincingly bounce.
  U: single stocks, all ranks; borrow cost matters.
  I: Story in `short sellers` at T; LLM asks whether a new report or position is being disclosed (against commentary on short interest); minute bars.
  R: if "new report" and AR(T−1, T+15) ≤ −4%, short by E2; cover MOC 3 sessions later. Sector hedge. If the firm issues a rebuttal Story or 8-K, reassess: cover (variant: flip long if the price recovers half the drop within the day).

[EV42] `management_departure_news` — sudden executive departures | event · time series · days (entry intraday or open, exit 1-5 sessions) | PB
  T: An abrupt CEO or CFO exit (effective at once, no successor) signals trouble that has not surfaced yet. The first drop is followed by more as investors wait for the other shoe.
  U: single stocks, all ranks.
  I: Story in `management` or an 8-K item 5.02 at T (see EV83 for the filing version); LLM classifies: role, planned retirement or abrupt, successor named, stated reason.
  R: abrupt CEO or CFO exit without a successor: short by E2 at T+5 (MOO if overnight) when the first reaction is negative; cover MOC 3 sessions later. Sector hedge. Activist-driven ousters at under-performers (price down ≥ 30% in a year) are the opposite case: long.

[EV43] `tv_mention_fade` — television picks | reversal · time series · days (next open to close, up to 5 sessions) | PC
  T: A recommendation on a popular TV show sends viewers to buy overnight and at the open; the opening price overshoots and reverses.
  U: single stocks, all ranks; 2012-2018 only (channels `jim cramer`, `fast money`, `cnbc` end in 2018).
  I: articles in those channels at T (recaps published in the evening or early morning); single-ticker or ≤ 5 tickers; LLM or keywords give buy or sell.
  R: for positive mentions published between 16:00 and 09:00 with a positive gap of ≥ 0.5%, short MOO, cover MOC. Sector hedge.

[EV44] `premarket_movers_list_fade` — names on the pre-market gainers list | reversal · cross-sectional · intraday (open to 11:00 or close) | PA
  T: Pre-market movers lists are read by retail traders minutes before the open. Listed gainers attract market-on-open buying that pushes the opening print above fair value; the price falls back in the first hours.
  U: universe names tagged in list articles (`pre-market outlook`, `movers` with T in 04:00-09:25); sector-hedged short basket of gainers, long basket of losers.
  I: list articles before 09:25 (latest-version tickers: a caveat, since lists are sometimes updated; measure with `last_updated`); pre-market return to 09:25 to sign each name (gainer or loser), since the list itself does not say.
  R: at 09:25 names on a list with a pre-market return ≥ +3% are gainers, ≤ −3% losers. Short gainers and buy losers MOO; exit 11:00 by E2 (main) or MOC. Equal weight; sector hedge. Names with their own substantive event (earnings, 8-K, first Story) are tested separately from names listed with no event.

[EV45] `intraday_movers_list_attention` — mid-session movers lists | reversal · cross-sectional · intraday (list time + 20 min to close) | PB
  T: A mid-day list of the session's biggest movers redirects attention to names that have already moved. Late arrivals extend the move briefly, then it reverses into the afternoon.
  U: universe names on list articles (`movers`, `intraday update`, `movers & shakers`) with T in 10:00-14:30 and `n_tickers` ≥ 5.
  I: the list at T; each name's return from the open to T; whether the name has its own event.
  R: at T+20, for listed names with no event of their own and |open-to-T return| ≥ 4%: enter E2 against the open-to-T move if AR(T, T+20) continued it (the chase), else no trade. Exit MOC. Sector hedge.

[EV46] `after_hours_movers_next_open` — names on the after-hours movers list | reversal · cross-sectional · overnight (after-hours to next open or 10:30) | PC
  T: After-hours lists advertise moves made on thin volume. Listed names with no substantive news mean-revert by the next open; names with real news gap further.
  U: universe names on `after-hours center` articles (T in 16:00-20:00).
  I: after-hours return at 20:00 (last after-hours bar against the official close); the name's own events after the close.
  R: no-event names with |after-hours return| ≥ 2%: if the opening gap still has the after-hours sign and is ≥ 1%, fade it MOO (using the 09:25 pre-market price as the gap estimate), exit 10:30. Event names: follow EV11.

[EV47] `editorial_ideas_pop_fade` — published trade ideas | reversal · time series · intraday (15 min to close) | PC
  T: "Idea" articles (long ideas, short ideas, trading ideas, technicals) contain no new facts but move small names for minutes as readers act. The move reverses within the day.
  U: single stocks, ranks 300-2,000.
  I: articles in `long ideas`, `short ideas`, `trading ideas`, `technicals` with `n_tickers` ≤ 2, T in session, no other event on the name that day.
  R: at T+15, if |z-move of AR(T−1, T+15)| ≥ 2, enter E2 against it. Exit MOC. Sector hedge.

[EV48] `unusual_options_articles` — reported option activity as a stand-in for option flow | flow · time series · days (entry intraday, exit 1-3 sessions) | PB
  T: We lack option data, but the newsroom reports unusual option trades (large call or put sweeps) with a timestamp. If informed traders use options first (Easley, O'Hara and Srinivas 1998; Pan and Poteshman 2006), the stock follows the reported direction over hours to days.
  U: single stocks, L1000 (names with listed options and liquid stock).
  I: articles in channel `options` with `n_tickers` = 1 at T; a fixed regex or LLM extracts: calls or puts, bought or sold, expiry (weeks out), premium or size if stated.
  R: bullish (calls bought, puts sold): long; bearish: short. Enter E2 at T+2; exit MOC of the next session. SPY hedge. Skip names with earnings within 2 sessions (those trades are volatility bets).

[EV49] `social_media_attention` — retail crowd stories | reversal · time series · intraday (to the close; variant days) | PC
  T: Stories about a stock trending on social platforms mark a retail attention peak. In heavily shorted names the crowd can force a squeeze for days; elsewhere the spike fades by the close.
  U: single stocks, all ranks; 2020-2023 only (channel `social media`, plus `penny stocks`, `small cap`).
  I: article at T; short interest ÷ float (from 2018, as known); sub-penny retail imbalance by 5-minute bucket (new feature).
  R: low short interest (< 10% of float): at T+15, if AR(T−1, T+15) ≥ +2%, short by E2, cover MOC. High short interest (≥ 20%): no short; variant long with the move to the next close. Sector hedge.

[EV50] `exclusives_scoop` — the newsroom's own scoops | momentum · time series · intraday (2 min to close) | PB
  T: For an exclusive, the article's timestamp is the first public time (no earlier wire). These are the cleanest "news at T" events we have, so the pure reaction-and-drift can be measured and traded without the late-timestamp problem.
  U: single stocks, all ranks.
  I: articles in `exclusives` or `market-moving exclusives` (2014-2023) with `n_tickers` ≤ 2 at T; minute bars.
  R: at T+2, direction = sign of AR(T−1, T+2) if |z| ≥ 1.5; enter E2; exit T+30 (main) or MOC. SPY hedge.

[EV51] `filing_recap_second_kick` — the story about a filing that is already public | momentum · time series · intraday (5 min to close) | PB
  T: An insider purchase or a 13D is public on EDGAR at acceptance, but most investors learn of it when a story is written, hours or a day later. The price moves a second time at the story.
  U: single stocks, all ranks.
  I: articles in `insider trades`, `hedge funds`, `sec` at T; a matching Form 4 (code P), 13D or stake filing for the same name accepted in the previous 3 sessions.
  R: at T+2, if a matching bullish filing exists (insider purchase, new 13D), long by E2; exit MOC. Bearish filings (large sales): short. SPY hedge. The reverse use: between the filing's acceptance and the story we are early (EV110, EV99).

[EV52] `policy_news_sector` — policy and political news mapped to sectors | lead-lag · cross-sectional · intraday (10 min to close) | PC
  T: A policy headline (a tariff, a drug-pricing proposal, a defence budget, a bank rule) moves the obvious large names in seconds and the rest of the exposed group over the next hour.
  U: sector and industry ETFs first (XLV, XBI, IBB, XLI, XLF, KRE, XLE, SMH, XHB), then stock baskets by SIC.
  I: articles in `politics`, `government`, `regulations` at T; LLM assigns affected industries and a sign, with confidence; ETF minute bars.
  R: when the model gives an industry with confidence ≥ 2 of 3 and the mapped ETF's AR(T−1, T+10) agrees in sign with |z| ≥ 2, go with the ETF by E2 and, in the stock variant, with the half of its SIC-mapped members that have moved least. Exit MOC. SPY hedge.

[EV53] `legal_news_llm` — litigation and investigations | event · time series · days (entry intraday, exit 1-3 sessions) | PC
  T: The `legal` channel is mostly noise (law-firm solicitations) around a few material items: a government investigation, an adverse or favourable ruling, a settlement. The noise hides the material items, which are therefore priced slowly.
  U: single stocks, all ranks.
  I: articles in `legal` at T; LLM classes: solicitation (drop), new investigation or subpoena, ruling for or against, settlement with amount; amount ÷ market cap.
  R: new investigation or adverse ruling: short; favourable ruling or a settlement below 1% of market cap that ends a known overhang: long. Enter E2 at T+5 with first-reaction agreement; exit next MOC. Sector hedge.

[EV54] `earn_preopen_first30_continuation` — the first half hour sets the earnings day | momentum · time series · intraday (10:00 to close) | PA
  T: After a pre-open release, the opening auction and first 30 minutes are when institutions that read the release and heard the call set their orders. They then work those orders all day, so the first half hour's direction continues to the close.
  U: single stocks, L1000.
  I: pre-open release; the opening print; bars 09:30-10:00; `ofi_tick_first30` (known at 10:00).
  R: at 10:00, r30 = AR(open, 10:00). If |r30| ≥ 1 own-σ for that window and sign(r30) = sign(`ofi_tick_first30`), enter E2 with r30; exit MOC. Sector hedge.

[EV55] `earn_gap_vs_surprise_disagreement` — the gap and the numbers disagree | momentum · time series · days (10:00 entry, exit close or 1-3 sessions) | PA
  T: When the stock gaps down on a clear beat (or up on a miss), either guidance overrode the numbers or the open overshot. Which one it is shows in the first minutes: if the gap holds through 10:00, guidance was the story and the move continues for days.
  U: single stocks, L1000.
  I: pre-open release; `eps_sue` and `revenue_sue` signs; gap; AR(open, 10:00).
  R: disagreement = sign(gap) ≠ sign(SUE composite) with |gap z| ≥ 1.5 and |SUE| in its top or bottom tercile. At 10:00: if AR(open, 10:00) has the gap's sign or is within ±0.25 σ, enter E2 with the gap; exit next MOC. If the first 30 minutes retraced more than half the gap, enter against the gap; exit MOC. Sector hedge.

[EV56] `earn_gap_underreaction_rank` — big surprise, small gap | relative value · cross-sectional · intraday (open to close) | PB
  T: Across the morning's reporters, the opening gap should line up with the surprise. Names whose gap is small for their surprise have not been fully priced by the thin pre-market; they catch up during the day.
  U: long-short among the day's pre-open reporters (need ≥ 10 names: earnings season), all ranks, sector hedge.
  I: `eps_sue`, `revenue_sue` ranks; opening gap (auction print, or the 09:25 pre-market price for a MOO decision).
  R: each morning regress gap rank on surprise rank across that day's reporters (or use a pooled slope from prior quarters). Residual = gap minus fitted. Long the most negative residual third, short the most positive; enter at 09:35 by E2 (variant MOO); exit MOC. Equal weight.

[EV57] `earn_opening_range_breakout` — earnings-day range break | momentum · time series · intraday (break to close) | PB
  T: On an earnings day opinion is split until one side is exhausted. The break of the first 30 minutes' range marks that point, and trend-following is better founded on a day with real information than on an ordinary day.
  U: single stocks, L1000.
  I: release after the previous close or pre-open; high and low of 09:30-10:00; minute bars after.
  R: from 10:00 to 14:00, the first 5-minute close above the 09:30-10:00 high (below the low) with 5-minute RVOL ≥ 1.5 triggers a long (short) by E2; stop at the range midpoint; exit MOC. One trade per name per day. Sector hedge.

[EV58] `earn_premarket_path` — where the stock opens relative to its pre-market trading | momentum · time series · intraday (open to 11:00 or close) | PB
  T: The pre-market after a release is a long price-discovery session with the conference call in the middle. An open far from the pre-market VWAP, in the direction away from the first reaction, says the call changed minds late; that late information keeps being priced after the open.
  U: single stocks, L1000 (enough pre-market trades).
  I: pre-open release at T; pre-market bars from T to 09:25: first-30-minute reaction r_first, volume-weighted average price P_vw, last price P_925.
  R: late move = P_925 ÷ P_vw − 1. If |late move| ≥ 1% and its sign opposes r_first (a reversal during the pre-market), enter MOO with the late move; exit 11:00 by E2. If the late move extends r_first, no trade (variant: fade the extension). Sector hedge.

[EV59] `earn_afterhours_path_next_day` — the after-hours path and the next session | momentum · time series · intraday (next open to close) | PA
  T: After an after-close release, the headline reaction (first 30 minutes) and the conference-call reaction (roughly 17:00-18:30) can differ. The call carries guidance and tone, read by fewer, better-informed traders; its direction is the better predictor of the next day.
  U: single stocks, L1000.
  I: after-close release at T (16:00-16:30); after-hours bars: r_head = official close to T+30; r_call = T+30 to the last after-hours trade (≥ 30 trades in that span); next open.
  R: if sign(r_call) ≠ sign(r_head) and |r_call| ≥ 1.5%, enter MOO with r_call; exit MOC. If the signs agree, enter MOO with them only when the opening gap is smaller than the after-hours move (the open gave some back for no reason); exit MOC. Sector hedge.

[EV60] `earn_afterhours_thin_extreme_fade` — extreme after-hours prints on little volume | liquidity provision · time series · overnight (after-hours to next open) | PC
  T: In the first minutes after a release, after-hours liquidity is so thin that prices overshoot the level where real size will trade. Extreme early prints on small volume are partly reversed by the next open.
  U: single stocks, all ranks with after-hours bars.
  I: after-close release at T; after-hours minute bars; extreme = the after-hours high or low within T to T+10.
  R: place a limit order to buy (sell) at a price 2 daily-σ below (above) the first post-release 1-minute VWAP, valid T+1 to T+15; filled if a later bar's low (high) trades through the limit by one tick. Exit next MOO. Size small ($5-10k per name) because after-hours depth is thin. No hedge overnight (variant: SPY).

[EV61] `earn_day1_close_to_day2` — the first days of post-earnings drift, entered at the close | momentum · cross-sectional · days (MOC day 1, exit 1-5 sessions) | PA
  T: Post-earnings drift is strongest in its first days, and the earnings-day close is the cheapest and most liquid point to join it. A reaction that held or grew through the day is more likely to continue than one that faded.
  U: long-short among the day's reporters (pre-open today, or after-close yesterday), L1000, sector-neutral.
  I: at 15:30: reaction R = AR(previous close, 15:30); intraday shape S = AR(open, 15:30) ÷ |gap| (positive if the day extended the gap).
  R: at 15:30 rank reporters by R; long the top third, short the bottom third, only names with S ≥ 0 (the day confirmed the gap). Enter MOC; exit MOC 2 sessions later. Equal weight, sector-neutral.

[EV62] `earn_intraday_release` — the rare release during the session | momentum · time series · intraday (5 min to close) | PB
  T: A release during trading hours gives no pre-market or after-hours session for price discovery; continuous trading must absorb it at once, with algorithms reacting to the headline numbers and humans to the text. The second wave continues the first.
  U: single stocks, all ranks; about 7.5% of item 2.02 8-Ks are accepted in session (about 800 a year), fewer for members.
  I: T = the earliest of: an `earnings`-channel Story on the name in session, and the item 2.02 `accepted` + 1 minute; minute bars. (The press release usually precedes the 8-K by minutes, so the Story or a volume burst may come first.)
  R: burst time B = first minute from T−30 on with 1-minute RVOL ≥ 10 and |1-minute return| ≥ 3 own-σ (the market's own timestamp). At max(B, T) + 5, direction = sign of AR(B−1, B+5); enter E2 if |z| ≥ 2; exit MOC. Sector hedge.

[EV63] `earn_preannouncement_8k` — results disclosed early | momentum · time series · days (entry intraday or open, exit 1-5 sessions) | PB
  T: An item 2.02 8-K well before the firm's usual release date is a pre-announcement. Firms pre-announce mostly bad news; the surprise is in the timing itself, and analysts cut estimates over the following days.
  U: single stocks, all ranks.
  I: item 2.02 8-K at T; the firm's expected release date = same quarter last year + 364 days (past releases only); early if T is ≥ 10 sessions before it and ≥ 20 sessions after the previous release.
  R: at T+10 (or 09:45 for overnight filings), direction = sign of AR since T−1 (or the gap); require |z| ≥ 1.5; enter E2; exit MOC 3 sessions later. Sector hedge.

[EV64] `earn_peer_transfer_open` — early reporters move peers that have not reported | lead-lag · cross-sectional · intraday (open or 10:00 to close) | PA
  T: A reporter's surprise is information about its industry. Peers that report later should move at the same time, but their reaction is partial at the open and continues through the day as analysts connect the two.
  U: baskets of non-reporting peers (same 4-digit SIC or top-5 by 10-K text similarity or competitor graph), L1000, hedged with the sector ETF.
  I: reporter's reaction by 10:00: AR(previous close, 10:00), |z| ≥ 3; peers with no release in the last 20 sessions and none expected in the next 2 (expected dates built from past releases only).
  R: at 10:00, for each strong reporter, peer signal = reporter's z × link weight, summed over reporters. Peers whose own AR(previous close, 10:00) is less than a third of the signal-implied move (pooled slope from prior quarters) are entered with the signal by E2; exit MOC. Sector hedge.

[EV65] `earn_peer_reversal_at_own_release` — peers over-react to others' earnings and correct at their own | reversal · time series · overnight (MOC before own release to next open or close) | PB
  T: Investors over-read early reporters' news for later reporters. The late reporter's price move during peers' announcements is partly reversed when it reports itself.
  U: single stocks, L1000, late reporters in an industry.
  I: peer-driven move PM = the stock's cumulative AR over the sessions on which its top-5 peers reported this season (daily data, known the day before); the stock's own expected release (see EV76 for building a point-in-time schedule).
  R: on the session before the stock's own release (after-close reporters: the release day itself), at 15:30 rank scheduled reporters by PM; short the top quintile and buy the bottom quintile MOC; exit at the next MOC (after the reaction). Sector hedge, small size (earnings gap risk, many names).

[EV66] `earn_supply_chain_transfer` — a customer's or supplier's earnings day | lead-lag · cross-sectional · days (10:00 entry, exit close to 3 sessions) | PB
  T: A customer's surprise is news about its suppliers' demand, yet supplier prices respond with a lag because the link is not obvious to most holders.
  U: suppliers (and customers) of the day's reporters from the filing-based supply-chain and major-customer graphs; all ranks; sector hedge.
  I: reporter's reaction at 10:00 (as EV64); links known the month before, weight = the customer's share of the supplier's sales where stated.
  R: at 10:00, for reporters with |z| ≥ 2: linked names with a sales share ≥ 10% (or top-3 link rank) that have moved less than a third of reporter's z × share are entered with the reporter's sign by E2; exit next MOC. Sector hedge.

[EV67] `earn_bellwether_sector_etf` — a bellwether's report and its sector ETF | lead-lag · time series · intraday (open or 10:00 to close) | PB
  T: When a top-weight name in a sector reports, the sector ETF moves mechanically by the name's weight, but the read-through to the other members is priced more slowly. The ETF excluding the reporter continues in the reporter's direction.
  U: the 16 sector and industry ETFs with intraday data, against SPY; reporters = the 5 largest universe members mapped to each ETF by market cap (no holdings data: mapping by SIC and return correlation).
  I: bellwether's reaction z at 10:00 (pre-open or prior after-close release); ETF AR(previous close, 10:00).
  R: at 10:00, if a bellwether's |z| ≥ 3, expected direct effect on the ETF = weight proxy × move. If the ETF's excess over SPY is no more than the direct effect (no read-through priced), enter the ETF against SPY in the reporter's direction by E2; exit MOC.

[EV68] `earn_busy_day_inattention` — releases on crowded days | momentum · cross-sectional · days (10:00 or MOC entry, exit 1-5 sessions) | PB
  T: On mornings with a hundred releases, analysts and investors cannot read them all. The reaction to each is more muted and the drift afterwards larger, especially for smaller names competing with large ones.
  U: the day's reporters, all ranks; long-short by reaction, sector-neutral.
  I: N = the number of universe releases public between the previous 16:00 and 09:25 (known at the open); each name's reaction at 10:00.
  R: on days with N in the top quartile of the trailing year, at 10:00 rank reporters outside the day's 20 largest by AR(previous close, 10:00); long the top third, short the bottom third by E2; exit next MOC. On quiet days (bottom quartile N) run the same rule as the control.

[EV69] `earn_friday_inattention` — Friday and pre-holiday releases | momentum · time series · days (Friday MOC or Monday MOO entry, exit 1-5 sessions) | PC
  T: Releases on Fridays (and before holidays, and after the close on Fridays above all) meet less attention; the reaction is delayed to the next week.
  U: single stocks, all ranks.
  I: release pre-open Friday (reaction at 15:30) or after Friday's close (Monday's gap).
  R: Friday pre-open reporters: at 15:30 enter MOC with AR(previous close, 15:30) if |z| ≥ 1.5; exit Tuesday MOC. Friday after-close reporters: enter Monday MOO with the gap; exit Monday MOC. Sector hedge. Control: the same rule Tuesday-Thursday.

[EV70] `earn_unusual_release_time` — a firm changes when it reports | event · time series · days (entry at first tradeable point, exit 1-3 sessions) | PB
  T: Firms keep a habitual release slot. A switch (from pre-open to after-close, to a Friday, or to a later date than usual) more often accompanies bad news, and a release at an unaccustomed time catches fewer watchers.
  U: single stocks, all ranks; from 2015 (reliable times) with ≥ 6 past releases.
  I: the firm's modal slot (pre-open or after-close) and usual day lag from its past releases; the current release's slot and date, known at T.
  R: if the slot differs from a ≥ 80% habit, or the date is ≥ 5 sessions later than last year's + 364 days: at the first 10:00 after T, enter E2 with the reaction if it is negative (z ≤ −1); exit next MOC. Positive reactions: no trade (variant: half size). Sector hedge. Lateness alone is tradeable before the release: once t

[EV71] `earn_beat_but_down_cross_check` — consensus beat, revenue miss, and other mixed signals | relative value · cross-sectional · intraday (open or 10:00 to close, next close) | PB
  T: Headline readers trade the EPS beat; the revenue line and guidance drive the lasting move. When EPS and revenue surprises disagree, the first print follows EPS and the day follows revenue.
  U: the day's reporters with both surprises available, L1000.
  I: `eps_sue`, `revenue_sue` (and consensus versions under decision 2); the gap.
  R: mixed = EPS surprise in the top tercile and revenue surprise in the bottom tercile, or the reverse. At 09:35 by E2, trade in the direction of the revenue surprise when the gap followed EPS (sign(gap) = sign(EPS surprise)); exit MOC. Sector hedge.

[EV72] `earn_retail_flow_first30` — who is buying the earnings gap | flow · cross-sectional · days (10:00 entry, exit close or 1-3 sessions) | PB
  T: After an earnings gap, retail traders tend to trade against it (buying dips, selling pops) while institutions trade with it. A gap that retail fades heavily in the first half hour has more drift left; a gap retail chases is closer to done.
  U: the day's reporters, L1000.
  I: sub-penny retail buy and sell volume 09:30-10:00 (a new same-day cut of the existing retail feature, analogous to `ofi_tick_first30`), known at 10:00; the gap.
  R: contrarian intensity = −sign(gap) × retail imbalance over 09:30-10:00. At 10:00, among reporters with |gap z| ≥ 1.5, enter with the gap the top half by contrarian intensity (E2); exit next MOC. The bottom half (retail chasing) is the comparison; variant fades it.

[EV73] `earn_guidance_llm_release` — a model reads the press release for guidance | event · time series · intraday (open or T+5 to close, next close) | PA
  T: The numbers are machine-readable within milliseconds; the guidance paragraph is not standardised, and the move it deserves arrives more slowly. A model that compares the new guidance range with the previous one scores what the headline bots miss.
  U: single stocks; needs the release text (EX-99 sections exist for the old top 1,000 now; the whole universe after the text extension).
  I: EX-99 text, public at `accepted` + 1 minute (often later than the wire: a caveat; see open questions); the firm's previous release text (for the prior range), known a quarter earlier.
  R: ask the model: is forward guidance given; for which period and metric; the range; and, shown the previous release's guidance passage, is it raised, lowered, narrowed or unchanged, by how much relative to the midpoint. Raised ≥ 2%: long; lowered ≥ 2%: short. Enter MOO for overnight releases (10:00 by E2 as a variant), e

[EV74] `periodic_filing_intraday_text_change` — the 10-Q or 10-K lands during the session | event · time series · days (entry at T+5 or next open, exit 3-10 sessions) | PB
  T: The periodic report arrives after the earnings release and is assumed to hold nothing new, so few read it promptly. When its text changed a lot from the previous one (new risks, new legal language), the news is priced over days.
  U: single stocks; text coverage: ranks 1-1,000 now, the rest after the extension.
  I: 10-Q or 10-K at T (20-24% are accepted in session); `cos_prev` for MD&A and risk factors, `d_headings`, `lm_negative` change: computable within minutes of acceptance.
  R: change score = 1 − `cos_prev` (risk factors and MD&A averaged), ranked against the firm's own history. Top decile of change plus a rise in negative-word share: short by E2 at T+5 (MOO next day if after the close); cover MOC 5 sessions later. Sector hedge. Bottom decile (no change): no trade.

[EV75] `earn_results_without_release` — results that arrive only in the 10-Q or 10-K | momentum · time series · days (entry T+15 or next open, exit 1-5 sessions) | PB
  T: Some smaller firms issue no earnings press release: the first sight of the quarter is the periodic report itself. With no headline and no call, the numbers are priced slowly.
  U: single stocks, mostly S1000.
  I: a 10-Q or 10-K at T with no item 2.02 8-K and no `earnings`-channel Story for that quarter in the previous 30 sessions; XBRL first-reported EPS and revenue from that filing (available once the filing is parsed: assume T+15); SUE against the year-ago quarter.
  R: at T+15 (in session) or the next MOO: long if `eps_sue` and `revenue_sue` are both in the top tercile of the firm's history, short if both in the bottom. Exit MOC 3 sessions later. Sector hedge.

[EV76] `earn_announcement_premium_window` — holding scheduled reporters through the release | calendar · cross-sectional · overnight (MOC before release to next MOC) | PB
  T: Stocks earn a premium around scheduled earnings releases (attention-driven buying and compensation for announcement risk). Most of it accrues from the close before to the close after.
  U: a long basket of names expected to report after today's close or before tomorrow's open, hedged with SPY or sector ETFs; L1000.
  I: a point-in-time schedule. Our calendar has no announcement history, so build it two ways: (a) last year's same-quarter date + 364 days, snapped to the same weekday; (b) from news: an LLM or regex reads `earnings`- and `previews`-channel articles and item 7.01 
  R: at 15:30 buy MOC every name scheduled (by b, else a) to release before the next open; sell at the next MOC. Equal weight, beta-hedged. Weight up names with high historical announcement volume (the premium's known correlate).

[EV77] `earn_late_reporter_positioning` — positioning in late reporters from peers' reactions | lead-lag · cross-sectional · overnight (MOC before release to next MOC) | PB
  T: By the time a late reporter announces, most of its industry has reported. If the market under-reads those peers (EV64), the late reporter's own surprise is predictable from the peers' average reaction, and a position taken before the release earns it.
  U: late reporters with ≥ 3 linked peers already reported this season; L1000; long-short, sector hedge.
  I: peers' announcement-day reactions (previous-close-to-close AR on their release days, daily data known by the day before); the schedule from EV76.
  R: at 15:30 on the session before the release, signal = link-weighted mean of peers' reaction z minus the stock's own AR over the same days (what it has already priced). Long the top third, short the bottom third of scheduled names, MOC; exit next MOC. Equal weight, sector hedge.

[EV78] `earn_day_close_momentum` — the earnings day's last half hour and the night after | momentum · time series · overnight (15:30 to close and next open) | PB
  T: Funds that must act on the day (risk limits, mandates to hold or drop on results) finish in the closing auction; overnight, international and retail investors react. The direction of the day up to 15:30 continues into the close and the next open.
  U: the day's reporters, L1000.
  I: AR(previous close, 15:30); AR(13:00, 15:30); `ofi_tick_1500_1530`.
  R: at 15:30, if AR(13:00, 15:30) and AR(previous close, 15:30) share a sign with |day z| ≥ 2, enter by E2 at 15:30 with the move; exit half MOC and half next MOO. Sector hedge.

[EV79] `earn_sympathy_fade` — weak-link peers that moved too much | reversal · cross-sectional · intraday (open or 10:00 to close) | PC
  T: When a reporter moves a lot, its whole group gaps in sympathy, including names with little real link. For those, the sympathy move is a liquidity event and it reverses.
  U: names in the reporter's 2-digit SIC or sector ETF but outside its top-10 links on every graph (competitor, text similarity, supply chain, co-mention, return correlation); L1000.
  I: reporter's |z| ≥ 4 by the open; the candidate's own gap with no event of its own.
  R: at 09:35, candidates whose gap z ≥ 1.5 in the reporter's direction and whose trailing 250-day correlation of residual returns with the reporter is below the sector median: enter E2 against the gap; exit MOC. Hedge with the sector ETF (so the trade is the name against its sector).

[EV80] `earn_pt_echo_contrarian` — the analyst notes after the release | reversal · time series · days (entry at T+5 or open, exit 1-5 sessions) | PB
  T: The day after a release brings a flood of target changes that mostly restate the price move. The informative ones go against it: an upgrade or target raise after a gap down, a downgrade after a gap up. Those mark an overreaction called by someone who just spoke to management.
  U: single stocks, L1000 (analyst coverage).
  I: parsed analyst items within 24 hours after a release; `action` and `pt_dir`; the earnings reaction so far.
  R: if the earnings reaction z ≤ −2 and an upgrade (action +1) appears, or ≥ 2 brokers raise targets: long by E2 at T+5 (09:35 if pre-open); exit MOC 3 sessions later. Mirror for downgrades after z ≥ +2. Sector hedge.

[EV81] `silent_8k_drift` — an 8-K nobody wrote about | momentum · time series · intraday (15 min to close, next close) | PA
  T: Thousands of non-earnings 8-Ks reach EDGAR in session with no press release and no story. Machines parse the item numbers; the content needs a reader. Those that move the price at all keep moving as more holders find them.
  U: single stocks, all ranks.
  I: non-2.02 8-K at T in session (about 13% of 8-Ks); silence check to T+15; minute bars.
  R: at T+15, if silent and |z-move of AR(T−1, T+15)| ≥ 2 with RVOL(T, T+15) ≥ 2, enter E2 with the move; exit MOC. Sector hedge.

[EV82] `llm_8k_read` — a model reads the 8-K at acceptance | event · time series · intraday (2 min to close, next close) | PA
  T: Item numbers say what kind of event occurred, not whether it is good or bad. A model reading the item text and the attached release can sign and size it within a minute of acceptance, before the human readers.
  U: single stocks; text on disk for the old top 1,000 in 2012-2021 (about 24k in-session and 77k overnight non-earnings 8-Ks); the rest needs fetching.
  I: 8-K item text and EX-99 at T.
  R: ask the model: direction for the equity (−2…+2), materiality (0-3), whether the event was already disclosed (and when), and a one-word class. If |direction| = 2, materiality ≥ 2 and "not already disclosed": enter E2 at T+2; exit MOC (next MOO for overnight filings entered MOO → exit MOC). Sector hedge. Sub-test: only w

[EV83] `8k_502_departure` — officer and director changes | event · time series · days (entry T+5 or open, exit 1-5 sessions) | PB
  T: Item 5.02 covers routine board refreshes and abrupt executive exits alike. An abrupt CFO or CEO departure, filed alone and without a successor, is bad news that is easy to miss among 4,800 such filings a year.
  U: single stocks, all ranks.
  I: 8-K with item 5.02 at T; co-items; lag between `report` and `filed`; LLM class (role; resignation, termination or retirement; effective date; successor; any stated disagreement).
  R: without LLM: 5.02 as the only substantive item (9.01 allowed), in session or overnight, first reaction AR(T−1, T+5) or the gap ≤ −1 z → short by E2 (MOO if overnight); cover MOC 3 sessions later. With LLM: the abrupt CEO or CFO class regardless of first reaction. Sector hedge.

[EV84] `8k_401_402_audit_trouble` — auditor changes and non-reliance on past financials | momentum · time series · days (entry T+5 or open, exit 3-10 sessions) | PB
  T: A restatement notice (item 4.02) or an auditor's resignation (4.01) attacks trust in every reported number. Institutions with mandate limits sell over days, and more bad news usually follows.
  U: single stocks, all ranks; borrowable.
  I: 8-K with item 4.02 (about 23 a year on members) or 4.01 (about 60) at T.
  R: 4.02: short by E2 at T+5 (MOO if overnight) unless the first reaction is positive; cover MOC 5 sessions later. 4.01: short only if the first reaction z ≤ −1 or the LLM class is "auditor resigned or declined to stand" (dismissals after a tender are routine). Sector hedge.

[EV85] `8k_101_material_agreement` — material agreements at small firms | momentum · time series · days (entry T+15 or open, exit 1-3 sessions) | PB
  T: A material definitive agreement (a supply deal, a licence, a credit facility, a merger) is filed as item 1.01. For a small firm a commercial agreement with a large counterparty is good news that arrives without a headline.
  U: single stocks, ranks 500-2,000.
  I: 8-K with item 1.01 at T, without 2.03 (pure debt deals) and without merger forms the same day; silence check; LLM class (commercial, licence, financing, M&A, settlement) and counterparty.
  R: without LLM: silent 1.01 with AR(T−1, T+15) ≥ +1 z and RVOL ≥ 2 → long by E2; exit next MOC. With LLM: commercial or licence class with a named counterparty at least 10 times larger → long at T+2. Sector hedge.

[EV86] `8k_205_206_restructuring_impairment` — exit costs and impairments | event · time series · days (entry T+10 or open, exit 1-5 sessions) | PC
  T: Restructuring charges (2.05) and impairments (2.06) confirm that a business is worth less than carried, yet "kitchen-sink" charges at already-depressed firms are often read as a turning point. The sign depends on prior performance.
  U: single stocks, all ranks.
  I: 8-K with 2.05 or 2.06 at T, not co-filed with 2.02; trailing 6-month sector-adjusted return (daily).
  R: prior return above −10%: short by E2 at T+10 if the first reaction is ≤ 0; prior return below −30%: long if the first reaction is ≥ 0. Exit MOC 3 sessions later. Sector hedge.

[EV87] `8k_301_delisting_notice` — listing-standard notices | momentum · time series · days (entry T+10 or open, exit 1-5 sessions) | PC
  T: A notice of failure to meet a listing standard (3.01) is a distress flag; funds that require a listing in good standing sell. A voluntary transfer between exchanges under the same item is neutral.
  U: single stocks, mostly S1000 (price ≥ $5 at universe entry, so cases are few).
  I: 8-K with 3.01 at T; LLM or keyword class: deficiency notice against voluntary transfer; price and trend.
  R: deficiency notices with a first reaction ≤ 0: short by E2 at T+10 (MOO if overnight); cover MOC 5 sessions later. Sector hedge. Borrow check.

[EV88] `8k_102_termination` — a material agreement ends | event · time series · days (entry T+10 or open, exit 1-3 sessions) | PC
  T: Termination of a material agreement (1.02) can be a lost customer or licence, a failed merger, or a refinanced loan. Lost commercial agreements and failed deals are negative surprises with little coverage.
  U: single stocks, all ranks.
  I: 8-K with 1.02 at T, without a new 1.01 and 2.03 the same day (that pattern is a refinancing); first reaction.
  R: 1.02 without a same-day 1.01: enter E2 at T+10 with the first reaction if |z| ≥ 1.5; exit next MOC. Sector hedge. For terminated mergers where our name was the target (prior `merger_proxy` or `tender_offer_response`): no fade; where it was the acquirer: long (relief), exit MOC 3 sessions later.

[EV89] `8k_302_unregistered_sale` — private placements | event · time series · days (entry T+10 or open, exit 3-10 sessions) | PC
  T: An unregistered sale of equity (3.02) is a PIPE or a share-based payment. Discounted PIPEs to hedge funds at weak firms are followed by selling as buyers hedge or resell; strategic placements at a premium are endorsements.
  U: single stocks, ranks 500-2,000.
  I: 8-K with 3.02 at T; co-item 1.01; LLM read: buyer type, price against market, registration rights, warrants.
  R: without LLM: 3.02 + 1.01 with a first reaction ≤ −1 z → short by E2; cover MOC 5 sessions later. With LLM: discounted placements with warrants → short; premium placements to a strategic buyer → long. Sector hedge.

[EV90] `8k_701_regfd_midquarter` — Regulation FD disclosures in session | momentum · time series · intraday (15 min to close, next close) | PB
  T: Item 7.01 is where firms post investor presentations, monthly operating data and unscheduled updates. Most are empty; a few carry updated outlooks ahead of a conference. They are filed to satisfy the rule, not to be noticed.
  U: single stocks, all ranks.
  I: 8-K with 7.01 (not with 2.02) at T in session, about 5,800 a year in all; minute bars; variant LLM read: "does this contain new quantitative information about current-period performance or outlook?".
  R: at T+15, if |z-move of AR(T−1, T+15)| ≥ 2 with RVOL ≥ 2 and the filing is silent, enter E2 with the move; exit MOC. LLM variant: enter at T+2 on "new outlook" filings in the model's direction. Sector hedge.

[EV91] `8k_delayed_disclosure` — events reported late | event · time series · days (entry T+10 or open, exit 1-5 sessions) | PB
  T: The 8-K deadline is four business days. Firms that take all of them, or more, are not eager to tell; the content is on average worse, and the market has had no hint.
  U: single stocks, all ranks.
  I: event-item 8-Ks (1.01, 1.02, 2.05, 2.06, 4.01, 4.02, 5.02) with `filed` − `report` ≥ 4 business days (20-28% of them); the firm's own usual lag for that item, from its past filings.
  R: lag surprise = this filing's lag minus the firm's median lag for the item, in business days. If ≥ 2 and the first reaction (to T+10 or the gap) is ≤ 0, short by E2; cover MOC 3 sessions later. Sector hedge.

[EV92] `friday_evening_filings` — filings slipped in after Friday's close | momentum · time series · days (Monday MOO entry, exit close to 3 sessions) | PB
  T: Bad news is disproportionately filed late on Fridays and before holidays, when attention is lowest. Monday's open reflects part of it; the rest comes as holders return.
  U: single stocks, all ranks.
  I: non-2.02 8-Ks, NT forms, 10-K/As and 13D/As accepted from Friday 16:00 to 22:00 (or on the eve of a holiday); Monday's 09:25 pre-market price for the gap.
  R: if the gap estimate at 09:25 is ≤ −0.5 z, short MOO; cover Monday MOC. If there is no pre-market trade (nobody has reacted), short MOO only for the item classes of EV83, EV84, EV87, EV91. Sector hedge.

[EV93] `late_evening_acceptance` — the 17:30-22:00 slot on any day | momentum · time series · intraday (next open to close) | PC
  T: EDGAR accepts filings until 22:00, but those after 17:30 carry the next day's filing date and reach fewer readers that evening. Events in this slot show a smaller overnight reaction and a larger one after the open.
  U: single stocks, all ranks.
  I: non-2.02 8-Ks accepted 17:30-22:00 against 16:00-17:30 (the control); the gap; pre-market volume after T (EV12's participation).
  R: at 09:45 the next session, for late-slot filings with |AR(previous close, 09:45)| ≥ 1.5 z, enter E2 with the move; exit MOC. Sector hedge. Same rule for the early-evening control.

[EV94] `pre_filing_drift_sign` — the minutes before the filing tell its sign | momentum · time series · intraday (T+2 to close) | PB
  T: People who know an event (counterparties, advisers, employees, or simply readers of an earlier wire release) trade before the 8-K is accepted. The abnormal move and signed flow in the hour before T is a cheap, text-free estimate of the filing's direction; public readers then continue it.
  U: single stocks, L1000.
  I: in-session event-item 8-K at T; AR(T−60, T−1); tick-rule imbalance over the same hour (new per-5-minute feature), both known before T.
  R: at T+2, if |z-move of AR(T−60, T−1)| ≥ 1.5 and the order-flow imbalance has the same sign, enter E2 in that direction; exit MOC. Sector hedge.

[EV95] `filing_burst` — several filings from one company within hours | momentum · time series · overnight (entry at the 2nd or 3rd filing, exit close or next close) | PC
  T: A burst of different forms from one filer (an 8-K, then an S-3 or 424B, a 13D/A from a holder, a Form 4) means a transaction is under way. The first filing moves the price; the later ones complete the picture and extend the move.
  U: single stocks, all ranks.
  I: all filings by or about the security's CIK, by `accepted`; exclude routine batches (several Form 4s on a grant date, 424B2 note programmes, proxies).
  R: trigger when ≥ 3 filings of ≥ 2 distinct non-routine form families are accepted within 6 hours (count filings by accession, not rows). At the trigger + 2 minutes, direction = sign of AR(first filing − 1 minute, now); require |z| ≥ 1.5; enter E2; exit next MOC. Sector hedge.

[EV96] `shelf_effect_overhang` — a shelf goes effective | event · time series · days (entry T+10 or next open, exit 5-20 sessions or at the offering) | PC
  T: A new shelf registration (S-3) or the SEC's notice of effectiveness (EFFECT) means the firm can sell stock at any moment. For firms that need cash, an offering usually follows within weeks; the price is capped until then and drops when it comes.
  U: single stocks, ranks 500-2,000, with negative free cash flow or a recent run-up (≥ 30% in 60 sessions).
  I: `shelf_registration` or form EFFECT at T; cash-burn and run-up from data known the session before.
  R: if the firm burns cash (trailing operating cash flow negative) and has run up, short by E2 at T+10 (MOO if overnight); cover at the first of: an `offering` filing + 1 session (then consider EV31), or MOC 15 sessions later. Sector hedge.

[EV97] `prospectus_in_session` — a prospectus supplement accepted during trading | flow · time series · days (entry T+15, exit 3-10 sessions) | PB
  T: A 424B5 in session with no price drop and no story is usually an at-the-market programme or a small registered direct: the company will be selling into the tape. That is a persistent seller for days.
  U: single stocks, all ranks; exclude `note_program` rows and firms with ≥ 12 such filings a year (banks, utilities with dividend plans).
  I: `offering` row (424B5, 424B2 non-programme, 424B3) at T in session; first reaction; silence.
  R: if |AR(T−1, T+15)| < 1 z (no shock: not an overnight-style deal) → short by E2 at T+15; cover MOC 5 sessions later; tactic variant: short only on intraday strength (name up ≥ 1.5 z from the open at any 5-minute mark over the next 5 sessions), cover MOC each day. If AR ≤ −2 z → EV32. Sector hedge.

[EV98] `resale_424b7_secondary` — selling holders' offerings | reversal · time series · intraday (open to close; variant days) | PB
  T: A secondary by existing holders (private-equity sponsors, founders) adds no cash to the firm; the stock gaps down on supply and on the signal that insiders are selling. Supply effects recover; the signal does not. Sponsor sell-downs come in series, so the first predicts more.
  U: single stocks, L1000.
  I: `resale_offering` (424B7) accepted overnight; the gap.
  R: gap ≤ −2%: long MOO, exit MOC (supply rebound, as EV31). Second and later 424B7s within 12 months by the same issuer: same trade, compared with the first. Sector hedge.

[EV99] `stake_13d_new` — a new activist stake | momentum · time series · days (entry T+2 or next open, exit 1-10 sessions) | PA
  T: A first 13D reveals that someone bought more than 5% intending to influence the company. The announcement jump is followed by drift for weeks as the campaign is assessed, and the filer may still be buying.
  U: single stocks (the subject company), all ranks.
  I: `stakes_filings` rows with `schedule` = 13D, not an amendment, at T (`accepted` + 1 minute; most arrive after 16:00); `percent`; intent flags; the filer's history of past 13Ds (count and the subjects' past 20-session returns, known before T; never `known_activ
  R: in session: enter long by E2 at T+2; overnight: long MOO. Exit MOC 5 sessions later. Sector hedge. Skip filers that are the company's own insiders or parents (10% owners with Form 4 history on the name).

[EV100] `stake_13d_switch_and_demands` — a holder turns active, or escalates | momentum · time series · days (entry T+2 or next open, exit 1-10 sessions) | PB
  T: A passive holder switching from 13G to 13D, or a 13D/A that adds a demand (board seats, a sale, a strategic review), is the start or escalation of a campaign. Amendments are numerous and mostly routine, so the meaningful ones are under-noticed.
  U: single stocks, all ranks.
  I: `switch` = `G_to_D` at T; 13D/A rows whose intent flags include one that was not set on the holder's previous filing for this company (flags from Item 4 text, public at T).
  R: long by E2 at T+2 (MOO if overnight); exit MOC 5 sessions later. Sector hedge. For `flag_sale` or `flag_strategic` newly set: hold 10 sessions.

[EV101] `stake_exit_below5` — a large holder leaves | event · time series · days (entry T+2 or next open, exit 1-5 sessions) | PC
  T: A 13D/A or 13G/A reporting a fall below 5% says an activist or a long-time blockholder has sold out. The sale is done, but the signal (the informed holder sees no more upside) and the loss of a catalyst weigh for days.
  U: single stocks, all ranks.
  I: `below5` true on a 13D/A at T (13G/A exits are mostly index and quant funds: the control).
  R: short by E2 at T+2 (MOO if overnight); cover MOC 3 sessions later. Sector hedge. Skip if the name is up more than 30% since the holder's first 13D and a merger is pending (exit by sale of the company).

[EV102] `nt_late_filing` — notices of late periodic reports | momentum · time series · days (entry T+5 or next open, exit 3-10 sessions) | PB
  T: An NT 10-K or NT 10-Q admits the report will be late, often for accounting reasons. It is a small form with no press release, filed at the deadline, usually after the close. The market reacts, but slowly, and worse news often follows.
  U: single stocks, all ranks; about 65 events a year on members.
  I: `late_filing` row at T; first-ever NT for the firm against repeat filers; NT cover text on disk for about 550 (LLM: is the stated reason accounting-related?).
  R: short by E2 at T+5 in session, or MOO if overnight; cover MOC 5 sessions later. Sector hedge. Borrow check.

[EV103] `periodic_amendment` — amended 10-Ks and 10-Qs | event · time series · days (entry T+10 or next open, exit 3-10 sessions) | PC
  T: A 10-K/A or 10-Q/A can be a routine Part III addition or a correction of the financial statements. Corrections that are not preceded by an item 4.02 are quiet restatements, priced slowly.
  U: single stocks, all ranks.
  I: `periodic_amendment` at T; exclude 10-K/As filed 90-130 days after fiscal year-end (Part III proxies); LLM or keyword read of the explanatory note where text exists.
  R: non-Part-III amendments with first reaction ≤ 0: short by E2 at T+10 (MOO if overnight); cover MOC 5 sessions later. Sector hedge.

[EV104] `self_tender` — issuer tender offers | event · time series · days (entry T+2 or next open, exit 1-10 sessions) | PC
  T: A company offering to buy back its own shares at a premium (SC TO-I) signals undervaluation more credibly than an open-market programme, and sets a floor near the tender price for the offer period.
  U: single stocks, all ranks; about 90 a year across mapped securities, fewer on members.
  I: `tender_offer_issuer` (first SC TO-I, not amendments) at T; LLM or regex for the price or range and size where text is available; otherwise the first reaction.
  R: long by E2 at T+2 (MOO if overnight) when the price after entry would be below the tender price (or the low end of a Dutch-auction range); exit MOC 5 sessions later. Sector hedge. Without terms: long if the first reaction is ≥ +1 z.

[EV105] `merger_announce_spread_settle` — the target's first hours after a deal | relative value · time series · days (entry T+30 or open + 30 min, exit 3-10 sessions) | PC
  T: On a deal announcement the target jumps toward the offer price, but the first prints are set by index and quant holders selling to arbitrageurs who have not yet sized the risk. The spread to the deal price is widest early and narrows over the first days for deals that are plainly friendly and cash.
  U: targets among universe members; `merger_terms` rows (2012-2021, old top 1,000: *short history, small sample*), extended by LLM reads of `m&a` Stories for the offer price.
  I: cash price per share at T; stock price 30 minutes after the first regular-session trading following T.
  R: spread = cash price ÷ price − 1. For all-cash deals with spread between 2% and 8% at that time: long by E2; exit MOC 5 sessions later. No hedge (deal risk is idiosyncratic); variant SPY hedge. Stock deals: long target, short acquirer at the exchange ratio (pairs), same clock.

[EV106] `proxy_fight_filing` — a contest becomes public | momentum · time series · days (entry T+2 or next open, exit 1-10 sessions) | PC
  T: The first contested-proxy filing (a dissident's preliminary proxy or soliciting material) makes a fight official. Targets of contests earn positive returns through the campaign; the first filing is the start of the clock.
  U: single stocks (subject companies), all ranks.
  I: first `proxy_fight` row for a subject in 12 months at T, `side` = dissident's filing about our company.
  R: long by E2 at T+2 (MOO if overnight); exit MOC 5 sessions later. Sector hedge.

[EV107] `sp500_add_after_hours_path` — index additions, from the 17:15 announcement to the next close | reversal · time series · intraday (next open to 11:00; then days) | PC
  T: S&P announces additions at about 17:15. The after-hours jump is made by fast traders front-running index funds that will buy days later at the effective close. The jump overshoots in thin trading, gives some back the next morning, then drifts up into the effective date.
  U: added names (about 20 a year with a citation date).
  I: `announced` date (public after the close, about 17:15, so tradeable in the after-hours session of that date and from the next open); after-hours bars from 17:15; the next open.
  R: if the opening gap is ≥ +3%: short MOO, cover 11:00 by E2 (the morning give-back). Then long from 11:00 to the MOC of the session before `effective` (the drift), for additions with ≥ 3 sessions of lead. Hedge with SPY.

[EV108] `8k_item_panel` — every other 8-K item, one rule | momentum · time series · intraday (15 min to close, next close) | PB
  T: The remaining items (2.01 completed acquisitions, 2.03 new debt, 2.04 triggering events, 3.03 holders' rights, 5.01 change in control, 5.03 bylaw changes, 5.07 vote results, 8.01 other events) differ in content but share a structure: exact time, little coverage. A uniform rule across them shows where reactions are incomplete, without our guessing in advance.
  U: single stocks, all ranks.
  I: in-session 8-Ks by item at T; overnight ones from the next open.
  R: the EV81 rule, run per item: at T+15, |z| ≥ 2 and RVOL ≥ 2 → enter with the move; exit MOC and, as a variant, next MOC. Report per item: count, continuation, and silent against covered. Overnight filings: 09:45 entry with the move since the previous close.

[EV109] `form_144_notice` — notices of proposed insider sales (2023 only) | flow · time series · days (entry T+2 or next open, exit 1-5 sessions) | PC
  T: Form 144 announces an intended sale before the Form 4 reports it. From 2023 it is filed electronically, so the notice has an exact time. A large notice warns of selling to come over the next sessions.
  U: single stocks, all ranks; 2023 only (about 21,000 rows): *one year of history*.
  I: `form_144` rows at T; proposed sale size is not in our table (needs parsing the form) → size by count of notices in 5 sessions as a proxy.
  R: ≥ 3 notices on a name within 5 sessions, or one notice parsed at ≥ 0.1% of shares outstanding: short by E2 at T+2; cover MOC 3 sessions later. Sector hedge.

[EV110] `form4_buy_in_session` — an insider purchase filed during trading | momentum · time series · days (entry T+1, exit close to 5 sessions) | PA
  T: Insider purchases predict returns for months. Fast traders react to the filing within seconds, but the bulk of the abnormal return accrues over the following days as slower investors and screens pick it up. At our size, entering a minute or two late still catches most of it.
  U: single stocks, all ranks (purchases are concentrated in smaller names).
  I: purchase filing at T in session; filing value ÷ market cap; role flags; the name's price path since `trans_date`.
  R: enter long by E2 at T+1; exit MOC 3 sessions later. Sector hedge. Size by value tier ($50-250k, $250k-1M, above $1M).

[EV111] `form4_buy_next_open` — purchases filed after the close | momentum · time series · days (next MOO, exit close to 5 sessions) | PA
  T: Three quarters of Form 4s arrive after 16:00, when few can trade. The opening auction next morning is the first liquid chance; the gap takes part of the effect and the day takes more.
  U: single stocks, all ranks.
  I: purchase filings accepted from 16:00 to 09:25; the gap estimate at 09:25.
  R: long MOO; exit MOC 3 sessions later. Sector hedge. Skip if the gap estimate exceeds +3% (already chased; test separately).

[EV112] `form4_cluster_buy` — the second and third insider | momentum · time series · days (entry T+1 or next MOO, exit 3-10 sessions) | PA
  T: Several insiders buying within days is a stronger signal than one, and the cluster becomes visible at a precise moment: when the second or third filing is accepted.
  U: single stocks, all ranks.
  I: purchase filings by distinct `owner_cik` on one issuer; the trigger is the filing that makes it ≥ 2 (main) or ≥ 3 distinct buyers within 10 sessions.
  R: at the trigger filing's T+1 (in session) or the next MOO: long; exit MOC 5 sessions later. Sector hedge.

[EV113] `form4_buy_after_drop` — insiders buying into a fall | reversal · time series · days (entry T+1 or next MOO, exit 3-10 sessions) | PA
  T: A purchase after a sharp drop (a bad earnings reaction, a sell-off) says those who know most think the market overshot. Buyers have been scared off, so the correction is slow.
  U: single stocks, all ranks.
  I: purchase filing at T; sector-adjusted return over the 10 sessions before `trans_date` ≤ −10% (daily), or an earnings reaction z ≤ −2 within the last 10 sessions.
  R: long at T+1 by E2 (MOO if overnight); exit MOC 5 sessions later. Sector hedge.

[EV114] `form4_nonroutine_csuite` — opportunistic buyers and top officers | momentum · time series · days (entry T+1 or next MOO, exit 3-10 sessions) | PB
  T: Insiders who trade in the same month every year are routine; those without a pattern trade on views. The first purchase in years by a CEO or CFO is the purest case.
  U: single stocks, all ranks.
  I: the owner's history from 2006 (trades known before T): routine if they bought in the same calendar month in each of the previous 3 years; first purchase = none in the previous 3 years; role from `officer_title` by a fixed keyword map (chief executive, CEO, chi
  R: non-routine purchase by a top officer: long at T+1 (MOO if overnight); exit MOC 5 sessions later. Sector hedge.

[EV115] `form4_same_day_report` — the insider is buying right now | flow · time series · overnight (T+1 to close, next close) | PB
  T: A Form 4 accepted on the transaction date itself, during the session, shows an insider who bought this morning and reported at once. Insiders with a programme to complete often keep buying that day and the next, adding demand in thin names.
  U: single stocks, ranks 500-2,000 (the insider's buying matters against volume).
  I: purchase filing with `trans_date` = the acceptance date (or the previous session) at T in session; shares bought ÷ the name's median daily volume.
  R: if shares bought ≥ 1% of median daily volume: long by E2 at T+1; exit MOC of the next session. Sector hedge.

[EV116] `form4_ten_pct_accumulation` — a large holder keeps buying | flow · time series · days (entry T+1 or next MOO, exit when filings stop or 10 sessions) | PB
  T: Funds above 10% must report every purchase within two days. A string of such filings is a live record of an accumulation programme by a holder with conviction and size; each new filing says the programme is still running.
  U: single stocks, all ranks.
  I: purchase filings with `is_ten_pct` and not officer or director, by `owner_cik`; a programme = ≥ 2 such filings on one issuer within 10 sessions; shares bought ÷ median daily volume.
  R: at the second filing's T+1 (or next MOO): long; stay long while a new filing by the same owner arrives at least every 5 sessions; exit MOC 5 sessions after the last. Sector hedge.

[EV117] `form4_large_sale` — large discretionary sales | event · time series · days (entry T+1 or next MOO, exit 3-10 sessions) | PC
  T: Sales are mostly liquidity- and plan-driven and predict little. The exception: large sales outside a plan, by several top officers, after a run-up or shortly before a scheduled release. Their filing is a small negative shock that is under-weighted because sales are usually ignored.
  U: single stocks, L1000 (borrow).
  I: Form 4 with code `S`, no `plan_fn` (and `aff10b5one` false from April 2023), value ≥ $1M and ≥ 20% of the owner's direct holding before the sale; cluster = ≥ 2 such officers within 10 sessions.
  R: at the cluster's trigger filing T+1 (or next MOO): short; cover MOC 5 sessions later. Sector hedge.

[EV118] `form4_buy_below_cost` — the market offers a better price than the insider paid | reversal · time series · days (entry T+1 or next MOO, exit 1-5 sessions) | PB
  T: When the filing arrives and the stock trades below the insider's own purchase price, a follower can buy more cheaply than the informed buyer did. That gap closes quickly.
  U: single stocks, all ranks.
  I: purchase filing at T with a share-weighted `price` P_in (as traded; check no split between `trans_date` and T); the stock's last price at T.
  R: discount = price at T ÷ P_in − 1. If discount ≤ −2%: long by E2 at T+1 (MOO if overnight); exit when the price reaches P_in or MOC 5 sessions later. Sector hedge.

[EV119] `form4_late_filed` — purchases reported late | event · time series · days (entry T+15 or next MOO, exit 1-5 sessions) | PC
  T: A purchase reported weeks late was made when the price was different; the market treats the filing as news although part of its content is old. Where the stock has risen a lot since the trade, a follower is late and the pop fades; where it has not, the signal is as good as new and less noticed.
  U: single stocks, all ranks.
  I: purchase filings with `filed` − `trans_date` > 4 business days (about 5%); return since `trans_date`; first reaction at T+15.
  R: return since the trade ≥ +10% and first reaction ≥ +1 z: short the pop by E2 at T+15; cover MOC next session. Return since the trade within ±5%: long at T+1 as EV110. Sector hedge.

[EV120] `form4_industry_cluster` — insiders buying across an industry | lead-lag · cross-sectional · days (15:30 decision, MOC entry, exit 5-10 sessions) | PC
  T: When insiders at many firms in one industry buy in the same week, the signal is about the industry (they all see the same order books). Peers without insider buying share the news but not the attention.
  U: industry baskets (2-digit SIC with ≥ 15 members) or the mapped sector ETF against SPY.
  I: purchase filings public by 15:30, trailing 5 sessions, per industry: the share of member firms with a purchase filing, against the industry's own 2-year history.
  R: at 15:30, industries whose share is above their 95th percentile: long the industry's members without insider buying (equal weight) or the mapped ETF, MOC; exit MOC 10 sessions later. Hedge SPY.

[EV121] `analyst_change_in_session` — rating changes published during trading | momentum · time series · intraday (5 min to close, next close) | PB
  T: A rating change is news to most investors when it is reported, even if clients had it earlier. For changes that appear in session, the price continues in the direction of the change for hours as non-clients react.
  U: single stocks, L1000.
  I: upgrades and downgrades (`action` ±1) with `ny` in 09:35-15:30; AR(open, T) as the staleness check.
  R: at T+5: if the stock's AR(previous close, T) already exceeds 2 z in the item's direction, mark stale (see EV134). Otherwise, if AR(T−1, T+5) has the item's sign, enter E2 with it; exit MOC. Sector hedge.

[EV122] `analyst_change_preopen_continuation` — pre-open changes, from the open onward | momentum · cross-sectional · intraday (open or 09:45 to close) | PA
  T: Most rating changes are known before the open and gap the stock. Womack-style drift says the gap is not the end: the change keeps working for days, and within the first day the open-to-close move continues the gap.
  U: long upgrades, short downgrades, L1000, sector-neutral.
  I: `action` ±1 items published from the previous 16:00 to 09:25; the gap.
  R: enter MOO: long upgrades, short downgrades, where the gap agrees in sign with the item (the market accepts it); exit MOC. Equal weight; sector hedge. Earnings-day items excluded (EV80 handles them).

[EV123] `analyst_small_gap_underreaction` — a rating change the open ignored | relative value · cross-sectional · intraday (open to close) | PB
  T: Across a morning's rating changes, some gap 5% and some not at all. Where the gap is small for the kind of change (a top broker, a two-notch move, a large target change), the open has not priced it and the day does.
  U: the morning's `action` ±1 names, L1000.
  I: pre-open items; expected gap from a pooled model fitted on prior years only: broker influence (EV126), target change in %, firm size, number of brokers acting; the actual gap at 09:25 or the open.
  R: shortfall = expected gap − actual gap, signed by the item. Top half by shortfall: enter MOO (or 09:35 by E2) with the item; exit MOC. Bottom half (gap overshot): the comparison; variant fades it. Sector hedge.

[EV124] `analyst_action_vs_recent_move` — piling on, and standing against | reversal · time series · days (open or T+5 entry, exit close to 3 sessions) | PA
  T: A downgrade after the stock has already fallen hard is a confession, not news; its extra move is retail and stop-driven and tends to bounce. An upgrade into a fall, or a downgrade into a rally, takes conviction and is informative.
  U: single stocks, L1000.
  I: `action` ±1 at T; prior 5-session sector-adjusted return R5 (daily, through the previous close).
  R: piling on (downgrade with R5 ≤ −8%, or upgrade with R5 ≥ +8%): at 09:45 (pre-open items) or T+15, enter E2 **against** the item if the stock has moved a further 1 z in the item's direction; exit MOC. Standing against (upgrade with R5 ≤ −8%, downgrade with R5 ≥ +8%): enter **with** the item at MOO or T+5; exit MOC 3 ses

[EV125] `analyst_multi_broker_cluster` — several brokers act the same morning | momentum · time series · days (open or trigger + 5 min, exit close to 3 sessions) | PB
  T: When three brokers change ratings or targets on a name the same morning without an earnings release, something happened (an investor day, a pre-announcement, a sector call). The agreement is a strong signal, and it is assembled only by someone watching all brokers at once.
  U: single stocks, L1000.
  I: parsed items by distinct `broker` on one name since the previous close; net direction = Σ sign(`action` ±1, else `pt_dir`).
  R: trigger when the third distinct broker's same-direction item is published (often pre-open → MOO; in session → trigger + 5 minutes). Enter with the net direction; exit next MOC. Sector hedge. Exclude the 2 sessions after an earnings release.

[EV126] `analyst_broker_influence` — brokers whose calls have moved prices before | momentum · cross-sectional · days (open or T+5 entry, exit close to 3 sessions) | PB
  T: Brokers differ: some move stocks and their calls stick; others are ignored or fade. A broker's past record of day-0 impact and day-1-to-3 continuation predicts how its next call will behave.
  U: single stocks, L1000; from 2014 (two years of broker history from 2012; 2010-2011 items extend it).
  I: for each `broker` key, over its `action` ±1 items known before T in the trailing 3 years (≥ 30 items): mean signed day-0 AR (impact) and mean signed AR from the day-0 close to day 3 (stickiness). Broker keys are approximate (8-letter collisions): a caveat.
  R: for a new `action` ±1 item by a broker in the top tercile of stickiness: enter with the item at MOO or T+5; exit MOC 3 sessions later. Bottom tercile: no trade, or the fade variant at the day-0 close. Sector hedge.

[EV127] `analyst_target_change_rank` — the day's price-target changes, ranked | relative value · cross-sectional · days (09:35 or MOC entry, exit close to 3 sessions) | PB
  T: Target changes are the most frequent analyst item (maintain-with-new-target is 57-80% of items in 2020-2023). Each is small, but a daily cross-section of the largest raises against the largest cuts is a broad, diversified revision signal.
  U: long-short, L1000, sector-neutral; outside the 2 sessions after earnings (echo).
  I: items since the previous 15:30 with `pt_new`; change = `pt_new` ÷ the same broker's previous split-adjusted `pt_new` on the name − 1 (the broker-history method of the analyst card; the teaser parse is a variant from 2022).
  R: at 09:30 average the change across brokers per name; rank; long the top quintile, short the bottom at 09:35 by E2 (or MOO); exit MOC. Equal weight; sector-neutral. Second book at 15:30 including in-session items: MOC entry, exit next MOC.

[EV128] `analyst_target_crosses_price` — a "buy" with a target below the price | event · time series · days (open or T+5 entry, exit close to 3 sessions) | PB
  T: A broker that keeps its rating but sets a target below the current price has downgraded in all but name; a target raised far above a price that has not moved is an upgrade in all but name. The label hides the content from screens that read ratings.
  U: single stocks, L1000.
  I: items with `action` 0 or null and a `pt_new` at T; the previous close; the broker's previous target (split-adjusted).
  R: implied upside = `pt_new` ÷ previous close − 1. Hidden downgrade: upside ≤ −5% after having been ≥ 0 at the broker's previous target → short. Hidden upgrade: upside ≥ +40% and the target raised ≥ 15% → long. Enter MOO or T+5; exit MOC 3 sessions later. Sector hedge.

[EV129] `analyst_initiation` — coverage begins | momentum · time series · days (open or T+5 entry, exit close to 5 sessions) | PB
  T: An initiation widens the investor base (Merton's recognition effect) and is usually positive. For names with few brokers, a new one matters more; batch initiations across a sector matter less per name.
  U: single stocks, ranks 300-2,000.
  I: `action` = 2 items at T; the name's distinct-broker count over the past year; the broker's initiations that day (batch size); rating level after the rebuild.
  R: names with ≤ 3 brokers in the past year and batch size ≤ 3: long at MOO or T+5 (if the rating level is known: buy → long, sell → short, hold → none); exit MOC 3 sessions later. Sector hedge.

[EV130] `analyst_bellwether_peer_spill` — a call on one name moves its closest peers | lead-lag · cross-sectional · intraday (open or T+10 to close) | PB
  T: A downgrade of an industry leader usually rests on an industry argument. Peers move with a lag because the note is about someone else.
  U: the 3-5 closest peers (competitor graph, text similarity) of a top-3-by-cap name in its 4-digit SIC; L1000.
  I: `action` ±1 on the leader at T with the leader's reaction |z| ≥ 2; peers with no item of their own.
  R: at 09:35 (pre-open items) or T+10: peers that have moved less than a third of the leader's z are entered by E2 in the item's direction; exit MOC. Sector hedge.

[EV131] `analyst_multi_day_drift` — rating changes, held for days from the first close | momentum · cross-sectional · days (MOC day 0, exit 3-10 sessions) | PB
  T: Recommendation drift lasts weeks. The first day's close is a liquid, cheap entry, and the first day's price action says whether the market agrees.
  U: long-short, L1000, sector-neutral.
  I: `action` ±1 items public by 15:30; day-0 AR(previous close, 15:30).
  R: at 15:30: long upgrades and short downgrades whose day-0 AR agrees with the item and has not been more than half reversed from the day's extreme; MOC; exit MOC 5 sessions later. Equal weight.

[EV132] `analyst_upgrade_open_overshoot` — upgrades of popular names open too high | reversal · time series · intraday (open to 11:00) | PB
  T: An upgrade of a well-followed stock is headline news for retail traders, who buy at the open; the auction clears above where institutions are willing to pay, and the price slips back through the morning.
  U: single stocks in the top third of retail volume share and of news count, L1000.
  I: pre-open upgrades or initiations with a gap ≥ +2% at 09:25.
  R: short MOO; cover 11:00 by E2. Sector hedge. The mirror (downgrade, gap ≤ −2%, long MOO) is run as a test of symmetry and is expected to be weaker.

[EV133] `analyst_sell_rating` — rare negative ratings | event · time series · days (open or T+5 entry, exit 3-10 sessions) | PB
  T: Sell and underweight ratings are rare because they cost the broker access. When one appears, by a downgrade to sell or an initiation at sell, the analyst is sure. The information content is higher than for the common hold-to-buy shuffle.
  U: single stocks, L1000 (borrow).
  I: the rating level from the rebuilt parser (buy, hold, sell) at T; `action` −1 to sell, or `action` 2 at sell.
  R: short at MOO or T+5; cover MOC 5 sessions later. Sector hedge. Mirror: upgrades from sell (the analyst gives up a bearish view) → long.

[EV134] `analyst_stale_stamp_fade` — the report of a call the market already traded | reversal · time series · intraday (T+10 to close) | PC
  T: When a rating change is written up at 11:00 but the stock gapped on it at 09:30, the article is a recap. Readers who take it for news push the price a little further; that last push reverses.
  U: single stocks, all ranks; retail-heavy names main.
  I: `action` ±1 items in session at T with AR(previous close, T) ≥ 2 z in the item's direction and no earlier item on the name that day (the first report, but late).
  R: at T+10, if AR(T, T+10) extended the move by ≥ 0.5 z, enter E2 against; exit MOC. Sector hedge.

[EV135] `fomc_pre_announcement_drift` — the hours before the FOMC statement | calendar · time series · overnight (previous MOC to 13:55 on the statement day) | PB
  T: Equities have earned unusually high returns in the 24 hours before scheduled FOMC statements, with no reversal after.
  U: SPY (main), QQQ, IWM; a high-beta stock basket against a low-beta basket as a variant.
  I: scheduled meetings from `fomc.parquet` (dates known months ahead; drop unscheduled statements, which have no advance date); statement time (14:00; 12:30 or 14:15 in 2012).
  R: buy SPY at the MOC of the session before the statement; sell by a 3-minute VWAP ending 5 minutes before the statement. No hedge.

[EV136] `fomc_statement_presser_reversal` — the statement move and the press conference | reversal · time series · intraday (14:30 to close) | PC
  T: The first move after the statement is made by algorithms parsing the text; the press conference at 14:30 is where the Chair explains it, and markets often undo the first reading. The larger the first move, the more there is to undo.
  U: SPY, QQQ, IWM, TLT, GLD, KRE, XLU.
  I: statement at 14:00; bars 13:55-14:30; press-conference meetings (quarterly with `sep` 2012-2018, every meeting from 2019).
  R: r1 = SPY return 13:59 → 14:28. If |r1| ≥ 1.5 of SPY's own 30-minute σ: at 14:30 enter by E2 against r1; exit MOC. Same for TLT on its own r1.

[EV137] `fomc_close_and_next_day` — the last half hour and the day after | momentum · time series · overnight (15:30 to close, next open, next close) | PC
  T: After the press conference, slower money (asset allocators, overseas investors) acts on the decision into the close and overnight; the direction from 14:00 to 15:30 continues.
  U: SPY, QQQ, IWM, TLT, sector ETFs.
  I: return from 13:59 to 15:30 on statement days.
  R: at 15:30, if |r(13:59, 15:30)| ≥ 1 own-σ for that window, enter by E2 with it; exit half MOC, half next MOC.

[EV138] `fomc_rate_sensitive_lag` — rate-sensitive stocks catch up with the bond move | lead-lag · cross-sectional · intraday (14:10 to close) | PB
  T: TLT and the index reprice within seconds of the statement. Individual rate-sensitive stocks (banks, utilities, homebuilders, real-estate-linked names, gold miners, long-duration growth) are repriced by slower relative-value traders over the next hour.
  U: stocks in the top and bottom deciles of TLT beta (from 120 daily returns, market-adjusted, known the previous session), L1000; and KRE, XLU, IYR, XHB, ITB, GDX against SPY.
  I: TLT's return 13:59 → 14:10 (z ≥ 2); each stock's AR over the same minutes.
  R: at 14:10, expected move = stock's TLT beta × TLT move. Gap = expected − actual AR. Long the top quintile of gap, short the bottom, within the high-|beta| set, by E2; exit MOC. Beta-neutral to SPY and TLT.

[EV139] `macro_0830_open_digest` — stocks at the open after an 08:30 release | lead-lag · cross-sectional · intraday (09:35 to 10:30 or close) | PB
  T: CPI, payrolls and similar releases move index futures and bonds an hour before the open. Single stocks open by auction, where each price is set with little cross-asset arbitrage. The auction under-adjusts for each stock's exposure to the rate and index moves, and the correction comes in the first hour.
  U: long-short, L1000, sector-neutral.
  I: headline 08:30 release days (CPI, Employment Situation, PPI, retail sales, GDP); SPY and TLT returns from 08:29 to 09:30 (pre-market bars); each stock's SPY and TLT betas (daily, prior session) and its opening gap; no firm event overnight.
  R: on days when the TLT or SPY pre-market move since 08:29 exceeds 1.5 of its own σ for that window: expected gap = β_SPY × SPY move + β_TLT × TLT move (measured from the previous close for all). Residual = actual gap − expected. At 09:35, short the top quintile of residual and buy the bottom by E2; exit 10:30. Equal weig

[EV140] `macro_0830_premarket_overshoot` — the index's pre-market reaction and the first half hour | reversal · time series · intraday (open to 10:30) | PC
  T: The first reaction to a data release is made in thin pre-market trading. When the cash session opens, real money either endorses it or fades it. Large pre-market moves on data tend to be partly reversed in the first 30-60 minutes, and the afternoon then follows the morning's net direction.
  U: SPY, QQQ, IWM, TLT, GLD.
  I: headline 08:30 release days; r_pre = return 08:29 → 09:29 from pre-market bars.
  R: if |r_pre| ≥ 2 of the instrument's own σ for that window on release days: enter MOO against r_pre; exit 10:30 by a 3-minute VWAP. Second leg (EV142): at 15:30 follow the sign of the return from the previous close to 15:30.

[EV141] `macro_day_beta_premium` — high-beta stocks on announcement days | calendar · cross-sectional · overnight (previous MOC to announcement-day MOC) | PB
  T: On scheduled macro announcement days the market's premium is much higher than on other days, and beta is priced: high-beta stocks earn more than low-beta ones, which is not true on ordinary days.
  U: long top-quintile beta, short bottom-quintile, L1000, dollar-neutral (so net long beta); and SPY alone.
  I: scheduled days: Employment Situation, CPI, PPI, FOMC statement (dates known in advance); betas from daily returns.
  R: at 15:30 the session before: long high-beta, short low-beta, MOC; exit at the announcement day's MOC.

[EV142] `macro_day_intraday_momentum` — first half hour predicts the last, more so on release days | momentum · time series · intraday (15:30 to close) | PC
  T: On days with macro news, the morning's move reflects information that late-informed and hedging traders act on near the close.
  U: SPY, QQQ, IWM, sector ETFs.
  I: release days (08:30 or 10:00 headline releases, FOMC); r_am = previous close → 10:00; r_mid = 10:00 → 15:30.
  R: at 15:30 enter with sign(r_am) if |r_am| ≥ 1 σ, by a 3-minute VWAP; exit MOC. Compare release days with other days.

[EV143] `macro_1000_release_sector` — 10:00 releases and the sectors they speak to | lead-lag · cross-sectional · intraday (10:05 to 11:00 or close) | PB
  T: Housing data speaks to homebuilders, consumer sentiment to retailers, JOLTS to rates. The matched industry ETF reacts at 10:00; its member stocks follow over the next half hour because few traders watch a 10:00 housing print for each small builder.
  U: pairs: new and existing home sales, housing starts and permits (08:30) → XHB, ITB and SIC 1500s builders and building products; retail sales (08:30) and consumer sentiment (10:00) → XRT, XLY and retailers; durable goods 
  I: the release at 10:00 (or 08:30, then the open is time zero); the matched ETF's AR(09:59, 10:05).
  R: if the matched ETF's |z| over 09:59 → 10:05 is ≥ 2.5: buy (sell) the member stocks whose AR over the same minutes is under a third of beta × ETF move, by E2 at 10:05; exit 11:00. Hedge with the ETF.

[EV144] `oil_inventory_energy_lag` — the weekly petroleum report | lead-lag · cross-sectional · intraday (10:35 to 12:00 or close) | PB
  T: The EIA weekly petroleum status report (Wednesdays 10:30; a day later after a Monday holiday) moves crude at once. Energy equities, above all small producers and service firms, follow with a lag.
  U: USO (the signal); XLE, XOP, OIH and energy stocks (SIC 1311, 1381-1389, 2911) with oil betas; refiners and airlines as negative-beta names.
  I: the report time by rule (a calendar we must build: Wednesday 10:30 ET, shifted by federal holidays; not in our release table as far as the card shows: see open questions); USO return 10:29 → 10:35.
  R: if USO's |z| over those minutes is ≥ 2.5: at 10:35 buy (sell) energy names whose AR is under a third of oil beta × USO move, by E2; exit 12:00. Hedge with XLE.

[EV145] `gold_miners_macro_lag` — miners behind gold on data and Fed days | lead-lag · time series · intraday (5 min after the release to close) | PC
  T: Gold reprices instantly on real-rate news (CPI, payrolls, FOMC). GDX and individual miners are equities with operating leverage to gold; they adjust over the following minutes to hours.
  U: GLD (signal), GDX and gold-mining stocks (SIC 1040s) in the universe.
  I: 08:30 releases (signal window 08:29 → 09:30, entry at the open) and FOMC (13:59 → 14:10); GDX's and each miner's beta to GLD (daily).
  R: if GLD's |z| ≥ 2 over the signal window: gap = β × GLD move − own move. Enter GDX (or miners in the top third of |gap|) in the direction of the gap at 09:35 or 14:10 by E2; exit MOC. Hedge with GLD and SPY at fitted betas.

[EV146] `credit_lag_macro` — credit ETFs after an equity shock on data days | lead-lag · time series · intraday (5-60 min after the release) | PC
  T: HYG and LQD hold bonds that trade by appointment. On a macro shock, their prices move less than fair value implies in the first minutes and keep adjusting; the equity move of the first minutes predicts HYG over the next hour, and HYG's eventual move predicts levered small caps.
  U: HYG, LQD (traded); SPY, IWM, TLT (signals); variant: highly levered stocks (top decile net debt ÷ EBITDA) in S1000.
  I: release days (08:30, 10:00, 14:00); SPY and TLT moves over the first 5 minutes of regular-session trading after the release.
  R: expected HYG move = β_SPY × SPY move + β_TLT × TLT move (betas from 5-minute returns over the prior 60 sessions). If the shortfall exceeds 5 bp: enter HYG in the direction of the shortfall by a 3-minute VWAP; exit 60 minutes later. Hedge with SPY and TLT at the betas.

[EV147] `fomc_minutes_reaction` — minutes days | momentum · time series · intraday (14:10 to close) | PC
  T: The minutes, released at 14:00 three weeks after each meeting, are long and nuanced. The first move comes from keyword parsing; a fuller reading follows over the next hour. With less attention than a statement day, continuation is more likely than reversal.
  U: TLT, SPY, KRE, XLU.
  I: `minutes_released` dates, 14:00; bars 13:59 → 14:10.
  R: if TLT's |z| over 13:59 → 14:10 is ≥ 2: enter TLT with the move at 14:10 by a 3-minute VWAP; exit MOC. The same for SPY on its own z.

[EV148] `macro_distraction_firm_news` — company events on big macro days | momentum · cross-sectional · days (15:30 decision, MOC entry, exit 1-3 sessions) | PB
  T: On CPI, payrolls and FOMC days attention goes to the macro story. Company events the same day get a weaker first reaction and a longer drift.
  U: names with a first Story, non-earnings 8-K or earnings release on a headline macro day; L1000.
  I: the event's reaction AR(T−1 or previous close, 15:30); the macro-day flag (known in advance); SPY's absolute move that day by 15:30 as an intensity measure.
  R: on macro days with |SPY return to 15:30| ≥ 1 daily σ: at 15:30 rank event names by reaction z; long the top third, short the bottom third, MOC; exit next MOC. Compare with EV19 and EV61 on non-macro days.

[EV149] `macro_sector_rank_after_release` — which sectors the data favoured | momentum · cross-sectional · intraday (10:30 to close, next close) | PC
  T: A data surprise re-ranks sectors (rates up favours banks over utilities, and so on). The re-ranking in the first hour of trading is incomplete because sector rotation is executed by slow money through the day.
  U: the 11 sector SPDRs plus KRE, XBI, SMH, XHB, XRT, XOP, GDX; long-short, dollar-neutral.
  I: headline release days at 08:30 or 10:00; each ETF's return from the previous close to 10:30 minus β × SPY.
  R: at 10:30 on release days with |TLT move since the previous close| ≥ 1.5 σ: long the 4 ETFs with the highest SPY-adjusted return, short the 4 lowest, by a 3-minute VWAP; exit MOC.

[EV150] `event_link_propagation` — any strong event, pushed through every link graph | lead-lag · cross-sectional · intraday (T+10 to close, next close) | PA
  T: A strong, signed event at one firm is information for its customers, suppliers, rivals and co-owned peers. Each link type transmits with its own sign and speed; the less obvious the link, the slower.
  U: linked names of the event firm, all ranks; sector hedge.
  I: source events: first Story, non-earnings 8-K, guidance, M&A, FDA, with the source's |z| ≥ 3 by T+10; link graphs known the month before: supply chain and major customers, 10-K competitors, text similarity, news co-mention, common ownership, return correlation.
  R: at T+10 (09:40 for overnight events): for each linked name with no event of its own and own |z| < 1 over the same window: expected sign = source sign × link sign (supplier, customer, similarity and co-mention positive; competitor to be estimated: see EV152). Enter E2; exit MOC. Weight by link rank. Report by link type.

[EV151] `comention_lag` — two tickers in one story, one has moved | lead-lag · time series · intraday (T+10 to close) | PB
  T: When a story tags two firms and only one reacts, the other is either irrelevant or late. If the pair has a history of moving together after joint stories, it is late.
  U: the non-moving ticker of 2- or 3-ticker Stories; L1000.
  I: Story with `n_tickers` 2-3 at T (ticker order carries no meaning); each ticker's z over T−1 → T+10; pair history: trailing 250-day correlation of sector-residual daily returns, known the previous session.
  R: if one ticker's |z| ≥ 3, the other's < 0.75, and their residual correlation is above the 80th percentile of pairs: enter the laggard by E2 with sign = mover's sign × sign(correlation); exit MOC. Sector hedge.

[EV152] `bad_event_rival_gain` — one firm's trouble, its rival's gain | lead-lag · cross-sectional · days (T+10 entry, exit close to 3 sessions) | PB
  T: Some bad events are firm-specific and hand business to rivals (a recall, a plant outage, a data breach, a lost approval, an accounting scandal); others are industry news that hurts all. Which it is can be read from the text, and the rival's reaction is slow because the story is not about the rival.
  U: the event firm's top-3 rivals (10-K competitor graph), L1000.
  I: negative event at T with the source's z ≤ −3; LLM question: "is the cause specific to this company, or does it apply to its industry?" and "would competitors plausibly gain customers?".
  R: firm-specific with competitor gain: long rivals by E2 at T+10; exit next MOC. Industry-wide: short rivals that have not yet moved; exit MOC. Sector hedge.

[EV153] `largecap_event_sector_etf` — a large member's event and the ETF's other members | reversal · cross-sectional · intraday (T+15 to close) | PC
  T: When a heavyweight moves 5% on its own news, its sector ETF moves by weight, and index arbitrage then pushes the same percentage move into every other member through basket trades, although the news was not about them. That mechanical push reverses.
  U: members of a sector or industry ETF other than the event name (mapped by SIC and correlation: no holdings data), L1000; hedge with SPY.
  I: an event at a top-5-by-cap name of the mapped ETF with |z| ≥ 4 at T; the ETF's move; other members' moves, T−1 → T+15.
  R: at T+15, basket of other members with the lowest link to the event name (bottom half by residual correlation) whose AR has the event's sign and ≥ 0.5 z: enter against it by E2; exit MOC. Hedge SPY. (High-link members are EV64/EV150's continuation trade: the two are complements.)

[EV154] `counterparty_named_in_8k` — the other party to a material agreement | lead-lag · time series · intraday (T+5 to close, next close) | PB
  T: An 8-K item 1.01 names a counterparty that files nothing itself if the deal is immaterial to it, or files later. Where the deal is material to both, the counterparty's price reacts late.
  U: universe members named as counterparties in other firms' 8-Ks.
  I: 8-K item 1.01 (or 1.02, 2.01) text at T; an LLM or a point-in-time name dictionary extracts counterparties; the filer's reaction.
  R: if the filer's |z| ≥ 2 by T+5 and a counterparty in the universe has |z| < 0.75: enter the counterparty by E2 with the filer's sign for 1.01 commercial deals and for terminations (both sides lose a relationship); for acquisitions (2.01, merger agreements) use EV38's sign. Exit MOC. Sector hedge. Size down when the coun

[EV155] `biotech_readthrough` — a trial result or decision and the firms working on the same thing | lead-lag · cross-sectional · days (T+15 entry, exit close to 3 sessions) | PB
  T: A clinical or regulatory outcome is evidence about a mechanism or drug class. Firms with programmes in the same class should reprice (up on validation, down on a class failure; rivals may gain if the failure is drug-specific). Mapping the class takes expertise, so the read-through takes hours.
  U: biotech and pharma names (SIC 2833-2836, 8731), mostly S1000; XBI hedge.
  I: an EV29 event with |move| ≥ 15%; link = 10-K text similarity top 10 within the SIC group (known the month before), or LLM extraction of indication and mechanism from the Story matched against an LLM read of each candidate's 10-K business section (built annuall
  R: at T+15: linked names with own |z| < 1: enter by E2 with the source's sign (class read-through); exit next MOC. Variant with the LLM asking "class effect or drug-specific?" flips the sign for drug-specific failures. Hedge XBI.

[EV156] `event_day_overnight_book` — one 15:30 book over all of the day's events | momentum · cross-sectional · overnight (MOC to next MOO or MOC) | PA
  T: Each event type has a small expected continuation overnight and into the next day. Pooled into one daily cross-section, traded only at auctions, the diversification makes a weak per-name edge into a steady one.
  U: long-short, L1000 main, sector- and beta-neutral.
  I: every event public between the previous 15:30 and today's 15:30, by type; each name's event-window return (from T−1, or from the previous close for overnight events, to 15:30).
  R: at 15:30, score = event-window z × a type weight (start equal; later fitted on past years only: earnings, guidance, 8-K, first Story, rating change, insider purchase, 13D, offering with their own signs). Long the top quintile and short the bottom among event names; MOC; exit next MOC. Risk-weighted.

[EV157] `multi_event_agreement` — independent events that agree, or contradict | event · time series · days (entry at the second event's T+2 or next MOO, exit 3-10 sessions) | PB
  T: Two different kinds of informed party saying the same thing within days (insiders buy and a broker upgrades; a buyback and insider buying; a 13D and insider buying) are stronger than either. Contradictions are informative too: an offering days after an upgrade, insider sales after a buyback announcement.
  U: single stocks, all ranks.
  I: signed events from sections B-F within a rolling 10 sessions; the trigger is the second event's T.
  R: agreement (two events of different source families, same sign): enter with them at the second's T+2; exit MOC 5 sessions later. Contradiction (the company or insiders act against a recent positive event: offering, insider sale cluster): short at T+2; cover MOC 5 sessions later. Sector hedge.

[EV158] `scheduled_event_no_surprise` — the event passes and nothing happened | other · time series · intraday (confirmation time to close, next close) | PC
  T: Before a scheduled event, some holders stay out and hedgers hold protection. If the event passes with no move (an earnings release with a tiny reaction, an FOMC with no change in bond prices), that sidelined demand returns and hedges are unwound, lifting the price.
  U: single stocks on earnings days (L1000); SPY on FOMC and CPI days.
  I: earnings: |AR(previous close, 10:30)| < 0.3 of the firm's median absolute earnings-day move over its past 8 releases, with RVOL ≥ 1.5 (the event was traded, and it was a non-event). Macro: |TLT move| and |SPY move| over the 30 minutes after the release < 0.3 o
  R: at 10:30 (earnings) or 30 minutes after the macro release: long by E2; exit MOC. Stocks hedged with the sector ETF; SPY unhedged.

[EV159] `event_spread_normalisation` — enter when the spread says the uncertainty is over | momentum · time series · intraday (spread-normal time to close) | PB
  T: After an event, market makers widen quotes until they know the new price. The moment the spread returns to normal, the adverse-selection phase is over: direction is established, crossing is cheap again, and the remaining drift is the slow-investor part we want.
  U: single stocks, L1000.
  I: NBBO-derived quoted half-spread per minute around events (a new build from the quote files, for event names and windows only: T−30 to T+120, which keeps the job small); the name's same-clock median spread over 20 sessions.
  R: after an event with |z| ≥ 2 by T+5: wait until the 3-minute average quoted spread is back under 1.25 times its normal level (time S, at most T+90). At S, enter by E2 in the direction of AR(T−1, S); exit MOC. Sector hedge. Compare with EV1's fixed T+5 entry on the same events.

[EV160] `event_overshoot_limit_orders` — providing liquidity in the first minutes of a shock | liquidity provision · time series · minutes (fill to +5-15 min) | PC
  T: In the first one to three minutes after an unscheduled event, order books are thin and marketable orders sweep prices beyond where they settle minutes later. Resting limit orders placed away from the market just after T are filled only on such sweeps and earn the snap-back.
  U: single stocks, L1000; in-session first Stories and 8-Ks.
  I: event at T; the last price at the decision; the name's 1-minute σ; minute bars (highs and lows for fills; tick trades for a stricter test).
  R: at the decision, place a buy limit at price × (1 − k × 20-minute σ) and a sell limit at price × (1 + k × 20-minute σ), k = 2, valid for 10 minutes. A fill is counted if a later trade prints at least one tick through the limit (strict: by volume at or through the limit from the tick trades). Exit by E2 5 minutes after t

[TS1] `etf_first_half_hour_to_last` — the first half hour predicts the last | momentum · time series · to close | PA
  T: The return from the previous close to 10:00 predicts the return of 15:30-16:00 with the same sign. Investors who rebalance once a day, and traders who learnt the overnight news late, trade in the same direction near the close, when liquidity is best.
  U: SPY, QQQ, IWM, DIA, MDY, the sector ETFs, and TLT, HYG, GLD, USO, each on its own.
  I: previous adjusted close (previous session); minute bars to 09:59 (known 10:00); minute bars to 15:29 for the optional mid-day term.
  R: At 15:30 compute r1 = price(10:00)/previous close − 1. If |r1| > 0.25 σtod(prev close, 10:00), take the position sign(r1): enter V3(15:30), exit MOC. No hedge. Size by r1/σtod, capped at 2.

[TS2] `etf_rest_of_day_to_last30` — the day so far predicts the last half hour | momentum · time series · to close | PA
  T: The return from the previous close to 15:30 predicts the last half hour, because dealers who are short gamma, and leveraged ETFs, must trade in the direction of the day's move before the close. The effect should grow with the size of the move and with the amount of short-gamma hedging.
  U: SPY, QQQ, IWM and the sector ETFs with large leveraged products on them (XLF, XLE, SMH, XBI, GDX, XOP, KRE).
  I: previous close; bars to 15:29; VIX close of the previous session; option expiry calendar.
  R: At 15:30 compute rd = price(15:30)/previous close − 1 and z = rd/σd. If |z| > 1, position sign(z): enter V3(15:30), exit MOC. Size ∝ min(|z|, 3).

[TS3] `etf_close_pressure_overnight_reversal` — fade the late push overnight | reversal · time series · overnight | PB
  T: If the last half hour is pushed by hedging and rebalancing flows rather than news, part of it should reverse once the flows stop: overnight and in the next morning.
  U: as TS2.
  I: bars to 15:39; previous close.
  R: At 15:40, if |z| > 1.5 (z as in TS2, measured to 15:39) and the 15:30-15:39 return has the same sign as z and exceeds 0.5 σtod(15:30,15:40), take the opposite side MOC. Exit MOO next session.

[TS4] `etf_overnight_after_intraday_selloff` — the night after a weak day | reversal · time series · overnight | PB
  T: Most of the equity premium has been earned overnight, and more of it after days when intraday sellers pushed prices down: liquidity providers who absorbed the selling demand a higher overnight return, and buyers return at the next open.
  U: SPY, QQQ, IWM, the sector ETFs.
  I: open auction price, bars to 15:39, previous VIX.
  R: At 15:40 compute ri = price(15:39)/open − 1. If ri < −0.75 σtod(open,15:40), buy MOC, sell MOO next session. Size ∝ |ri|/σd, capped.

[TS5] `etf_gap_fade_or_follow` — which opening gaps fill | reversal · time series · hours | PB
  T: Small overnight gaps in the index are mostly noise from thin overnight trading and tend to fill in the first hours; large gaps carry real news and tend to extend. The boundary moves with volatility.
  U: SPY, QQQ, IWM, DIA, sector ETFs.
  I: gap at the open; σtod(prev close, open); pre-market volume before 09:25; macro calendar.
  R: g = gap/σtod(prev close, open). If 0.3 < |g| < 1: fade, enter V3(09:35) against the gap, exit when price reaches the previous close (gap filled) or at 12:00, whichever is first. If |g| > 2: follow, enter V3(09:35) with the gap, exit MOC.

[TS6] `etf_vol_scaled_intraday_trend` — follow abnormal moves from the open | momentum · time series · to close | PA
  T: When an ETF has moved further from its open than is normal for that time of day, the move reflects a real imbalance (hedging, redemptions, a macro repricing) that keeps going until the close. Small moves are noise and are ignored.
  U: SPY, QQQ, IWM; then sector ETFs, TLT, GLD.
  I: open; bars to T; for each minute m, band(m) = mean over the last 14 sessions of |price(m)/open − 1|.
  R: Check every 30 minutes from 10:00 to 15:30. If price > open × (1 + k × band) go long, if price < open × (1 − k × band) go short, k = 1. Entry V3. Exit when price crosses back over SVWAP (trailing stop), or MOC. At most two entries a day. Size inversely to σd.

[TS7] `etf_opening_range_breakout` — the first minutes set the day's direction | momentum · time series · to close | PB
  T: The first 5-15 minutes absorb the overnight order backlog. The side that wins that auction-like period often keeps control, and stops placed at the range's edge accelerate the break.
  U: QQQ, SPY, IWM, and the volatile ETFs (SMH, XBI, XOP, GDX, KRE).
  I: bars 09:30-09:34 (known 09:35); 14-day average true range from daily bars.
  R: At 09:35, if close(09:34) > open(09:30) go long, if below go short: enter MKT(09:35). Stop at the low (high) of the first 5 minutes; target 10 × the stop distance; else exit MOC.

[TS8] `etf_lunch_drift_fade` — midday moves on thin volume revert | reversal · time series · hours | PC
  T: Between 12:00 and 13:30 volume is lowest and a modest flow moves the price. Moves made then, without a volume increase, are more likely pressure than information and revert as volume returns.
  U: SPY, QQQ, IWM, sector ETFs.
  I: bars 12:00-13:29; RVOL(12:00,13:30).
  R: At 13:30, r = price(13:30)/price(12:00) − 1. If |r| > 1.5 σtod(12:00,13:30) and RVOL(12:00,13:30) < 1.1 and no scheduled release fell in the window, take −sign(r): enter V3(13:30), exit V3(15:00).

[TS9] `etf_morning_vol_shock_afternoon` — a violent, falling morning keeps falling | momentum · time series · hours | PB
  T: Realised volatility far above normal in the first hour, together with a negative return, triggers risk limits, volatility-targeting funds and margin calls that sell through the afternoon. A violent morning with a positive return has no such forced seller.
  U: SPY, QQQ, IWM; sector ETFs as a check.
  I: 1-minute returns 09:30-10:29; the same statistic over 20 sessions.
  R: At 10:30, RV1 = sum of squared 1-minute returns 09:30-10:29, ratio = RV1/median(RV1 over 20 sessions). If ratio > 2.5 and return(open to 10:30) < −0.5 σtod: short V3(10:30), cover V3(15:00). If ratio > 2.5 and the return is positive: no trade (test as a control).

[TS10] `etf_recovery_day_trend` — a reclaimed morning sell-off trends up | momentum · time series · to close | PB
  T: When the index sells off after the open, makes its low before 11:00, and then climbs back above its session VWAP by early afternoon, the sellers are done and those who sold are underinvested. The recovery tends to continue into the close.
  U: SPY, QQQ, IWM, sector ETFs.
  I: bars to 12:59; SVWAP.
  R: At 13:00, require: session low made before 11:00 and at least 1 σtod(open,11:00) below the open; price(13:00) > SVWAP(13:00); price above the open is not required. Long V3(13:00), exit MOC; stop if price falls 0.5 σtod below SVWAP.

[TS11] `etf_stress_reversal` — liquidity provision pays when VIX is high | liquidity provision · time series · hours | PB
  T: Short-horizon reversal is the return to providing liquidity, and it rises when market makers' capital is scarce. In stressed markets, 30-minute index moves overshoot and partly revert within the next 30-60 minutes; in calm markets they do not.
  U: SPY, QQQ, IWM, HYG.
  I: previous VIX close and its 1-year percentile; 30-minute returns.
  R: Only if the previous VIX is above its 80th one-year percentile. At each half hour from 10:30 to 14:30: r = last 30-minute return; if |r| > 2 σtod of that half hour, take −sign(r): enter V3, exit V3 30 minutes later. No trade within 30 minutes after a scheduled release.

[TS12] `etf_minute_dislocation_fade` — fade one-minute air pockets | liquidity provision · time series · minutes | PB
  T: A one-minute move in a liquid ETF many times larger than normal, with no scheduled release, is usually a large order hitting a thin book. Arbitrageurs restore the price within minutes.
  U: all 33 ETFs; expect most events in the less liquid ones (XHB, XRT, OIH, KBE, ITB, MDY).
  I: 1-minute bars; σ1 = median absolute 1-minute return over the last 20 sessions for that half hour; macro calendar.
  R: If |1-minute return| > 6 σ1, not within 10 minutes after a scheduled release, and SPY's same-minute move explains less than half of it (β-adjusted): take the other side MKT at the next minute, exit V3 after 10 minutes. For SPY itself, drop the SPY condition and require that QQQ and IWM did not move as much.

[TS13] `etf_time_of_day_periodicity` — yesterday's same half hour | calendar · time series · hours | PC
  T: Flows that repeat at the same time each day (systematic rebalancing, funds that trade at fixed times) make an ETF's return in a given half hour predict its return in the same half hour on the following days.
  U: SPY, QQQ, IWM, sector ETFs, TLT, GLD.
  I: half-hour returns of the previous 1-20 sessions.
  R: For each half hour h, signal = mean of the same half hour's return over the previous 5 sessions, in σtod units. If |signal| > 0.5, hold sign(signal) over half hour h: V3 at its start and end. For the first and last half hours use MOO entry and MOC exit.

[TS14] `etf_premarket_move_and_open` — how the pre-market move resolves | momentum · time series · minutes | PB
  T: SPY and QQQ trade from 04:00. The part of the overnight move made in the last pre-market hour on rising volume reflects US participants and tends to continue through the first half hour; a move made overnight in thin trade that stalls before the open tends to be faded.
  U: SPY, QQQ, IWM (pre-market bars are dense only in these).
  I: pre-market minute bars 04:00-09:24; previous close.
  R: At 09:25: a = return previous close to 08:30 (overnight part), b = return 08:30 to 09:25 (US pre-market part). If sign(a) = sign(b) and |b| > 0.3 σtod(prev close, open): go with them, MOO, exit V3(10:00). If sign(b) ≠ sign(a) and |b| > 0.3 σ: go with b (the late reversal), same entry and exit.

[TS15] `commodity_bond_settlement_windows` — pressure into futures settlements | calendar · time series · minutes | PC
  T: USO, GLD and TLT track futures with fixed settlement windows (crude oil 14:28-14:30, gold 13:25-13:30, Treasury futures 15:00). Funds that must trade at settlement push the price into the window, and the push reverts afterwards.
  U: USO (and XOP, OIH as followers), GLD (and GDX), TLT.
  I: minute bars around the window.
  R: For USO: r = return 14:00-14:25. If |r| > 1 σtod(14:00,14:25): continuation leg, enter V3(14:25) with sign(r), exit MKT(14:30); reversal leg, enter V3(14:31) against the 14:00-14:30 return, exit V3(15:00). Same design at 13:00-13:30 for GLD and 14:30-15:00 for TLT.

[TS16] `european_close_inflection` — the morning trend ends at 11:30 | calendar · time series · hours | PC
  T: European markets close at 11:30 New York time. European investors who trade US stocks while their market is open stop then, so the morning's flow direction loses a source of pressure and the trend pauses or reverses.
  U: SPY, QQQ, IWM.
  I: bars 09:30-11:29. Account for the weeks when US and European daylight-saving dates differ (the European close is then 12:30).
  R: At 11:30, r = return(open to 11:30). If |r| > 1 σtod(open,11:30): take −sign(r), enter V3(11:30), exit V3(13:00).

[TS17] `credit_etf_slow_momentum` — HYG and LQD digest news slowly | momentum · time series · to close | PB
  T: The bonds inside HYG and LQD trade rarely, and the ETF's own market makers price off stale bond quotes plus hedges. A morning move in HYG is therefore incomplete and continues through the day and into the next open.
  U: HYG, LQD; TLT as a control (Treasuries are liquid, so no effect is expected).
  I: bars to 10:59; previous close.
  R: At 11:00, r = price(11:00)/previous close − 1. If |r| > 1 σtod(prev close, 11:00): position sign(r), enter V3(11:00), exit MOC.

[TS18] `after_shock_day_morning` — the morning after a rout | reversal · time series · hours | PB
  T: After a large down day that closed near its low, margin calls and fund redemptions are met the next morning: selling continues in the first half hour, then stops, and the market bounces from about 10:00.
  U: SPY, QQQ, IWM, sector ETFs.
  I: previous day's return and close location (daily bars); bars to 09:59.
  R: Previous day's return < −1.5 σd and close in the lowest 20% of the day's range. At 10:00, if price(10:00) < open (selling continued): long V3(10:00), exit MOC. If price(10:00) > open: no trade.

[TS19] `pre_fomc_drift_window` — the 24 hours before the FOMC | calendar · time series · overnight | PC
  T: Equities drifted up in the 24 hours before scheduled FOMC announcements, as uncertainty was resolved or risk was avoided until the last moment. With intraday data the window can be cut exactly, and the overnight and intraday parts separated.
  U: SPY, QQQ, IWM; TLT as a contrast.
  I: FOMC calendar (scheduled dates known long in advance); announcement at 14:00 (earlier years 12:30 or 14:15: use the table's time).
  R: Enter V3(14:00) on the day before the announcement, exit V3 five minutes before the announcement time.

[TS20] `smart_money_index` — first half hour against last hour | other · time series · days | PC
  T: The first half hour is dominated by overnight retail orders and reactions to news, the last hour by institutions. A run of days with weak opens and strong closes means institutions are accumulating, and the index rises over the next days; the opposite pattern warns of distribution.
  U: SPY, QQQ, IWM, sector ETFs.
  I: for each past session d: a(d) = return 09:30-10:00, b(d) = return 15:00-16:00 (official close). Known after each close.
  R: S = sum over the last 10 sessions of (b − a), in σd units. At 15:40 (using the first 40 minutes of today's last hour as a proxy, or S through yesterday only): if S > +1 go long MOC, if S < −1 go short MOC; hold 5 sessions or until S changes sign, exit MOC.

[TS21] `breadth_divergence_spy` — the index against its own members | lead-lag · time series · hours | PB
  T: SPY is carried by its largest stocks. When SPY makes a new session high while the share of stocks above their own session VWAP is falling, the move is narrow and fragile; when breadth leads and SPY lags, SPY catches up.
  U: SPY (or QQQ, IWM with the matching subsets: L100 for QQQ-like, S2000 for IWM).
  I: 5-minute panel for L1000: B(t) = share of names with price above SVWAP; A(t) = share with a positive return since the open.
  R: Every 30 minutes from 11:00 to 14:30: if SPY is within 0.1 σd of its session high and B has fallen by more than 10 points from its value when SPY last made a session high at least 30 minutes earlier: short SPY V3, cover V3 after 90 minutes or MOC. Mirror at session lows with rising breadth.

[TS22] `aggregate_flow_exhaustion_spy` — market-wide retail and signed flow extremes | flow · time series · hours | PC
  T: When retail investors across hundreds of stocks sell heavily at the same time, or the market-wide tick-rule flow is at an extreme while the index has stopped moving, the pressure is close to exhausted and the index turns.
  U: SPY, IWM.
  I: needs the per-5-minute trade features (signed tick flow, retail buys and sells) for L1000, aggregated in dollars. A day-level version uses the existing `retail_oib_1530` and `ofi_tick_1530` at 15:30.
  R: Intraday version: every 30 minutes, Z = z-score (against the same clock window over 20 sessions) of aggregate retail net dollar flow over the last hour. If Z < −2 and SPY's last 15-minute return > −0.25 σtod: long SPY V3, exit after 2 hours or MOC. Day version: at 15:30 if aggregate `retail_oib_1530` Z < −2, long SPY V

[TS23] `autocorr_regime_switch` — let yesterday say whether to follow or fade | other · time series · hours | PC
  T: Whether intraday index moves trend or revert depends on who dominates: hedgers who chase (positive autocorrelation) or liquidity providers with ample capital (negative). The regime persists for days, so recent autocorrelation tells which rule to run today.
  U: SPY, QQQ, IWM.
  I: 30-minute returns of the previous 5 sessions (12 intraday pairs a day).
  R: ρ = first-order autocorrelation of 30-minute returns within sessions over the last 5 sessions. At each half hour 10:30-15:00: if ρ > +0.1, position = sign(last 30-minute return); if ρ < −0.1, position = −sign; hold 30 minutes, V3 at both ends; trade only when |last return| > 1 σtod.

[TS24] `trend_day_classifier` — predict the kind of day, then pick the rule | other · time series · to close | PB
  T: Days are either trend days (the close near one extreme, far from the open) or range days. The type is partly predictable before 10:00 from the gap, pre-market volume, yesterday's compression, the macro calendar and the first half hour. Breakout rules should run only on likely trend days and fade rules only on likely range days.
  U: SPY, QQQ, IWM; later single stocks in L300.
  I: known by 10:00: |gap|/σd, pre-market volume ratio, yesterday's range/average true range, an inside-day flag, macro-day flag, previous VIX and its change, first-30-minute range/average true range, RVOL(09:30,10:00), whether the first half hour closed in its top
  R: A score P = number of trend conditions met among: |gap| > 0.75 σd; yesterday's range < 0.7 × average true range; macro release at 08:30 or 10:00; RVOL(09:30,10:00) > 1.3; first half hour closed in its extreme fifth. If P ≥ 3: run TS6 from 10:00 with k = 0.5. If P ≤ 1: run a fade of moves beyond 1.5 σtod from SVWAP back

[TS25] `deep_resting_bids` — stand ready far below the market | liquidity provision · time series · minutes | PB
  T: A few times a year a liquid ETF or stock prints far from fair value for seconds or minutes (a large stop cascade, a stressed open, a single-name air pocket). A resting limit order deep below the market buys from forced sellers and sells back within minutes.
  U: the 33 ETFs and L300 stocks without news.
  I: previous 5-minute VWAP; σtod; minute lows.
  R: From 09:35 to 15:50 keep a buy limit at L = (VWAP of the previous 5 minutes) × (1 − max(1.5%, 8 σ5)), σ5 = median absolute 5-minute return for that half hour; refresh each minute. Cancel for 60 minutes after any news on the name and when SPY has fallen more than 1 σd in 30 minutes (for stocks). Fill is assumed only if 

[TS26] `no_news_gap_fade` — gaps without news fill | reversal · time series · hours | PA
  T: A stock that opens far from its previous close with no news has been moved by thin pre-market trading and by overnight retail orders executed at the open. Market makers set the opening price to be paid for absorbing them, and the price drifts back during the first hours.
  U: L1000 single stocks; S2000 as a variant (larger gaps, larger costs).
  I: gap at the open (first minute); `open_auction_volume` and pre-market volume (known at the open); the no-news flag to 09:35; SPY's and the sector ETF's gap.
  R: Residual gap g = gap − β × SPY gap, in units of the stock's σtod(prev close, open) (overnight volatility). At 09:35, if |g| > 2, no-news, and open-auction volume is below 1.5 × its 20-day median: take −sign(g), enter V3(09:35), exit when half of the gap is retraced or at V3(11:00). β-SPY hedge.

[TS27] `limit_on_open_gap_provision` — provide liquidity in the opening auction | liquidity provision · time series · hours | PA
  T: Instead of chasing a gap after the open, rest limit-on-open orders away from the previous close in stocks without news. They fill only when the auction clears at an extreme price, which is exactly when overnight order imbalances need a counterparty, and the fill costs no spread.
  U: L1000 without news; the 33 ETFs as a control.
  I: previous close; SPY's indicative gap at 09:25 (pre-market bars); the no-news flag at 09:25; σtod(prev close, open).
  R: At 09:25 for each no-news stock set a fair open F = previous close × (1 + β × SPY indicative gap). Place LOO buy at F × (1 − 2σ) and LOO sell at F × (1 + 2σ). If filled, exit V3(10:30); β-SPY hedge from the open (SPY bought or sold MOO in the size implied by fills, which is not known until the open, so hedge V3(09:31) 

[TS28] `heavy_open_auction_drift` — a crowded opening auction marks real information | momentum · time series · hours | PB
  T: When the opening auction is unusually large and the stock gaps, institutions have chosen to trade size at the open, which they do when they have a reason. Their orders are rarely complete at the open, so the move continues for the next 30-60 minutes.
  U: L1000.
  I: `open_auction_volume`, `open_auction_price`, `open_auction_time` (known when the auction prints); 20-day median of auction volume.
  R: At 09:35 (or 2 minutes after `open_auction_time` if later): if open-auction volume > 4 × its 20-day median and |residual gap| > 1σ: position sign(gap), enter V3, exit V3(10:30). β-SPY hedge. Exclude index-rebalance, expiry and Russell reconstitution days (auction volume is mechanical then).

[TS29] `attention_open_overpricing` — yesterday's attention inflates today's open | reversal · time series · to close | PB
  T: Stocks that grabbed retail attention yesterday (extreme return, extreme volume, heavy retail buying) receive a wave of retail buy orders overnight. These execute at the open at inflated prices, and the stock then falls during the day.
  U: all 2,000, with the effect expected mostly in retail-heavy names (high `retail_volume_share`).
  I: yesterday's return, volume ratio, `retail_oib` and `retail_volume_share` (whole-session fields, known at today's open); gap at the open.
  R: Attention score A = average of the cross-sectional ranks of |yesterday's return|/σd, yesterday's volume/20-day median, and yesterday's `retail_volume_share` relative to its own 60-day mean. At 09:25, if A is in the top 3% and the indicative gap is positive: short MOO, cover MOC. β-SPY hedge.

[TS30] `stock_orb_in_play` — opening range breakout in stocks that are in play | momentum · time series · to close | PA
  T: A stock with several times its normal volume in the first minutes has a real imbalance behind it. The direction of the first minutes shows which side is larger, and the imbalance takes hours to clear.
  U: all 2,000, price above $10; each day only names with RVOL(09:30,09:35) in the top 20 of the day and above 3.
  I: bars 09:30-09:34; 14-day average true range; RVOL.
  R: At 09:35, direction = sign(close(09:34) − open(09:30)). Place a stop entry at the first 5 minutes' high (long) or low (short), valid until 10:30. Stop-loss at 10% of the average true range from entry; exit MOC otherwise. Assume 3 bp of slippage on each stop order in L1000 and 8 bp in S2000.

[TS31] `nr7_compression_orb` — breakouts after quiet days | momentum · time series · to close | PB
  T: Volatility clusters, but very narrow days are followed by expansion. After the narrowest day in seven, or an inside day, a break of the opening range is more likely to run because positions built in the quiet period are trapped on the wrong side.
  U: L1000 and the ETFs.
  I: daily highs and lows of the previous 7 sessions; bars 09:30-09:59.
  R: If yesterday's range is the smallest of the last 7 sessions (and optionally inside the day before): place stop entries at the 30-minute opening range's high and low from 10:00, valid to 13:00; first one triggered is taken. Stop at the range's midpoint; exit MOC.

[TS32] `failed_gap_continuation` — a gap that cannot hold keeps failing | momentum · time series · hours | PB
  T: When a stock gaps up, then trades below its opening price and below the low of its first minutes, everyone who bought the open is losing. Their exits push the price towards the previous close, and often through it.
  U: L1000; S2000 as a variant.
  I: gap; bars to the trigger.
  R: Gap up > 1.5σ (overnight units). Between 09:45 and 11:00, the first 1-minute close below min(open auction price, low of 09:30-09:44): short V3; target the previous close (limit); stop above SVWAP; time exit 13:00. Mirror for gaps down.

[TS33] `ten_oclock_exhaustion` — the opening drive ends around 10:00 | reversal · time series · hours | PB
  T: The opening rush of orders is mostly complete within 30-45 minutes, and the 10:00 economic releases mark a natural pause. Stocks with an extreme first-half-hour move and no news have been pushed by order backlog, and retrace part of it between 10:00 and 11:30.
  U: L1000.
  I: bars 09:30-09:59 (the minute-bar return and RVOL; `ofi_tick_first30` exists as a field); the no-news flag to 10:00.
  R: At 10:00, r = price(10:00)/open − 1 minus β × SPY's. If |r| > 2.5 σtod(09:30,10:00), no-news, and the last 10 minutes' volume is below the first 10 minutes' volume (the drive is fading): take −sign(r), enter V3(10:00), exit V3(11:30). β-SPY hedge.

[TS34] `delayed_nyse_open_signal` — a late opening print signals a strained auction | reversal · time series · minutes | PC
  T: NYSE stocks open when the market maker finds a clearing price. A print several minutes after 09:30 means a large imbalance that was hard to match. The opening price is then set to attract the other side, and tends to be an extreme that partly reverts.
  U: NYSE-listed stocks in the 2,000 (`listing_exchange`).
  I: `open_auction_time`, `open_auction_price`, `open_auction_volume` (known at the print); trades on other venues between 09:30 and the print (minute bars).
  R: If `open_auction_time` > 09:32:00 and no-news: d = open auction price / last trade before the auction on other venues − 1, and gap as usual. Take −sign(gap) if |gap| > 1.5σ: enter V3 at the minute after the print, exit 30 minutes later.

[TS35] `premarket_levels_breakout` — the pre-market high and low as triggers | momentum · time series · hours | PC
  T: In stocks active before the open, the pre-market high and low are the prices at which the early participants were willing to stop trading. A break of the pre-market high after the open on volume shows new buyers and runs further; a rejection there traps buyers.
  U: stocks with pre-market volume (04:00-09:29) above 1% of average daily volume; typically 20-80 names a day.
  I: pre-market bars; regular bars to the trigger.
  R: PH, PL = pre-market high and low from bars with at least 500 shares. Between 09:35 and 11:00, the first 1-minute close above PH with that minute's RVOL > 2: long V3; stop at SVWAP; exit V3(12:00). Mirror at PL.

[TS36] `overnight_component_split` — after-hours moves hold, pre-market moves fade | reversal · time series · hours | PB
  T: The overnight return has two parts. The after-hours part (16:00-20:00) usually follows scheduled news such as earnings and is traded by informed participants. The pre-market part (04:00-09:30), without news, is thin and driven by retail orders and European hours, so it reverts after the open.
  U: L1000 with at least 10 pre-market trades.
  I: after-hours and pre-market minute bars; news timestamps.
  R: p = last pre-market trade before 09:25 / last trade before 20:00 the previous evening − 1, less β × SPY's same-window return. If |p| > 1.5 σ(pre-market, own 60-day history) and no news was published 20:00-09:25: take −sign(p), enter MOO, exit V3(10:30).

[TS37] `first30_ofi_followthrough` — the first half hour's signed flow keeps going | flow · time series · to close | PA
  T: Institutions split large orders over the whole day. A strong one-sided signed flow in the first half hour is the start of such an order, and the rest of it arrives over the following hours and moves the price the same way.
  U: L1000 now (ranks 1,001-2,000 when their tick features exist).
  I: `ofi_tick_first30` (trades 09:30-10:00, usable at 10:00); its own 60-day mean and standard deviation; return 09:30-10:00.
  R: At 10:00, z = (ofi_first30 − own mean)/own sd. If |z| > 2: position sign(z), enter V3(10:00), exit MOC. β-SPY hedge. Size ∝ |z| capped at 3.

[TS38] `first30_retail_flow` — retail orders at the open | flow · time series · to close | PB
  T: Retail market orders entered overnight execute in the first minutes, internalised by wholesalers who then hedge. Heavy net retail buying in the first half hour, without news, is absorbed at prices that later drift down as wholesalers lay off inventory; contrarian retail buying of a down open is, on the other hand, mildly informed.
  U: all 2,000 where tick features exist; price above $1 is implied. Sub-penny identification is weaker for stocks with one-cent spreads and many midpoint trades.
  I: **new feature:** retail buy and sell volume 09:30-10:00 by the sub-penny rule (to be built from the trade files, usable at 10:00); return 09:30-10:00.
  R: At 10:00, R = (retail buys − retail sells)/(retail buys + retail sells) over 09:30-10:00, z-scored on the stock's own 60 days. Case A (herding): z > 2 and return since the previous close > +1σ → short V3(10:00), cover MOC. Case B (contrarian): z > 2 and return < −1σ → long V3(10:00), exit MOC.

[TS39] `small_cap_gap_and_fade` — large promotional gaps in small names deflate | reversal · time series · to close | PB
  T: Small stocks that gap up 10% or more on a press release attract retail momentum buyers at the open, while insiders, lenders and the company itself (at-the-market offerings) sell into the strength. The opening price is the day's high more often than chance.
  U: S2000 and the lower half of L1000; price $5-30.
  I: gap; pre-market volume; whether the news is an earnings release (exclude) or other (keep); recent S-3 or 424B filings (a shelf in place, from `filings_events`) known before today.
  R: At 09:25, if the indicative gap > +10%, pre-market volume > 5% of average daily volume, and the news is not earnings, not a takeover (excluded by an 8-K item or a language-model tag): short MOO, cover MOC. No hedge (idiosyncratic).

[TS40] `day_two_runner_fade` — the day after a vertical day | reversal · time series · hours | PC
  T: A stock that rose 20% or more on huge volume draws next-morning buyers who saw it overnight. The morning push is the last buying wave; once it fails, the stock gives back a large part of the previous day's gain.
  U: all 2,000; mostly S2000.
  I: yesterday's return and volume (daily); bars to the trigger.
  R: Yesterday's return > +20% on volume > 5 × median, not a takeover. Today between 09:45 and 11:30: first 5-minute close below SVWAP after the stock traded above yesterday's close → short V3; cover MOC; stop at the session high.

[TS41] `stock_first30_to_last30` — single-stock intraday momentum | momentum · time series · to close | PB
  T: The mechanism of TS1 (late rebalancers, late-informed traders) should also work stock by stock, on the stock's own first-half-hour return net of the market, especially on days with stock-specific news.
  U: L1000.
  I: previous close, bars to 09:59 and to 15:29, β.
  R: At 15:30, e1 = stock return (previous close to 10:00) − β × SPY's. If |e1| > 1.5 σtod (residual, own history): position sign(e1), enter V3(15:30), exit MOC; β-SPY hedge.

[TS42] `morning_trend_afternoon_continuation` — does the morning predict the afternoon? | momentum · time series · hours | PB
  T: Large institutional orders take most of a day. A stock's residual return over the morning (to 12:00), when made on above-normal volume, reflects an order still in progress and should extend from 13:00 to the close.
  U: L1000.
  I: bars 09:30-11:59; RVOL(09:30,12:00); β; no-news flag.
  R: At 12:00, e = residual return open to 12:00 in σtod units. If |e| > 1.5 and RVOL > 1.5: position sign(e), enter V3(12:30) (lunch spreads are near their low), exit MOC. β-SPY hedge.

[TS43] `smooth_vs_jumpy_morning` — gradual moves continue, jumps revert | momentum · time series · hours | PA
  T: A move made in many small steps goes unnoticed and is under-reacted to; it is also how a patient institution trades. A move made in one or two big bars draws attention and overshoots. So the morning's return predicts the afternoon positively when it was smooth and negatively when it was jumpy.
  U: L1000.
  I: 5-minute returns 09:35-12:00 (skip the opening bucket).
  R: At 12:00, r = return 09:35-12:00; ID = sign(r) × (share of 5-minute bars with a negative return − share with a positive return) (information discreteness: low means smooth); also E = |r| / sum of |5-minute returns| (efficiency ratio). If |r| > 1.5 σtod and E > 0.5 (smooth): position sign(r), enter V3(12:30), exit MOC. 

[TS44] `thin_move_reversal` — moves made by few trades revert | liquidity provision · time series · minutes | PA
  T: A 5-minute move several times the normal size, made by few trades and little volume, is one impatient order walking through a thin book. No information arrived, so other participants refill the book and the price returns.
  U: L1000 between 10:00 and 15:30; S2000 as a variant (more events, wider spreads).
  I: 5-minute bars: return, `volume`, `trades`; the same bucket's medians over 20 sessions; no-news flag; SPY and sector ETF returns for the residual.
  R: For a 5-minute bucket ending at T: residual return e (net of β × SPY). If |e| > 4 σ5 (median absolute residual 5-minute return for that half hour), trades in the bucket < 1.5 × the bucket's median, volume < 2 × median, no-news for the last 60 minutes: take −sign(e), enter MKT(T) or a limit at the last price (fill if a 

[TS45] `volume_burst_no_news_drift` — a sudden crowd of trades is information | momentum · time series · hours | PA
  T: A sudden burst of trades and volume many times the normal level, with a price move and no public news, means someone knows or has inferred something. The price adjusts only partly at first and continues for hours, sometimes days, until the news is public.
  U: all 2,000; expected strongest in mid and small caps.
  I: 5-minute volume and trades against the bucket's 20-day medians; no-news flag over the previous 2 hours; residual return.
  R: Trigger at T when, over the last 15 minutes, volume > 8 × and trades > 5 × the same window's median, |residual return| > 3 σtod(15 minutes), no-news, and the market's 15-minute move is under 1 σ. Position sign(return): enter V3(T), exit MOC. β-SPY hedge.

[TS46] `residual_move_reversal` — stock-specific moves without news revert | reversal · time series · hours | PA
  T: When a stock moves against its market and sector over 15-60 minutes and nothing has been published, the likeliest cause is a large order. Its impact decays once the order is finished. The same move with the market is information about the market and does not revert.
  U: L1000, 10:00-15:00.
  I: 5-minute returns of the stock, SPY and the mapped sector ETF; β to both from 60 days of daily returns (or 20 days of 30-minute returns); no-news flag.
  R: Every 30 minutes T from 10:30 to 14:30: e = stock's last-30-minute return − βm × SPY − βs × (sector ETF − SPY). If |e| > 2.5 σtod(residual), no-news for 2 hours: take −sign(e), enter V3(T), exit V3(T+60). Hedge with SPY and the sector ETF.

[TS47] `vwap_distance_reversion` — stretched from the day's VWAP | reversal · time series · hours | PB
  T: Execution algorithms benchmark to the day's VWAP. When the price is far above it, VWAP sellers become aggressive (they are beating their benchmark) and VWAP buyers wait, which pulls the price back. On range days this makes the VWAP a magnet.
  U: L300 and the ETFs (where algorithmic execution dominates).
  I: SVWAP(T); the standard deviation of price around SVWAP so far today (volume-weighted); RVOL of the day so far.
  R: Between 11:00 and 14:30, if price is more than 2.5 volume-weighted standard deviations from SVWAP, the day's RVOL < 1.5 and no-news: take the side towards SVWAP, enter V3, exit with a limit at SVWAP or V3 at 15:30. Stop if the distance reaches 4 standard deviations.

[TS48] `vwap_side_trend_day` — a stock that never revisits its VWAP | momentum · time series · to close | PB
  T: If a stock stays on one side of its session VWAP from the open to late morning, every pullback has been bought: a persistent buyer is at work. Such days tend to end near their extremes.
  U: L1000 and the ETFs.
  I: 5-minute closes and SVWAP from 09:45 to 11:30.
  R: At 11:30, if every 5-minute close since 09:45 is above SVWAP, SVWAP itself is rising, RVOL(09:30,11:30) > 1.2 and the return since the open > 1 σtod: long V3(11:30), exit MOC; stop on a 5-minute close below SVWAP. Mirror for shorts.

[TS49] `prior_day_high_low_break` — breaking yesterday's range | momentum · time series · hours | PB
  T: Yesterday's high and low are the most watched levels in any stock. Stop and breakout orders gather just beyond them, so a break on real volume triggers a burst of orders and marks a shift in the balance of supply and demand that lasts the session.
  U: L1000 and the ETFs.
  I: yesterday's high and low (as traded, adjusted for a split today); bars to the trigger.
  R: From 09:45, the first 5-minute close above yesterday's high with that bucket's RVOL > 2, the stock not gapped above it at the open: long V3; stop at yesterday's high minus 0.25 × average true range; exit MOC. Mirror at the low.

[TS50] `failed_breakout_fade` — a break that does not hold is a trap | reversal · time series · hours | PB
  T: When price pokes above yesterday's high on weak volume and falls back inside within minutes, breakout buyers are trapped and their stops lie just below. The failure sends the price back into the range, often to its other side.
  U: L1000 and the ETFs.
  I: yesterday's high and low; 1-minute bars.
  R: If price trades above yesterday's high by less than 0.3 × average true range, with RVOL of the breaking 5-minute bucket < 1.2, and within 15 minutes a 1-minute bar closes back below yesterday's high: short V3; stop at the session high; target SVWAP; time exit V3 after 2 hours.

[TS51] `multi_day_high_first_touch` — the first touch of a 52-week high | momentum · time series · days | PB
  T: Investors anchor on the 52-week high and are reluctant to buy near it, so good news is under-reacted to there. Intraday, the first approach is often rejected (holders sell at the anchor), but once the stock trades through it on volume the resistance is gone and it drifts up for days.
  U: all 2,000.
  I: the 52-week high of adjusted daily highs through yesterday; today's bars.
  R: Stocks that start the day within 3% of the 52-week high and have not made a new one for at least 20 sessions. First 5-minute close above the old high with RVOL > 1.5: long V3, hold 5 sessions, exit MOC. β-SPY hedge.

[TS52] `round_number_cross` — whole-dollar barriers | momentum · time series · minutes | PC
  T: Limit orders cluster at round prices ($50.00, $100.00) and buyers act just below them. The cluster stalls the price at the first approach; once it is consumed, stop orders just beyond add momentum for a few minutes.
  U: L300, price above $20; levels are multiples of $10 (and of $5 below $50), $100 levels weighted more.
  I: 1-minute bars; the level must not have been crossed in the last 5 sessions.
  R: When a 1-minute bar closes above a level that it opened below, with the bar's volume > 2 × the bucket's median: long MKT, exit V3 after 15 minutes. Mirror below. Reversal variant: price reaches within 3 cents of the level from below and the next two bars close lower → short for 15 minutes.

[TS53] `stop_run_spring` — a brief break of the day's low that is bought back | reversal · time series · hours | PB
  T: After a long sideways stretch, resting stop orders pile up just below the session low. A dip that takes them out and is reclaimed within minutes has removed the weak holders; the buyers who absorbed the stops were patient and large, and the price rises afterwards.
  U: L1000 and the ETFs.
  I: 1- and 5-minute bars.
  R: Session low L was set at least 90 minutes ago and price has stayed within 1.5 σtod of it since. If price trades below L by 0.1-0.5 × average true range and a 5-minute bar then closes back above L within 10 minutes, with the flush bar's RVOL > 2: long V3; stop at the flush low; exit V3 after 2 hours or MOC.

[TS54] `midday_compression_breakout` — a tight midday range resolves in the afternoon | momentum · time series · to close | PB
  T: A very narrow range through the middle of the day means buyers and sellers are balanced and waiting. When afternoon volume returns, the first decisive break of that range shows which side has more to do before the close.
  U: L1000 and the ETFs.
  I: bars 11:30-13:59.
  R: Range R = high − low over 11:30-14:00. If R < 0.5 × the median of the same window's range over 20 sessions: from 14:00, on the first 5-minute close outside the range with bucket RVOL > 1.5: enter V3 in that direction; stop at the range midpoint; exit MOC.

[TS55] `daily_range_exhaustion` — a stock that has used up its range | reversal · time series · hours | PB
  T: A stock that has already travelled well beyond its normal daily range by midday, without news, has exhausted the order that drove it, and intraday traders take profits. The afternoon retraces part of the move.
  U: L1000.
  I: session high and low to 12:30; 20-day average true range; no-news flag.
  R: At 12:30, if (high − low) > 1.8 × average true range, price is within the extreme 20% of the day's range in the direction of the move, no-news, and the last 30 minutes' volume is below the session's average pace: take the opposite side V3(12:30), exit V3(15:00). β-SPY hedge.

[TS56] `climax_volume_reversal` — the day's biggest volume at a new extreme | reversal · time series · hours | PB
  T: An accelerating move that ends in the highest-volume bar of the day at a new extreme is the last impatient buyers meeting large patient sellers. After such a climax the price falls back.
  U: L1000.
  I: 5-minute bars after 10:00.
  R: A bucket ending at T qualifies if: it makes a new session high; its volume is the largest of the session excluding the first 15 minutes and > 4 × the bucket median; the previous three 5-minute returns are all positive and rising in size; and the bucket closes in the lower half of its own range. Short V3(T), cover V3(T+

[TS57] `churn_bar_breakout` — heavy volume with no progress | momentum · time series · minutes | PC
  T: Very high volume in a very narrow price range means a large passive order is absorbing everything at that level. When the level finally gives way, the passive order is done and the aggressive side moves the price quickly; if it holds, the aggressors give up and the price turns.
  U: L300 (enough volume for the ratio to mean something).
  I: 5-minute volume and range.
  R: Churn = two consecutive 5-minute buckets with volume > 3 × median and combined range < 0.5 × the bucket's median range. Mark the churn zone's high and low. Within the next 30 minutes, on the first 1-minute close outside the zone: enter MKT in that direction, exit V3 after 30 minutes.

[TS58] `stock_lunch_drift_fade` — thin midday moves in single stocks | reversal · time series · hours | PC
  T: As for TS8, in single names: a residual move between 12:00 and 13:30 on below-normal volume and no news is one participant in an empty room, and it reverts when volume returns after 14:00.
  U: L1000.
  I: bars 12:00-13:29; residual to SPY; no-news flag.
  R: At 13:30, e = residual return 12:00-13:30. If |e| > 2 σtod(residual, 12:00-13:30), RVOL(12:00,13:30) < 1 and no-news: take −sign(e), enter V3(13:30), exit V3(15:00).

[TS59] `dip_resilience` — stocks that shrug off a market dip | momentum · time series · hours | PB
  T: When the market drops sharply within the session, stocks that fall much less than their beta implies, or recover first, have buyers waiting. Once the market stabilises these stocks lead; stocks that fell more than beta implies have sellers using any liquidity.
  U: L1000; trigger from SPY.
  I: SPY 30-minute return; each stock's return over the same window; β.
  R: Trigger at T (10:30-14:30) when SPY's last 30-minute return < −2 σtod. For each stock e = its return − β × SPY's over the window, in own residual σ units. Long stocks with e > +1.5, short those with e < −1.5; enter V3(T+15) (after the dip has paused: SPY's last 5-minute return ≥ 0), exit MOC. Dollar-neutral, β-neutral.

[TS60] `ssr_trigger_bounce` — the short-sale price test switches on | reversal · time series · to close | PA
  T: When a stock falls 10% below its previous close, SEC Rule 201 allows short sales only above the best bid for the rest of that day and the next day. Aggressive short selling is removed exactly when the stock is most oversold, so the fall slows and partly reverses.
  U: all 2,000.
  I: previous close adjusted for today's split or dividend; 1-minute lows (the trigger is the first trade at or below 0.90 × previous close; with minute bars, the first bar whose low is at or below it).
  R: At the first minute T (after 09:35) in which low ≤ 0.90 × previous close and the stock opened above that level: long V3(T+2), exit MOC. β-SPY hedge. Separate no-news from news.

[TS61] `luld_pause_resumption` — after a trading pause | reversal · time series · minutes | PC
  T: A limit-up-limit-down pause halts a stock for 5 minutes after an extreme move. Pauses without news are mostly liquidity events, and the reopening auction brings in the other side, so the price retraces; pauses with news resume in the direction of the move.
  U: all 2,000 from 2013 (the plan was phased in during 2013).
  I: we have no halt flags. Proxy: a stock that normally trades every minute has no bar for at least 5 consecutive minutes right after a move beyond 5% in under 5 minutes (the band is 5% for the large index names and 10% for other stocks above $3, and doubles in th
  R: At the first bar after the gap (T): if no-news: take the side against the pre-pause move, enter MKT(T+1), exit V3 after 30 minutes. With news: follow.

[TS62] `squeeze_day_continuation` — a short squeeze feeds on itself during the day | momentum · time series · to close | PB
  T: In a heavily shorted stock, a sharp morning rise on volume forces shorts to cover through risk limits and margin calls, and covering continues to the close because losses are marked then. The rise reverses over the following days once covering ends.
  U: stocks with short interest above 15% of float (2018 on), or, before 2018, a 20-day average short-volume ratio in the top decile.
  I: short interest (known with its publication lag), short volume (previous session); bars to 11:00.
  R: At 11:00, if the return since the previous close > +2σd and RVOL(09:30,11:00) > 2.5: long V3(11:00), exit MOC. Then short MOC and cover 3 sessions later MOC (reversal leg). β-SPY hedge.

[TS63] `opex_strike_pinning` — pinned to the strike on expiry Friday | reversal · time series · to close | PB
  T: On option expiry days, hedging by holders of long option positions pushes an optionable stock towards the nearest strike in the last hours. Moves away from a nearby strike in the afternoon tend to be pulled back.
  U: L300 on monthly expiry Fridays (and weekly expiries as a variant for L100, where weeklies exist).
  I: expiry calendar; price at 14:00; strike grid: multiples of $5 for prices above $50 and $2.50 or $1 below (take $5 and $10 multiples as the safe set).
  R: At 14:00, K = nearest $5 multiple. If |price − K|/price is between 0.3% and 1.0%: take the side towards K, enter V3(14:00), exit MOC, or with a limit at K. β-SPY hedge.

[TS64] `liquidity_drought_reversal` — buy when the market for a stock has dried up | liquidity provision · time series · hours | PB
  T: After a sharp fall, liquidity in a stock can vanish: spreads widen and each trade moves the price more. The price then includes a discount for illiquidity that disappears within hours as market makers return. Buying when measured illiquidity spikes earns that discount.
  U: L1000.
  I: an intraday illiquidity measure per 30 minutes: ILL = sum of |5-minute return| / dollar volume (Amihud form) relative to the same half hour's 20-day median; optionally the Abdi-Ranaldo spread inputs in the 5-minute panel, or quoted spreads from the NBBO build.
  R: At each half hour 10:30-14:30: if the stock's residual return over the last 60 minutes < −2 σtod, ILL ratio > 3, and no-news: long with a limit at the last trade price (fill if traded through within 5 minutes; else cancel), exit V3 after 90 minutes. β-SPY hedge.

[TS65] `impact_asymmetry_resilience` — which way does the stock move more easily? | flow · time series · hours | PC
  T: If, over the morning, a unit of buying volume moves the price up more than a unit of selling volume moves it down, the offer side is thin and the bid side deep: patient buyers are present. The stock should rise in the afternoon as that hidden demand keeps absorbing sellers.
  U: L300.
  I: 1-minute bars 09:45-12:30: for up minutes, λ+ = sum of returns / sum of dollar volume; for down minutes, λ− likewise.
  R: At 12:30, A = log(λ+/λ−), z-scored against the stock's own 60 days. If z > 2: long V3(12:30); if z < −2: short; exit MOC. β-SPY hedge.

[TS66] `variance_ratio_mode_select` — some stocks trend, some revert | other · time series · hours | PC
  T: Stocks differ persistently in whether their intraday moves trend or revert: it depends on who trades them (momentum-chasing retail and hedgers against dealers with inventory). A stock's recent variance ratio tells which rule fits it.
  U: L1000.
  I: residual 5-minute and 30-minute returns over the previous 20 sessions (10:00-15:30 only): VR = variance(30-minute)/(6 × variance(5-minute)).
  R: Each day, for stocks with VR in their own top quintile of the cross-section (trending) apply TS42's continuation rule; for the bottom quintile (reverting) apply TS46's reversal rule. Compare with applying each rule to the wrong group.

[TS67] `metaorder_persistence_join` — detect a working institutional order and join it | flow · time series · hours | PA
  T: A large order is sliced over hours and leaves a footprint: signed flow of the same sign in most 5-minute buckets, volume above normal, and a steady drift. While the footprint continues, so does the drift, because the order's remaining quantity still has to trade.
  U: L1000.
  I: 5-minute `buy_vol`, `sell_vol` (new build), volume, price.
  R: At T (every 15 minutes, 10:30-14:30), over the last 60 minutes: share of buckets with positive imbalance ≥ 10 of 12; cumulative imbalance/volume > its own 95th percentile for that clock window over 60 days; RVOL > 1.3; price move so far same-signed. Enter V3(T) with the flow. Exit at the first T' where the last 30 minu

[TS68] `flow_price_divergence` — aggressive buying that cannot lift the price | flow · time series · hours | PA
  T: When aggressive buyers dominate the tape but the price does not rise, a larger patient seller is supplying them with limit orders. Patient size usually belongs to an institution with a view; when the aggressive buyers tire, the price falls. The price follows the passive side.
  U: L1000.
  I: 5-minute signed flow (new build); for a day-level version, the existing `ofi_tick_1530` and return to 15:30.
  R: At T, over the last 90 minutes: imbalance/volume z-score (own history, same clock window) > +2 and residual return < −0.25 σtod → short V3(T); mirror for selling without a fall → long. Exit V3(T+120) or MOC. β-SPY hedge.

[TS69] `metaorder_end_reversal` — when the big order stops, part of its impact decays | reversal · time series · hours | PB
  T: The price impact of a large order is partly temporary. When a long run of one-sided flow stops abruptly, the temporary part decays over the next hour or two.
  U: L1000.
  I: as TS67.
  R: A run is detected as in TS67 and lasted at least 90 minutes with a residual price move > 2 σtod. End of run at T: the last 15 minutes' imbalance is within ±0.5 standard deviations of zero and volume has dropped below 0.7 × the run's average pace. Take the side against the run: enter V3(T), exit V3(T+90) or MOC.

[TS70] `iso_sweep_flow` — intermarket sweeps mark urgent, informed traders | flow · time series · hours | PB
  T: An intermarket sweep order takes liquidity on several exchanges at once, paying up for immediacy. Traders use them when they believe the price is about to move. A burst of signed sweep volume therefore predicts the next minutes to hours better than ordinary signed flow.
  U: L1000.
  I: `iso_buy_vol`, `iso_sell_vol` per 5 minutes (new build; the sweep condition code is on the trade record).
  R: At T: S = (iso buys − iso sells) over the last 15 minutes / average 15-minute volume for that clock window. If |S| is above its own 99th percentile (60 days) and the sweep share of volume is above twice its norm: position sign(S), enter V3(T), exit V3(T+60). β-SPY hedge.

[TS71] `block_print_asymmetry` — block sales are pressure, block buys are information | flow · time series · hours | PB
  T: Institutions sell blocks for many reasons (redemptions, rebalancing) but buy blocks mostly on a view. Hence prices recover after block sales and hold or rise after block purchases.
  U: L1000; blocks ≥ max(10,000 shares, $200,000) and ≥ 0.5% of average daily volume.
  I: block trades with time, size, tick sign and venue type (new build; a block's time is the SIP time, but **TRF prints may be reported up to 10 seconds late, and some late-reported blocks carry a late or out-of-sequence condition**: exclude those).
  R: At a block printing below the previous trade price (a sale) by more than 2 × the typical half-spread, no-news: long MKT at the next minute, exit V3 after 60 minutes. At a block printing above (a purchase): long as well, exit MOC (information). β-SPY hedge.

[TS72] `trf_share_move_quality` — who made the move: retail venues or lit markets? | flow · time series · hours | PB
  T: Off-exchange volume is mostly retail and other uninformed flow that wholesalers are happy to trade against; informed and urgent institutional orders go to lit exchanges. A price move made while the off-exchange share is unusually high is noise that reverts; a move made on lit volume continues.
  U: L1000.
  I: `trf_vol` and total volume per 5 minutes (new build); the day-level `trf_volume_share_1530` exists for a 15:30 version.
  R: At T, for the last 30 minutes: e = residual return, q = TRF share minus its own norm for that clock window (60 days), in standard deviations. If |e| > 2 σtod and q > +1.5: take −sign(e), exit V3(T+60). If |e| > 2 σtod and q < −1.5: take sign(e), exit V3(T+60).

[TS73] `odd_lot_slicing_signal` — odd lots as the footprint of algorithms | flow · time series · hours | PC
  T: Informed algorithmic traders slice orders into odd lots, which were hidden from the tape before December 2013 and are still ignored by many. A rise in the odd-lot share of trades together with one-sided flow marks stealth trading, and the price follows it.
  U: L1000, price above $50 (odd lots matter most in high-priced stocks); 2014-2023.
  I: `odd_n`, `n_trades`, signed flow per 5 minutes (new build; odd lots are not price-eligible, so sign them by comparing their price with the last price-eligible trade).
  R: At T, last 30 minutes: odd-lot share of trades above its own 95th percentile for that window, and odd-lot signed imbalance |z| > 2: position sign(imbalance), enter V3, exit V3(T+60).

[TS74] `mean_trade_size_arrival` — an institution arrives | flow · time series · hours | PC
  T: A sudden rise in average trade size on lit venues, with volume, means a large trader has started working an order in bigger clips. The direction of the flow at that moment predicts the next hours and days.
  U: L1000.
  I: `mean_size`, `max_size`, lit volume, signed flow per 5 minutes (new build).
  R: At T, last 30 minutes: lit mean trade size > 2.5 × its norm for that window, RVOL > 2, signed imbalance |z| > 1.5: position sign(imbalance), enter V3, exit MOC. β-SPY hedge.

[TS75] `retail_contrarian_follow` — retail buying of dips is mildly right | flow · time series · days | PB
  T: Retail marketable orders are contrarian on average and, across stocks, predict returns over the next days. A stock falling intraday while retail buys it heavily is being supplied with liquidity by retail investors, and they are paid for it.
  U: all 2,000 with tick features.
  I: `retail_oib_1530`, `retail_buy_volume_1530`, `retail_sell_volume_1530` (existing, usable at 15:30), return to 15:30.
  R: At 15:30: z = `retail_oib_1530` against the stock's own 60-day history; if z > 2, retail volume share is above its norm and the day's residual return to 15:30 < −1 σd: long MOC, hold 5 sessions, exit MOC. Mirror: retail selling into a rally → short.

[TS76] `retail_herding_spike_fade` — a retail buying frenzy marks a local top | reversal · time series · days | PA
  T: When retail buying in a stock explodes relative to its own history while the price spikes, attention-driven buyers are herding. Such episodes are followed by negative returns over the next days as the attention fades and no new buyers come.
  U: all 2,000 with tick features; mostly mid and small caps.
  I: `retail_buy_volume_1530`, `retail_volume_share_1530`-type fields, return to 15:30 (existing fields).
  R: At 15:30: retail buy volume > 5 × its 60-day median for the 09:30-15:30 window, `retail_oib_1530` > 0, and return since the previous close > +2 σd: short MOC, cover 5 sessions later MOC. β-SPY hedge.

[TS77] `retail_oib_1530_into_close` — retail flow and the last half hour | flow · time series · to close | PB
  T: Retail orders are internalised by wholesalers, who end the day holding the opposite inventory and reduce it before or at the close. Heavy net retail buying through the day therefore means wholesaler buying (to cover their short inventory) late in the session and at the auction.
  U: all 2,000 with tick features.
  I: `retail_oib_1530` and retail dollar volume to 15:30 as a share of the stock's average daily dollar volume (existing fields).
  R: At 15:30: N = (retail buys − retail sells to 15:30) in dollars / 20-day average daily dollar volume. If |N| is in its own top 2% (60 days): position sign(N), enter V3(15:30), exit MOC.

[TS78] `late_flow_into_close` — the 15:00-15:30 signed flow carries into the close | flow · time series · to close | PA
  T: Orders that must finish today become aggressive after 15:00. One-sided signed flow in 15:00-15:30 shows there is quantity left to trade, and the remainder goes into the last half hour and the closing auction.
  U: L1000 now; all 2,000 when tick features are complete.
  I: `ofi_tick_1500_1530` (existing, usable at 15:30); volume 15:00-15:30 from bars.
  R: At 15:30: z = `ofi_tick_1500_1530` against own 60-day history; if |z| > 2 and RVOL(15:00,15:30) > 1.3: position sign(z), enter V3(15:30), exit MOC. β-SPY hedge.

[TS79] `day_flow_price_gap_at_1530` — the day's flow that the price has not followed | flow · time series · overnight | PB
  T: TS68 at the daily scale: by 15:30, if the day's signed flow is strongly one way and the price has not moved accordingly, the passive side is the stronger hand, and the price moves its way into the close and the next day.
  U: L1000.
  I: `ofi_tick_1530`, return open to 15:30 (`last_1530`), existing fields.
  R: Per stock, from the previous 60 sessions, fit return(open to 15:30) = a + λ × `ofi_tick_1530`. At 15:30, u = today's residual in its standard deviations. If u < −2 (price weaker than flow implies): short MOC, cover MOO; if u > +2: long MOC, sell MOO. β-SPY hedge.

[TS80] `qct_print_surge` — option-linked stock prints as a tell | other · time series · days | PC
  T: Qualified contingent trades are stock legs of option packages. A surge in such volume means large option positions are being opened with stock hedges. Big option trades precede volatility and, when the stock leg is signed, show which way the option buyer leans (a stock sale hedges a call purchase).
  U: L1000 (optionable names).
  I: `qct_vol` per 5 minutes and its tick sign (new build; condition code to confirm).
  R: At 15:30: Q = contingent-trade volume today / its 60-day median. If Q > 10 and the signed contingent volume is mostly sales (below the last trade): long MOC (the option side is likely call buying or put selling), hold 3 sessions; mostly purchases: short MOC. Separately, a non-directional use: Q > 10 as a volatility fla

[TS81] `ofi_minute_momentum` — next-minute prediction from signed flow | flow · time series · minutes | PC
  T: Signed order flow is positively autocorrelated at the scale of minutes, and prices respond to flow, so the last minutes' imbalance predicts the next minute's return. The effect is known and small, below the spread for marketable orders.
  U: L100 and SPY/QQQ, where the spread is 1 bp or less.
  I: 1-minute signed flow (a finer build than the 5-minute one).
  R: Each minute, I = signed volume of the last 3 minutes / average 3-minute volume. If |I| > its 97.5th percentile: position sign(I) for 5 minutes. Entry with a limit at the near touch (join the bid when buying), fill if a later trade prints through the limit within 1 minute; exit V3.

[TS82] `queue_imbalance_tilt` — the quote's size imbalance predicts the next tick | flow · time series · minutes | PB
  T: In stocks whose spread is one tick, the next price change is strongly predicted by the sizes at the best bid and offer: a large bid and small offer means the offer is about to be taken out. It is the best-documented very-short-horizon predictor.
  U: tick-constrained names in L300 (price under about $30 with a one-cent spread most of the time) and SPY, QQQ, IWM, XLF.
  I: **needs the NBBO build:** bid and ask size and price sampled each second, or averaged per minute.
  R: Each minute T: QI = time-weighted (bid size − ask size)/(bid size + ask size) over the last 60 seconds. If QI > 0.6 for two consecutive minutes: buy with a limit at the bid (fill judged by trades through the bid, or at the bid after the displayed size has traded), exit V3 after 5 minutes or with a limit at the offer. M

[TS83] `spread_widening_alert` — market makers step back before a move | other · time series · hours | PC
  T: Market makers widen quotes and cut size when they sense informed flow, often before the price has moved. An abnormal widening without news predicts a volatility burst, and the side on which depth disappears shows the direction.
  U: L1000.
  I: **needs the NBBO build:** per minute, time-weighted quoted spread, bid depth, ask depth.
  R: At T: spread over the last 10 minutes > 2.5 × its norm for that clock window, price change over those minutes < 1 σ, no-news. Direction = side with the larger fall in depth (ask depth collapses → long). Enter with a limit at the midpoint (fill if a trade prints at or through it within 3 minutes), exit V3 after 60 minut

[TS84] `high_volume_morning_premium` — a volume shock without a price move | other · time series · days | PB
  T: A stock that trades several times its normal volume in the first hour without a large price change has become visible to more investors. Visibility widens the set of potential buyers (who can buy anything) more than sellers (who must own it), and the price rises over the following days.
  U: all 2,000.
  I: RVOL(09:30,10:30); residual return to 10:30; no earnings today.
  R: At 10:30: RVOL(09:30,10:30) > 4, |residual return since the previous close| < 1 σd, not an earnings day, not an index-rebalance day: long V3(10:30), hold 5 sessions, exit MOC. β-SPY hedge.

[TS85] `stock_rest_of_day_to_close` — single-stock hedging pressure into the close | momentum · time series · to close | PB
  T: TS2 in single names: stocks with large option markets and leveraged single-stock or sector products see hedgers trade in the direction of a large daily move before the close. In addition, funds facing same-day flows trade their winners and losers at the close.
  U: L300.
  I: return previous close to 15:30; residual to SPY.
  R: At 15:30: z = residual day return/σd(residual). If |z| > 2: position sign(z), enter V3(15:30), exit MOC; β-SPY hedge.

[TS86] `retail_day_trader_unwind` — day traders must be flat by the close | reversal · time series · to close | PB
  T: In stocks where retail and day-trading activity is a large share of today's volume, the day's momentum buyers do not hold overnight. Their exits in the last half hour push an intraday winner down; in institution-dominated names there is no such unwind.
  U: all 2,000 with tick features; price above $5.
  I: `retail_volume_share` to 15:30 (from the `_1530` retail fields and `volume_1530`), its own 60-day norm; return open to 15:30; RVOL of the day.
  R: At 15:30: retail share today > own norm + 2 standard deviations, RVOL(09:30,15:30) > 2, return open to 15:30 > +2 σd: short V3(15:30), cover MOC. Mirror for intraday losers (weaker: retail is long-biased).

[TS87] `short_cover_into_close` — short sellers reduce before the night | flow · time series · to close | PB
  T: Short positions cost more overnight (lending fees accrue, margin is higher, gap risk is unhedged), so intraday short sellers and arbitrageurs cut positions before the close. Heavily shorted stocks therefore tend to rise in the last half hour, most on days when they were shorted heavily.
  U: L1000 names in the top decile of short interest/float (2018 on), or of the 5-day average short-volume ratio (earlier years).
  I: short interest (publication lag), daily short volume (previous session), return to 15:30.
  R: At 15:30: for qualifying names, if the return open to 15:30 < −1 σd (shorts are winning today and have gains to lock): long V3(15:30), exit MOC; β-SPY hedge.

[TS88] `limit_on_close_provision` — provide liquidity in the closing auction | liquidity provision · time series · overnight | PA
  T: Closing-auction imbalances from index funds and ETFs push the closing price away from where the stock was trading minutes earlier, and the dislocation reverts by the next morning. A limit-on-close order placed away from the 15:40 price fills only when the auction is dislocated, and costs no spread.
  U: L1000 without news since 15:00.
  I: price at 15:39 (P); σtod(15:40, close) per stock; SPY price at 15:39.
  R: At 15:40 place LOC buy at P × (1 − 2.5σ) and LOC sell at P × (1 + 2.5σ), σ = the stock's median absolute 15:40-to-close return. The limits cannot be adjusted for the market's move after 15:40, so fills on days when SPY moved more than 1 σ in the same direction after 15:40 are flagged (and hedged after hours in SPY in a

[TS89] `closing_auction_dislocation_reversal` — the auction price against the last trades | reversal · time series · overnight | PA
  T: The same effect measured after the fact: when the official close differs from the volume-weighted price of the last continuous minutes by much more than usual, the difference is auction pressure and reverts by the next day.
  U: L1000; NYSE names through `close_auction_price`, Nasdaq through the 16:00 bar or the same field.
  I: `close_auction_price`, `close_auction_volume`, `close_auction_share`, and the VWAP of 15:55-15:59 from minute bars. The card says these are "known the next session"; physically they are public seconds after 16:00, so an after-hours entry is legitimate if the b
  R: d = close auction price / VWAP(15:55-15:59) − 1, in units of its own 60-day standard deviation. If |d| > 3 and the auction volume is above its norm: take −sign(d). Entry (main): after hours V3(16:05-16:15) where volume allows (L300), exit MOO. Entry (fallback): MOO next day, exit V3(10:30).

[TS90] `intraday_loser_overnight_bounce` — the night repairs the day | reversal · time series · overnight | PA
  T: Intraday and overnight returns of the same stock are negatively related: stocks pushed down during the day by institutional selling recover overnight when that selling stops and retail and overseas buyers set the opening price.
  U: L1000.
  I: open, price at 15:39; no-news flag for the day; β.
  R: At 15:40: e = residual return open to 15:39 in σtod units. If e < −2.5 and no-news all day: long MOC, sell MOO. Mirror: e > +2.5 → short MOC, cover MOO. β-SPY hedge at the same auctions.

[TS91] `strong_close_overnight_continuation` — a close at the high on volume | momentum · time series · overnight | PB
  T: A stock finishing at its day's high on heavy volume, after a wide-range up day, has unfilled demand. Those who missed it place orders overnight, so the next open is higher; the excess then fades during the day.
  U: all 2,000.
  I: bars to 15:39: session high and low, RVOL(09:30,15:40), return since the previous close.
  R: At 15:40: price within the top 5% of the session's range, return > +2 σd, RVOL > 2: long MOC, sell MOO. Then (second leg) short MOO, cover MOC if the gap is positive.

[TS92] `overnight_persistence` — stocks with a habit of rising overnight | other · time series · overnight | PA
  T: Each stock has a clientele that tends to trade it at the open or overnight and another that trades it during the day. Their pressures persist for months: stocks that have earned their returns overnight keep doing so, and keep giving it back during the day.
  U: all 2,000 and the ETFs.
  I: daily overnight (previous close to open) and intraday (open to close) returns over the previous 60 sessions, with open = `open_auction_price` where it exists.
  R: Each day at 15:40: D = mean overnight return − mean intraday return over the last 60 sessions, divided by its standard error. If D > 2: long MOC, sell MOO, every night while D > 1. If D < −2: short MOC, cover MOO. β-SPY hedge at the same auctions.

[TS93] `intraday_persistence` — stocks that rise during the day keep rising during the day | other · time series · to close | PB
  T: The other half of the tug of war: a stock bought persistently by institutions during trading hours shows positive open-to-close returns day after day, while its overnight returns are flat or negative.
  U: all 2,000.
  I: as TS92.
  R: At 09:25: I = mean intraday return over the last 60 sessions / its standard error. If I > 2: long MOO, sell MOC. If I < −2: short MOO, cover MOC. β-SPY hedge.

[TS94] `beta_night_day` — high-beta stocks earn their premium at night | other · cross-sectional · overnight | PB
  T: The market's risk premium has been earned overnight, and high-beta stocks earn more of it then, while during the day high-beta stocks underperform (the security market line slopes up at night and down by day).
  U: L1000.
  I: β from the daily library (previous session).
  R: Each day: at MOC go long the top β quintile and short the bottom quintile (dollar-neutral, so net β positive), close MOO. At MOO take the reverse position, close MOC.

[TS95] `reversal_leg_timing` — when does daily reversal pay: at night or by day? | reversal · cross-sectional · overnight | PB
  T: The 5-day reversal effect is compensation for liquidity provision. If the pressure comes from institutions selling during the day, losers should recover overnight and at the open; if it comes from retail panic at the open, they recover intraday. Knowing which leg pays halves the holding risk.
  U: L1000.
  I: residual 5-day return through yesterday's close (daily library); for the same-day version, through today's 15:39 price.
  R: Each day rank on the 5-day industry-adjusted return (to 15:39 today). Long the bottom decile, short the top decile. Leg N: enter MOC, exit MOO. Leg D: enter MOO next day, exit MOC. Report both.

[TS96] `capitulation_morning_after` — the forced-selling open and the bounce after it | reversal · time series · hours | PB
  T: After a stock collapses on heavy volume and closes at its low, holders with margin calls and funds with stop rules sell at the next open. That last wave ends within the first half hour, and the stock bounces from there.
  U: all 2,000.
  I: yesterday's daily bar (return, volume, close location); today's bars to 10:00.
  R: Yesterday: return < −3 σd, volume > 3 × median, close in the lowest 10% of the range. Today at 10:00: if price(10:00) < yesterday's close and the 09:45-10:00 return ≥ 0 (selling has paused): long V3(10:00), exit MOC; stop at the session low. β-SPY hedge.

[TS97] `confirmed_reversal_entry` — buy the oversold stock only once it turns | reversal · time series · days | PB
  T: Daily reversal strategies buy falling stocks blindly and are hurt by the ones that keep falling on real news. Waiting for an intraday sign that buyers have returned (the stock reclaims its session VWAP and the previous day's close) gives up a little of the bounce and avoids most of the knives.
  U: L1000.
  I: 5-day residual return through yesterday; today's bars.
  R: Candidates: bottom 5% of the 5-day residual return, no earnings in the window. Today, the first time after 10:30 that a 5-minute close is above both SVWAP and yesterday's close: long V3; hold 3 sessions, exit MOC. If no trigger by 15:00, no trade today (stay a candidate tomorrow if still in the bottom 5%).

[TS98] `time_of_day_periodicity_stock` — the same half hour, day after day | calendar · cross-sectional · hours | PB
  T: Funds that trade the same stocks at the same time on successive days (to spread an order over a week, or because flows arrive on a schedule) make a stock's return in a given half hour predict its return in that half hour on the next days.
  U: L1000.
  I: half-hour returns of the previous 20 sessions; for the last half hour, the 15:30 price to the official close.
  R: Last half hour: at 15:30, s = mean of the stock's 15:30-to-close return over the last 10 sessions, minus the cross-sectional mean. Long the top decile, short the bottom: enter V3(15:30), exit MOC. First half hour: enter MOO, exit V3(10:00), signal from the last 10 sessions' open-to-10:00 returns.

[TS99] `signed_jump_reversal` — yesterday's jumps are overdone | reversal · cross-sectional · days | PB
  T: Returns that arrive as intraday jumps draw attention and overshoot. Stocks whose recent returns came mostly from positive jumps (high relative signed jump variation, or high realised skewness) underperform over the next days; those with negative jumps outperform.
  U: all 2,000.
  I: 5-minute returns of the current session to 15:30 and of the previous 4 sessions.
  R: RSJ = (sum of squared positive 5-minute returns − sum of squared negative ones) / sum of all squared returns, averaged over 5 sessions (today's to 15:30). At 15:40 rank: short the top decile, long the bottom, enter MOC, hold 5 sessions, rebalance a fifth each day. Industry-neutral.

[TS100] `tick_constrained_market_making` — earn the spread where the tick is large | liquidity provision · time series · minutes | PB
  T: In liquid stocks priced under about $20, the one-cent tick is 5 bp or more of the price: far above the cost of providing liquidity. Buying at the bid and selling at the offer earns it, if adverse selection can be kept down by quoting only when the short-term signals are neutral or favourable.
  U: L1000 names with price $5-20 and a spread of one tick more than 90% of the time (from the NBBO sample).
  I: NBBO build (bid, ask, sizes per second or minute) and trades.
  R: Between 10:00 and 15:30, when no news in the last hour, the last 5-minute |return| < 1 σ5 and (if available) queue imbalance QI ≥ 0: post a buy at the bid. Fill rule (conservative): filled only when a trade prints below the bid price, or when cumulative volume at the bid after posting exceeds the displayed size at post

[TS101] `limit_ladder_fade` — resting bids below a calm stock | liquidity provision · time series · hours | PB
  T: Instead of reacting to a completed move (TS44, TS46), rest buy limits a fixed number of volatility units below the stock's recent average in names with no news. They fill only on sharp dips, at better prices than a marketable reaction can get, and earn the rebound.
  U: L1000, no-news, 10:00-15:00.
  I: M = VWAP of the last 30 minutes, updated every 5 minutes; σ30 = median absolute residual 30-minute return for the clock window; SPY's move.
  R: Every 5 minutes set a buy limit at M × (1 + β × SPY's return since M's window midpoint) × (1 − 3 σ30), valid 5 minutes. Fill if a later bar's low is below the limit by at least one cent. Exit: limit sell at M (market-adjusted), or V3 60 minutes after the fill. Cancel all orders in a name for 2 hours after news, and mar

[TS102] `opening_spread_capture` — sell immediacy when it is dearest | liquidity provision · time series · minutes | PC
  T: Spreads in the first 15 minutes are two to three times the midday level because market makers fear informed overnight orders. In stocks with no news and no gap, that fear is unfounded, so passive orders there earn the wide spread without the usual adverse selection.
  U: L1000 with |residual gap| < 0.5σ and no news since the previous close.
  I: NBBO build for 09:30-10:00, or the bars-only proxy below.
  R: At 09:32, R = high − low of 09:30-09:31, m = their midpoint. Post a buy at m − R/4 and a sell at m + R/4, valid to 09:45. A fill requires a later bar's low (high) to pass the limit by one cent. After one side fills, exit the position at m with a limit, or V3(09:50).

[TS103] `weekend_gap_fade` — Monday's gap is noisier | calendar · time series · hours | PC
  T: Over a weekend, retail orders accumulate for two extra days and news flow is thin, so Monday's no-news opening gaps contain more order-imbalance noise than other days' and fill more reliably.
  U: L1000 and the ETFs.
  I: as TS26, on the first session after a weekend or holiday.
  R: TS26's rule on those sessions only, with the threshold lowered to 1.5σ; compare with the other days.

[TS104] `gap_magnet_fill` — old unfilled gaps pull the price | other · time series · hours | PC
  T: A price gap left open on a recent day marks a zone where no trading occurred, so there are few resting orders in it. When the price re-enters the zone it passes through quickly to the far side.
  U: L1000.
  I: daily highs and lows of the last 20 sessions (adjusted); a gap zone is [high of day d−1, low of day d] when the latter is higher by more than 1 σd and no later session has traded inside it.
  R: When a 5-minute bar closes inside an open gap zone from above (below), having started outside: short (long) V3; target the far edge of the zone with a limit; stop at re-exit; time exit MOC.

[TS105] `anchored_vwap_support` — the average cost since the event | other · time series · days | PC
  T: After a major event (earnings, a large gap), the volume-weighted average price since the event is the average cost of everyone who traded on it. Investors who bought there defend it and those under water sell when the price returns to it, so the first return to that level after a trend tends to bounce.
  U: L1000.
  I: minute bars since the last earnings release (cumulative VWAP from the first regular session after it, built across sessions with split adjustment).
  R: The stock has been at least 3 σd above its anchored VWAP at some point since the event and at least 10 sessions have passed. On the first day a 5-minute low touches within 0.2% of the anchored VWAP: long with a limit at that level, exit MOC of the third session; stop on a daily close 1 σd below the level.

[TS106] `early_close_session_drift` — half days with no one home | calendar · time series · to close | PC
  T: On early-close sessions volume is a fraction of normal and institutions are absent. The few orders present move prices in one direction with no opposition, so the first hour's direction persists to the 13:00 close, and index products drift up with seasonal retail and pension inflows.
  U: SPY, QQQ, IWM; L300 for the stock form.
  I: the early-close calendar; bars to 10:30.
  R: On early-close days: at 10:30, position sign(return since the previous close) in SPY/QQQ/IWM if |return| > 0.5 σtod: enter V3(10:30), exit MOC (13:00). Also the unconditional long: MOO to MOC.
