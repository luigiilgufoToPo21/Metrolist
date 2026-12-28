# Metrolist issue triage

Triage of all 150 open issues of MetrolistGroup/Metrolist, done on 27 December 2026 against `main` at commit `630437784` (release 14.2.1 was tagged on 26 December 2026). Open pull requests (about 29 at that moment) are not issues and are not listed.

Every issue body and its comment thread were read. Bug reports were checked against the source on `main`, against merged pull requests and against open pull requests. No Android device or emulator was available, so fixes are verified by compilation and code review only; device testing is left to the reporters and to the maintainer.

`Severity` is the impact on users: High blocks a main flow or loses data, Medium breaks a feature or shows a wrong result, Low is cosmetic or limited. `Reproducible from code` says whether the cause could be confirmed by reading the source: Yes, Partial (some code evidence, not fully confirmed), No (missing logs, device details or an example) or n/a for requests. `Files` lists the source files involved when they could be identified.

## Classes

- **Bug - fix in PR**: reproducible bug, fixed in a pull request opened upstream from this fork (see below).
- **Bug - fixed on main (unreleased)**: reproducible bug that a merged pull request already fixes on `main` after the 14.2.1 release; it only needs a new build and a retest, so no new PR is opened.
- **Bug - fixed in 14.2.1, needs retest** / **Bug - partly fixed, needs retest**: a fix shipped in 14.2.1 (released 26 Dec) or is being verified; the issue can close after the reporter confirms.
- **Bug - open PR exists**: a pull request is already open upstream, so no duplicate fix is opened.
- **Bug - assigned to maintainer**: already discussed or claimed by a maintainer.
- **Bug - needs information**: the report cannot be reproduced from source or lacks the logs, version or example requested by a maintainer.
- **Bug - outside this repository**: the faulty code is not part of this repository.
- **Needs clarification**: unclear whether it is a bug or intended behaviour.
- **Duplicate / obsolete**: already tracked elsewhere or fixed according to the reporter.
- **Feature request** (with sub-state: accepted TODO, PR open, declined or out of scope): new behaviour, not a defect.
- **Question** / **Preference**: questions and design preferences, not bugs.

## Summary

| Class | Issues |
| --- | ---: |
| Bug - fix in PR | 2 |
| Bug - fixed on main (unreleased) | 6 |
| Bug - fixed in 14.2.1, needs retest | 4 |
| Bug - partly fixed, needs retest | 1 |
| Bug - open PR exists | 3 |
| Bug - assigned to maintainer | 5 |
| Bug - needs information | 18 |
| Bug - outside this repository | 1 |
| **All bugs (any status)** | **40** |
| Needs clarification | 2 |
| Duplicate / obsolete | 8 |
| Question | 4 |
| Preference | 4 |
| Feature request - PR open | 5 |
| Feature request - accepted (TODO) | 12 |
| Feature request - declined / out of scope | 2 |
| Feature request | 73 |
| **All feature requests** | **92** |
| **Total** | **150** |

