# Golden eval: run1

**Result: FAIL**

| Metric | Value | Bar |
|--------|-------|-----|
| Average key-point coverage | 0.08 | >= 0.85 |
| Lowest single question | 0.00 | >= 0.5 |
| Grounded answers | 0.35 | >= 0.9 |
| Invalid citations | 0 | 0 |

| ID | Coverage | Grounded | Confidence | Missed key points |
|----|----------|----------|------------|-------------------|
| Q01 | 0.00 | yes | medium | Sidebar replaces the bottom bar at 800 points or wider; Phone keeps a separate stack per tab; the website uses one history stack; Website adds a right column from 800 points, and logged-out web keeps a bottom bar until 1300 |
| Q02 | 0.33 | yes | high | Native apps replace the product with the welcome screen until there is a session; Sign-up is details, handle, then captcha, and the server can be changed |
| Q03 | 0.00 | no | low | Preferences and accounts persist, and web tabs stay in sync; A bad preferences file discards every account and boots logged out; Phone cold start can restore a Following snapshot; a new version clears cached data |
| Q04 | 0.00 | no | unknown | knowledge-base gap (answer was 'unknown') |
| Q05 | 0.33 | no | medium | iOS 16.4 minimum, iPad supported, iPhone portrait only, Android can rotate; Drawer gesture and presentation differ, and Android back dismisses overlays first |
| Q06 | 0.00 | yes | unknown | knowledge-base gap (answer was 'unknown') |
| Q07 | 0.00 | yes | medium | The system prompt is shown at the profile step, after login, and on Home when signed in.; Only one prompt is attempted per app launch.; A lasting denial sends the person to system settings. |
| Q08 | 0.00 | no | low | Camera, photos, contacts, and location are not prompted at startup.; Camera is requested for a new photo, and the microphone is never requested.; Location is while-in-use and approximate, and only after the in-app confirm. Android blocks precise location and treats the camera as optional. |
| Q09 | 0.00 | no | unknown | knowledge-base gap (answer was 'unknown') |
| Q10 | 0.00 | no | low | iPhone universal links include production and staging. go.bsky.app is an App Clip domain.; Password autofill is offered for both the app site and bsky.social.; Android verified links are only bsky.app, so staging stays in the browser. |
| Q11 | 0.00 | no | unknown | knowledge-base gap (answer was 'unknown') |
| Q12 | 0.00 | yes | medium | JavaScript fixes ship over the air to the same app version and the targeted store build.; Production applies the download silently after fifteen minutes away. TestFlight asks immediately.; Native changes and version bumps need a new binary. Main only over-the-air updates TestFlight when the native fingerprint is clean. |
| Q13 | 0.33 | yes | low | Access is none, safe, or full, with different failure behavior; On-device age only on recent iOS and Android 6+, stored locally and region-bound |
| Q14 | 0.00 | no | unknown | knowledge-base gap (answer was 'unknown') |
| Q15 | 0.00 | yes | high | Startup does not block on a failed or slow gate fetch; Later refreshes use a short or a longer wait; Targeting uses platform, version, IP place, account, and beta, not the analytics session |
| Q16 | 0.33 | no | low | The app applies hide, warn, and blur, including muted words, after the feed arrives; Mutes go to the app server, blocks are account records, and hidden posts stay on the device |
| Q17 | 0.33 | no | medium | The choice can become the default, and replies in someone else's thread cannot change it; The server tells the app to disable replies |
| Q18 | 0.00 | no | medium | Users can like, repost, and quote a post, and undo those.; The author can delete the post and cannot get it back.; The post text cannot be edited after publishing. |
| Q19 | 0.00 | no | high | A mute hides their posts from your feeds and notifications.; Muted accounts can still interact with you.; Blocked accounts cannot reply, mention, or interact. |
| Q20 | 0.00 | no | medium | The three choices are everyone, people you follow, or no one.; The unset default is people you follow.; Existing conversations are not closed by the setting. |
