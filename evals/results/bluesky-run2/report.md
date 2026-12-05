# Golden eval: run2

**Result: FAIL**

| Metric | Value | Bar |
|--------|-------|-----|
| Average key-point coverage | 0.15 | >= 0.85 |
| Lowest single question | 0.00 | >= 0.5 |
| Grounded answers | 0.65 | >= 0.9 |
| Invalid citations | 19 | 0 |

| ID | Coverage | Grounded | Confidence | Missed key points |
|----|----------|----------|------------|-------------------|
| Q01 | 0.00 | yes | high | Sidebar replaces the bottom bar at 800 points or wider; Phone keeps a separate stack per tab; the website uses one history stack; Website adds a right column from 800 points, and logged-out web keeps a bottom bar until 1300 |
| Q02 | 0.00 | yes | medium | Native apps replace the product with the welcome screen until there is a session; The website still shows public screens, but Notifications and Chat require login; Sign-up is details, handle, then captcha, and the server can be changed (invalid citations: OVERVIEW.md, capabilities.md, open-questions.md) |
| Q03 | 0.33 | yes | high | Preferences and accounts persist, and web tabs stay in sync; A bad preferences file discards every account and boots logged out |
| Q04 | 0.00 | no | unknown | knowledge-base gap (answer was 'unknown') |
| Q05 | 0.33 | yes | high | Drawer gesture and presentation differ, and Android back dismisses overlays first; Layouts are forced left to right, and web browsers have a stated minimum |
| Q06 | 0.00 | no | low | UI language follows a supported device locale, otherwise English, and is saved; Right-to-left layouts are turned off; Alt text is optional by default, haptics can be disabled on mobile, reduce motion starts autoplay off (invalid citations: capabilities.md, how-it-is-built.md) |
| Q07 | 0.00 | no | unknown | knowledge-base gap (answer was 'unknown') |
| Q08 | 0.33 | yes | high | Camera, photos, contacts, and location are not prompted at startup.; Camera is requested for a new photo, and the microphone is never requested. (invalid citations: integrations.md) |
| Q09 | 0.00 | yes | unknown | knowledge-base gap (answer was 'unknown') |
| Q10 | 0.33 | yes | high | Password autofill is offered for both the app site and bsky.social.; Android verified links are only bsky.app, so staging stays in the browser. |
| Q11 | 0.00 | yes | low | The App Clip previews a starter pack without the full app.; The installed app consumes the saved pack once and then clears it.; Android uses the Play install referrer once, not an App Clip. |
| Q12 | 0.00 | yes | high | JavaScript fixes ship over the air to the same app version and the targeted store build.; Production applies the download silently after fifteen minutes away. TestFlight asks immediately.; Native changes and version bumps need a new binary. Main only over-the-air updates TestFlight when the native fingerprint is clean. (invalid citations: how-it-is-built.md, platforms.md) |
| Q13 | 0.33 | yes | medium | Access is none, safe, or full, with different failure behavior; Less than full access disables chat and adult content; under 18 disables groups (invalid citations: platforms.md) |
| Q14 | 0.00 | no | unknown | knowledge-base gap (answer was 'unknown') (invalid citations: open-questions.md) |
| Q15 | 0.00 | yes | low | Startup does not block on a failed or slow gate fetch; Later refreshes use a short or a longer wait; Targeting uses platform, version, IP place, account, and beta, not the analytics session (invalid citations: integrations.md, open-questions.md) |
| Q16 | 0.00 | no | unknown | knowledge-base gap (answer was 'unknown') (invalid citations: capabilities.md, domain-glossary.md, open-questions.md) |
| Q17 | 0.33 | yes | high | The choice can become the default, and replies in someone else's thread cannot change it; The server tells the app to disable replies (invalid citations: data-model.md) |
| Q18 | 0.00 | no | medium | Users can like, repost, and quote a post, and undo those.; The author can delete the post and cannot get it back.; The post text cannot be edited after publishing. (invalid citations: capabilities.md) |
| Q19 | 0.33 | no | high | A mute hides their posts from your feeds and notifications.; Muted accounts can still interact with you. (invalid citations: domain-glossary.md) |
| Q20 | 0.67 | yes | high | Existing conversations are not closed by the setting. (invalid citations: integrations.md) |