42 issues carry the `bug` or `crash` label: 39 are in the bug rows above, two are duplicates or obsolete (#6775, #6859) and one needs clarification (#6846). #6494 is labelled `enhancement` but reads like a bug and is listed with the bugs. The remaining issues are feature requests, questions and preferences.

### Bugs fixed by pull requests opened from this fork

- [#6833](https://github.com/MetrolistGroup/Metrolist/issues/6833) - collapse and cast button background does not match the other player controls: fixed in [#7002](https://github.com/MetrolistGroup/Metrolist/pull/7002).
- [#5351](https://github.com/MetrolistGroup/Metrolist/issues/5351) - Google sign-in on Android redirects to the Play Store page: fixed in [#7003](https://github.com/MetrolistGroup/Metrolist/pull/7003).

### Bugs already fixed on main after 14.2.1 (no new PR needed)

- [#6966](https://github.com/MetrolistGroup/Metrolist/issues/6966) - fixed by #6911.
- [#6957](https://github.com/MetrolistGroup/Metrolist/issues/6957) - fixed by #6934.
- [#6437](https://github.com/MetrolistGroup/Metrolist/issues/6437) - fixed by #6443.
- [#6749](https://github.com/MetrolistGroup/Metrolist/issues/6749) - fixed by #6932.
- [#6868](https://github.com/MetrolistGroup/Metrolist/issues/6868) - fixed by #6899.
- [#6734](https://github.com/MetrolistGroup/Metrolist/issues/6734) - fixed by #6936.

### Bugs with an open PR or in a maintainer's hands

- Open PRs: [#6958](https://github.com/MetrolistGroup/Metrolist/issues/6958) (#6964), [#6628](https://github.com/MetrolistGroup/Metrolist/issues/6628) (#6918), [#6739](https://github.com/MetrolistGroup/Metrolist/issues/6739) (#6766, draft).
- Maintainer: [#5385](https://github.com/MetrolistGroup/Metrolist/issues/5385), [#6408](https://github.com/MetrolistGroup/Metrolist/issues/6408), [#6212](https://github.com/MetrolistGroup/Metrolist/issues/6212), [#5914](https://github.com/MetrolistGroup/Metrolist/issues/5914), [#5866](https://github.com/MetrolistGroup/Metrolist/issues/5866), [#6262](https://github.com/MetrolistGroup/Metrolist/issues/6262).

## All open issues

| Issue | Title | Class | Severity | Reproducible from code | Files | Reason |
| --- | --- | --- | --- | --- | --- | --- |
| [#295](https://github.com/MetrolistGroup/Metrolist/issues/295) | Release on f-droid official repository | Feature request - accepted (TODO) | n/a | n/a | n/a | Feature request, accepted (TODO): publish on the official F-Droid repository. Distribution task, not a bug. |
| [#5089](https://github.com/MetrolistGroup/Metrolist/issues/5089) | Bookmarks | Feature request - accepted (TODO) | n/a | n/a | n/a | Feature request, accepted (TODO): bookmarks. Not implemented. |
| [#5280](https://github.com/MetrolistGroup/Metrolist/issues/5280) | Library, albums, and playlists (even downloaded ones) force a network reload when online, causing long loading delays on slow connections | Bug - partly fixed, needs retest | Medium | Partial | album, playlist and library loading and cache (not isolated in this pass) | Reproducible on slow connections: library, albums and playlists wait for a network refresh even when data is local. Partly addressed by #5593 and #6699; retest on 14.2.1. Remaining refresh-first behaviour is still open. |
| [#5299](https://github.com/MetrolistGroup/Metrolist/issues/5299) | [FEATURE] Custom directory for automatic backups | Feature request - accepted (TODO) | n/a | n/a | n/a | Feature request, accepted (TODO): custom directory for automatic backups. Not implemented. |
| [#5308](https://github.com/MetrolistGroup/Metrolist/issues/5308) | Clickable playlist name on Now Playing screen and/or in the queue | Feature request - accepted (TODO) | n/a | n/a | n/a | Feature request, accepted (TODO): clickable playlist name in Now Playing and the queue. Not implemented. |
| [#5313](https://github.com/MetrolistGroup/Metrolist/issues/5313) | Add the option to use the desktop layout on Android (tablets) | Duplicate / obsolete | n/a | n/a | n/a | Feature request, overlaps with #4908: desktop layout on Android tablets. |
| [#5340](https://github.com/MetrolistGroup/Metrolist/issues/5340) | Blur if a user uses 3 Button Android System Navigation | Feature request - accepted (TODO) | n/a | n/a | n/a | Feature request, accepted (TODO): blur with 3-button navigation. Not implemented. |
| [#5351](https://github.com/MetrolistGroup/Metrolist/issues/5351) | Google sign-in on Android redirects to Google Play page | Bug - fix in PR | High | Yes | `androidApp/src/main/kotlin/com/metrolist/android/ui/screens/LoginScreen.kt` | Reproducible: the sign-in WebView sends the default WebView user agent (`wv`, `Version/4.0`, `Build/...`), so YouTube Music redirects to the Play Store page and the WebView loads it. Fixed in [#7003](https://github.com/MetrolistGroup/Metrolist/pull/7003): the login WebView uses a Chrome-style Android user agent and blocks play.google.com during sign-in. |
| [#5385](https://github.com/MetrolistGroup/Metrolist/issues/5385) | Logs into wrong google account | Bug - assigned to maintainer | Medium | Partial | account selection in the login flow (handled by PR #5413) | Reproducible account mix-up with a YouTube brand account. Maintainer linked #5338 and PR #5413 (brand-account identification); already handled upstream. |
| [#5390](https://github.com/MetrolistGroup/Metrolist/issues/5390) | Buggy playlist/song enter-exit transition | Bug - needs information | Low | No | navigation and player transition animations (no profile or log) | Reproducible stutter in the open/close transition (video attached), but no logs or isolated cause yet; not confirmed by a maintainer. |
| [#5402](https://github.com/MetrolistGroup/Metrolist/issues/5402) | Endless reconnecting of Listen Together | Bug - needs information | Medium | No | Listen Together reconnect logic (needs logs) | Endless reconnecting only on one Samsung S24 Ultra. Reconnect handling changed in #5380; maintainer asked to retest on a newer nightly and share logs. |
| [#5410](https://github.com/MetrolistGroup/Metrolist/issues/5410) | [Feature Request] Optimize tablet / iPad landscape Now Playing layout with split-pane album art + lyrics | Feature request - accepted (TODO) | n/a | n/a | n/a | Feature request, accepted (TODO): split-pane Now Playing layout for tablets and iPad in landscape. Design change. |
| [#5457](https://github.com/MetrolistGroup/Metrolist/issues/5457) | Lyrics speed multiplier | Feature request - accepted (TODO) | n/a | n/a | n/a | Feature request, accepted (TODO): lyrics speed multiplier. Not implemented. |
| [#5476](https://github.com/MetrolistGroup/Metrolist/issues/5476) | Odd locations for "Music video quality" setting | Feature request - accepted (TODO) | n/a | n/a | n/a | Feature request, accepted (TODO): move the music video quality setting out of its odd location. Not implemented. |
| [#5477](https://github.com/MetrolistGroup/Metrolist/issues/5477) | Player menu "Video resolution" icons next to resolutions are odd | Feature request - accepted (TODO) | n/a | n/a | n/a | Feature request, accepted (TODO): replace the odd icons next to video resolutions. Not implemented. |
| [#5480](https://github.com/MetrolistGroup/Metrolist/issues/5480) | Last.fm listeners and scrobbles numbers are a mess in artist's page | Feature request - PR open | n/a | n/a | n/a | Feature request: Last.fm listener and scrobble counts are shown unformatted. Open PR #6950 by a maintainer shortens the numbers. |
| [#5492](https://github.com/MetrolistGroup/Metrolist/issues/5492) | Downloaded songs not counted in YouTube Music history | Bug - needs information | Medium | No | playback history reporting for downloaded songs (needs paired log) | Downloaded plays are not sent to YouTube Music history. Reporter later said it started working after re-login; maintainer asked for a paired streamed/downloaded log. |
| [#5513](https://github.com/MetrolistGroup/Metrolist/issues/5513) | Android Auto: approach for a surprise radio action | Question | n/a | n/a | n/a | Question about an Android Auto surprise-radio action; feature idea, not a bug. |
| [#5531](https://github.com/MetrolistGroup/Metrolist/issues/5531) | Restore control over automatic queue additions, lost in 14.0 | Duplicate / obsolete | n/a | n/a | n/a | Feature request, overlaps with #5108: restore control over automatic queue additions lost in 14.0. |
| [#5547](https://github.com/MetrolistGroup/Metrolist/issues/5547) | my cache doesnt appear after updating | Bug - needs information | Medium | No | local cache migration and display (needs version and log) | Old cache is not shown after a jump from an old version on Android 9; cached vs downloaded songs is unclear and the attached event log shows song cache disabled. Maintainer asked for version and event log. |
| [#5555](https://github.com/MetrolistGroup/Metrolist/issues/5555) | Cover image | Bug - needs information | Low | Partial | offline artwork cache (partly fixed by #5393) | Question/report about offline covers. Maintainer consolidated #5560 here and asked to retest after #5393, which only partly restored offline artwork. |
| [#5561](https://github.com/MetrolistGroup/Metrolist/issues/5561) | Lyrics and Image Covers Improvements | Feature request - accepted (TODO) | n/a | n/a | n/a | Feature request, accepted (TODO): lyrics and image cover improvements; also covers the offline cover question in #5555. |
| [#5572](https://github.com/MetrolistGroup/Metrolist/issues/5572) | Playlist duration not shown for some playlists | Feature request - PR open | n/a | n/a | n/a | Question/feature: playlist duration missing when song lengths are unknown. Open PR #6961 shows a partial duration. |
| [#5574](https://github.com/MetrolistGroup/Metrolist/issues/5574) | Home and search are not loading after updating | Bug - needs information | High | No | Home and search requests (needs device details and log) | Home and search fail after updating on one device; no version, commit or log provided. Maintainer asked to retest on nightly and share details. |
| [#5599](https://github.com/MetrolistGroup/Metrolist/issues/5599) | Swipe only works partially | Bug - needs information | Medium | Partial | `shared/src/commonMain/kotlin/com/metrolist/shared/ui/player/PlayerScreen.kt` artwork swipe, reworked in #5384 | Track-change swipe starting at the screen edge is ignored. The swipe carousel was reworked in #5384 (in 14.2.1); maintainer asked to retest on nightly with button navigation. |
| [#5645](https://github.com/MetrolistGroup/Metrolist/issues/5645) | Clean artist edits | Feature request - accepted (TODO) | n/a | n/a | n/a | Feature request, accepted (TODO): clean artist edits. Not implemented. |
| [#5661](https://github.com/MetrolistGroup/Metrolist/issues/5661) | Bulk metadata editing | Feature request | n/a | n/a | n/a | Feature request: bulk metadata editing. Not implemented. |
| [#5674](https://github.com/MetrolistGroup/Metrolist/issues/5674) | Add a setting to turn off click to play song. (I know, sounds weird) | Feature request | n/a | n/a | n/a | Feature request: setting to turn off tap-to-play. Not implemented. |
| [#5719](https://github.com/MetrolistGroup/Metrolist/issues/5719) | Canvas-YTMusic Synchronized with the Track Time | Feature request | n/a | n/a | n/a | Feature request: canvas playback synchronised with the track time. Not implemented. |
| [#5720](https://github.com/MetrolistGroup/Metrolist/issues/5720) | rss link support for podcasts/other media | Feature request - declined / out of scope | n/a | n/a | n/a | Feature request: RSS feeds for podcasts and other media. Outside the scope of a YouTube Music client; not planned. |
| [#5728](https://github.com/MetrolistGroup/Metrolist/issues/5728) | 'Add to Playlist' button in Now Playing screen (Improve 'Add to Playlist' workflow) | Feature request | n/a | n/a | n/a | Feature request: Add to Playlist button on the Now Playing screen. Not implemented. |
| [#5729](https://github.com/MetrolistGroup/Metrolist/issues/5729) | My dowloaded songs get deleated out of nowhere | Bug - needs information | High | No | download storage and database (needs event log) | Downloads disappeared once; screenshots only, no event log or storage details. Maintainer asked for a redacted event log, build ID and storage location. |
| [#5731](https://github.com/MetrolistGroup/Metrolist/issues/5731) | Add option to customize playlist line height spacing and track size/density | Feature request | n/a | n/a | n/a | Feature request: customise playlist line height and track density. Not implemented. |
| [#5736](https://github.com/MetrolistGroup/Metrolist/issues/5736) | Wrapped crashes the app sometimes. | Bug - needs information | Medium | No | `shared/src/commonMain/kotlin/com/metrolist/shared/ui/wrapped/WrappedScreen.kt` (needs app event log) | Wrapped crashes sometimes; the attached logcat shows an OS system_server crash with no app stack. Maintainer asked for the app event log from Wrapped. |
| [#5738](https://github.com/MetrolistGroup/Metrolist/issues/5738) | Download Metrolist Wrapped as Video | Feature request | n/a | n/a | n/a | Feature request: download Wrapped as a video. Not implemented. |
| [#5745](https://github.com/MetrolistGroup/Metrolist/issues/5745) | Badges from yt music | Feature request | n/a | n/a | n/a | Feature request: show YouTube Music badges. Not implemented. |
| [#5746](https://github.com/MetrolistGroup/Metrolist/issues/5746) | Toggle for unblurred full-screen player cover from earlier test builds | Preference | n/a | n/a | n/a | Preference/design request: toggle for an unblurred full-screen player cover. Not a bug; PR #5743 (open) is related to wide video cover bleed. |
| [#5747](https://github.com/MetrolistGroup/Metrolist/issues/5747) | App does not reopen after auto-update via Shizuku | Feature request | n/a | n/a | n/a | Feature request: reopen the app after a Shizuku auto-update. Labelled enhancement; the package update kills the app process, so relaunching needs an extra privileged step. |
| [#5750](https://github.com/MetrolistGroup/Metrolist/issues/5750) | MetroEQ difficult/annoying to use on phone | Feature request | n/a | n/a | n/a | Feature request: make MetroEQ easier to use on a phone. UX redesign. |
| [#5751](https://github.com/MetrolistGroup/Metrolist/issues/5751) | "Statistics" and "Metrolist Wrapped" refuse to work | Bug - needs information | Medium | No | `shared/src/commonMain/kotlin/com/metrolist/shared/ui/wrapped/WrappedScreen.kt` and the statistics query (needs event log) | Statistics and Wrapped stay empty on an Android 9 phone but work on PC. Maintainer asked for the `[Wrapped] Statistics load failed` event-log entry and stack trace. |
| [#5752](https://github.com/MetrolistGroup/Metrolist/issues/5752) | add fade out for music | Feature request | n/a | n/a | n/a | Feature request: fade-out for music. Not implemented. |
| [#5753](https://github.com/MetrolistGroup/Metrolist/issues/5753) | desktop design suggestions | Feature request | n/a | n/a | n/a | Feature request: collection of desktop design suggestions. Not a bug. |
| [#5761](https://github.com/MetrolistGroup/Metrolist/issues/5761) | Smooth transition between video to only audio | Feature request | n/a | n/a | n/a | Feature request: smooth transition from video to audio-only. Not implemented. |
| [#5763](https://github.com/MetrolistGroup/Metrolist/issues/5763) | High GPU usage on desktop | Bug - fixed in 14.2.1, needs retest | Medium | Partial | desktop player rendering (GPU load reduced in 14.2.1 by #6771) | High GPU usage on the desktop player. 14.2.1 lowers the Linux player load (for example #6771); maintainer asked to retest and say which background and lyrics settings are used. |
| [#5765](https://github.com/MetrolistGroup/Metrolist/issues/5765) | Statistics should be the same way it was before | Duplicate / obsolete | n/a | n/a | n/a | Duplicate of #5496: Statistics should work like before. |
| [#5770](https://github.com/MetrolistGroup/Metrolist/issues/5770) | More Intuitive Equalizer | Feature request | n/a | n/a | n/a | Feature request: more intuitive equalizer. UX redesign. |
| [#5772](https://github.com/MetrolistGroup/Metrolist/issues/5772) | Add an option to swap Next and Previous buttons | Feature request | n/a | n/a | n/a | Feature request: option to swap Next and Previous buttons. Not implemented. |
| [#5787](https://github.com/MetrolistGroup/Metrolist/issues/5787) | new icon | Feature request | n/a | n/a | n/a | Feature request: new app icon. Design request. |
| [#5790](https://github.com/MetrolistGroup/Metrolist/issues/5790) | Smaller icon only menu bar option | Feature request | n/a | n/a | n/a | Feature request: smaller icon-only menu bar option on desktop. Not implemented. |
| [#5792](https://github.com/MetrolistGroup/Metrolist/issues/5792) | Swipe up on the now playing (portrait) to display lyrics in full screen | Feature request | n/a | n/a | n/a | Feature request: swipe up on Now Playing to show full-screen lyrics. Not implemented. |
| [#5793](https://github.com/MetrolistGroup/Metrolist/issues/5793) | Customizable Mini Player and player design style customization  inspired by (Flow or archive Tune ) | Feature request | n/a | n/a | n/a | Feature request: customisable mini player and player design. Broad customisation request. |
| [#5794](https://github.com/MetrolistGroup/Metrolist/issues/5794) | Make description on playlists more visible | Feature request | n/a | n/a | n/a | Feature request: make playlist descriptions more visible. UI request. |
| [#5804](https://github.com/MetrolistGroup/Metrolist/issues/5804) | Bug in playing song | Bug - needs information | Medium | No | playback queue and player state (needs event log) | Playback stalls after pause/resume on a Samsung device. Maintainer asked for a pause/resume event log on the latest nightly and whether the track was downloaded. |
| [#5812](https://github.com/MetrolistGroup/Metrolist/issues/5812) | Tag downloaded music with their album covers | Feature request | n/a | n/a | n/a | Feature request: embed album covers in downloaded files. Not implemented. |
