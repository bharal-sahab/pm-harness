---
id: PROD-capabilities
type: product-page
title: Bluesky capabilities
status: draft
updated: 2026-11-16
source_commit: 9747031e9b73e33d671f3db94dfc0e917bd7864c
---

# Capabilities

Each capability is something a person can accomplish in Bluesky. IDs are stable: other artifacts reference them.

The app is the client. Posts, follows, and profiles are stored on each person's account host (a personal data server). The default host is `https://bsky.social`. Reading the network goes through an app view, default `https://api.bsky.app`. See [data-model.md](data-model.md) and [integrations.md](integrations.md).

## Summary

| ID | Capability | Audience | Surface | Confidence |
|----|------------|----------|---------|------------|
| CAP-accounts | Accounts and sign-in | Members, visitors | Web, iOS, Android | High |
| CAP-feeds | Home and feeds | Members | Web, iOS, Android | Medium |
| CAP-posts | Posts and threads | Members, visitors | Web, iOS, Android | High |
| CAP-profiles | Profiles, follows, lists, starter packs | Members, visitors | Web, iOS, Android | Medium |
| CAP-search | Search and topics | Members, visitors | Web, iOS, Android | Medium |
| CAP-notifications | Notifications | Members | Web, iOS, Android | Medium |
| CAP-messages | Messages | Members | Web, iOS, Android | High |
| CAP-moderation | Moderation and age rules | Members | Web, iOS, Android | Medium |
| CAP-media | Photos, video, GIFs, and link cards | Members | Web, iOS, Android | High |
| CAP-bookmarks | Bookmarks | Members | Web, iOS, Android | Medium |
| CAP-live | Live status and live events | Members | Web, iOS, Android | Medium |
| CAP-atmosphere | Atmosphere | Members | Web, iOS, Android | Medium |
| CAP-growth | Getting started | Members | Web, iOS, Android | Medium |
| CAP-settings | Settings | Members | Web, iOS, Android | Medium |
| CAP-sharing | Sharing and public link pages | Members, visitors | Web, plus native share add-ons | Medium |

## Accounts

### CAP-accounts: Accounts and sign-in

**What it does:** A person creates an account with an email, a password, a birth date, and a handle, or signs in with a username or email and a password. The app can hold more than one account and switch between them.

**Who uses it:** Visitors creating or entering an account, then members. Sign-up and sign-in screens are in `src/screens/Signup` and `src/screens/Login`. Session actions live in `src/state/session/types.ts`.

**Rules and limits:**

- Sign-up is three steps: your details, your handle, then a verification step `src/screens/Signup/state.ts:18`.
- The default account host is `https://bsky.social` `src/lib/constants.ts:11`. On the sign-in form a person can set the hosting provider themselves `src/screens/Login/LoginForm.tsx:348`.
- Password must be at least 8 characters `src/screens/Signup/StepInfo/index.tsx:163`.
- The app's own age floor is 13 `src/ageAssurance/const.ts:14`. A region can require an older age. If the birth date is under the region's minimum, Next does nothing `src/screens/Signup/StepInfo/index.tsx:118`. The banner says they must be that many years or older to create an account in their region `src/screens/Signup/StepInfo/index.tsx:331`.
- An invite code is required only when the server says so `src/screens/Signup/StepInfo/index.tsx:122`.
- A phone-verification code is required only when the server says so `src/screens/Signup/state.ts:317`.
- A successful sign-up starts onboarding `src/screens/Signup/state.ts:357`.
- Known account statuses stored on the device include `takendown`, `suspended`, and `deactivated` `src/state/persisted/schema.ts:37`. Taken down and deactivated replace the whole app with those screens `src/view/shell/index.tsx:261`. A queued sign-up is its own screen that shows a place in line `src/screens/SignupQueued.tsx:21`.
- If age assurance says the account has no access, the shell shows a no-access screen instead of the app `src/view/shell/index.tsx:269`.

**Platform differences:** The same sign-up and sign-in screens run on web and phones. Age-assurance device signals exist on newer iOS and Android and not on web; web falls back to another check. See [platforms.md](platforms.md).

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| Email left blank | "Please enter your email." | `src/screens/Signup/state.ts:279` |
| Email fails the format check | "Your email appears to be invalid." | `src/screens/Signup/state.ts:287` |
| Password left blank | "Please choose your password." | `src/screens/Signup/state.ts:295` |
| Password shorter than 8 characters | "Your password must be at least 8 characters long." | `src/screens/Signup/StepInfo/index.tsx:166` |
| Birth date missing | "Please enter your date of birth." | `src/screens/Signup/state.ts:313` |
| Server rejects the invite code | "Invite code not accepted. Check that you input it correctly and try again." | `src/screens/Signup/state.ts:366` |
| Handle, password, or domain rejected by the server | The server's message is shown. Handle problems send the person back to the handle step. | `src/screens/Signup/state.ts:376` |
| Username left blank at sign-in | "Please enter your username" | `src/screens/Login/LoginForm.tsx:186` |
| Password left blank at sign-in | "Please enter your password" | `src/screens/Login/LoginForm.tsx:192` |
| Wrong credentials | "Incorrect username or password" | `src/screens/Login/LoginForm.tsx:160` |
| Bad two-factor code | "Invalid 2FA confirmation code." | `src/screens/Login/LoginForm.tsx:151` |
| Server unreachable | "Unable to contact your service. Please check your Internet connection." | `src/screens/Login/LoginForm.tsx:163` |

**Switches:** The server description turns invite codes and phone verification on or off `src/screens/Signup/StepInfo/index.tsx:122`. Two-factor is a field on the sign-in form when the account uses it `src/screens/Login/LoginForm.tsx:151`.

**Related:** [Create an account](journeys/create-account.md). Data: Account in [data-model.md](data-model.md).

**Where in the code:** `src/screens/Signup/state.ts`, `src/screens/Login/LoginForm.tsx`, `src/state/session/types.ts`, `src/state/persisted/schema.ts`

**Confidence:** High for the steps and messages above. Medium for what a `suspended` account sees: the status is stored, and the shell only branches on taken-down and deactivated.

## Feeds

### CAP-feeds: Home and feeds

**What it does:** Home is the signed-in person's main reading surface. Bluesky pins two feeds by default: Discover ("What's hot") and the following timeline. People can also save other feeds and open a custom feed someone else published.

**Who uses it:** Members. Home is `/` `src/routes.ts:10`. On the web the route title for Search is "Explore"; Home's title is "Home" `src/Navigation.tsx:927`.

**Rules and limits:**

- The recommended pinned feeds are Discover (`whats-hot`) and the following timeline `src/lib/constants.ts:168`.
- A video feed (`thevids`) exists as a known feed but is not in that recommended pair `src/lib/constants.ts:170`.
- Home renders a newer Following v2 screen when the `following_v2:enable` switch is on, and the older Home screen when it is off `src/features/followingV2/home/index.tsx:19`.
- Following v2 behaviour (how the feed refreshes and where you land) is native-only. Web can run the new screen's code while the switch is on, but the new behaviour itself stays off on web `src/features/followingV2/eligibility.ts:21`.
- One known custom feed is treated as shut down (`the-algorithm` by skygaze) `src/lib/constants.ts:196`.

**Platform differences:** Following v2 behaviour is native-only, as above. Phones use a tabbed shell; web uses one stack. See [platforms.md](platforms.md).

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| A custom feed's server is down, misconfigured, or rate-limiting | The feed error UI is driven by the feed query. The exact sentence was not read in this pass. | `src/lib/api/feed/custom.ts:74` |

**Switches:** GrowthBook switch `following_v2:enable`, always on in end-to-end builds `src/features/followingV2/eligibility.ts:59`. A separate home-tab dot for new posts can run on web `src/features/followingV2/eligibility.ts:31`.

**Related:** [Read the home feed](journeys/home-feed.md). Data: Feed in [data-model.md](data-model.md).

**Where in the code:** `src/features/followingV2/home/index.tsx`, `src/view/screens/Home.tsx`, `src/lib/constants.ts`, `lexicons/app/bsky/feed/getTimeline.json`

**Confidence:** Medium. Defaults and the Home fork were read. The feed-paging UI was not read end to end.

## Posts

### CAP-posts: Posts and threads

**What it does:** A member writes a post, or a thread of posts, and can reply, repost, quote, and like. They can limit who may reply and whether others may quote the post.

**Who uses it:** Members write. Visitors can open public threads on routes that do not require a session. A thread is `/profile/:name/post/:rkey` `src/routes.ts:39`.

**Rules and limits:**

- A post may be 300 graphemes (user-perceived characters) `src/lib/constants.ts:67`. The publish control stays off if any non-empty post in the thread is over that, or if a video failed `src/view/com/composer/Composer.tsx:978`.
- A draft may be longer: 1,000 graphemes `src/lib/constants.ts:69`.
- Up to 10 images per post. The older image embed holds 4; more than 4 is stored as a gallery `src/view/com/composer/state/composer.ts:174`.
- By default anyone can reply. A missing reply rule means everybody. An empty allow-list means nobody can reply `src/state/queries/threadgate/util.ts:31`. Other choices are mentioned accounts, people you follow, people who follow you, or a list `src/state/queries/threadgate/types.ts:1`.
- The composer starts from the member's saved interaction settings when those exist `src/view/com/composer/state/composer.ts:751`.
- If a thread draft has an empty post in the middle, the app asks before publishing. Trailing empty posts are dropped `src/view/com/composer/Composer.tsx:1010`.
- If a video is still uploading, publish waits and sends when the upload finishes `src/view/com/composer/Composer.tsx:1038`.
- Publishing writes through the account host, then waits for the app view to show the new thread. If that wait fails, the post was still published `src/view/com/composer/Composer.tsx:1059`.
- A link that was a chat invite but no longer has a preview blocks publishing `src/view/com/composer/Composer.tsx:972`.

**Platform differences:** Image compression is a separate switch on web and on native `src/lib/media/image/compressToFit.web.ts:21`. The composer has web and iOS entry files under `src/view/shell/Composer.web.tsx` and `src/view/shell/Composer.ios.tsx`.

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| Alt text is required and an image, GIF, or video lacks it | "One or more images is missing alt text." (or GIFs, or videos). Publish stays off. | `src/view/com/composer/Composer.tsx:944` |
| Too many images | "You can only add up to # images per post" | `src/view/com/composer/Composer.tsx:224` |
| The post being replied to was deleted | "We're sorry! The post you are replying to has been deleted." | `src/view/com/composer/Composer.tsx:1139` |
| The author turned off quote posts | "This post's author has disabled quote posts." | `src/view/com/composer/Composer.tsx:1141` |
| The account host rejects the write | The cleaned server message is shown on the composer | `src/view/com/composer/Composer.tsx:1134` |

**Switches:** "Require alt text" is off by default and stored on the device `src/state/persisted/schema.ts:171`. GrowthBook `PostGalleryEmbedEnable` changes how multi-image posts are shown `src/components/Post/Embed/ImageEmbed.tsx:47`.

**Related:** [Publish a post](journeys/publish-post.md), [CAP-media](#cap-media-photos-video-gifs-and-link-cards). Data: Post in [data-model.md](data-model.md).

**Where in the code:** `src/view/com/composer/Composer.tsx`, `src/view/com/composer/state/composer.ts`, `lexicons/app/bsky/feed/post.json`, `lexicons/app/bsky/feed/threadgate.json`

**Confidence:** High for length, images, publish, and the two named failures. Medium for every reply-control combination in the UI.

## People

### CAP-profiles: Profiles, follows, lists, and starter packs

**What it does:** A profile shows a person's name, description, and posts. Members follow or unfollow, build lists of accounts, and share a starter pack (a ready-made set of accounts to follow).

**Who uses it:** Members, and visitors opening a public profile at `/profile/:name` `src/routes.ts:33`. Profile routes do not set `requireAuth` in the web screen list the way Messages does `src/Navigation.tsx:939`.

**Rules and limits:**

- Display name up to 64 characters, description up to 256, pronouns up to 20 `src/lib/constants.ts:63`.
- A starter pack's default size constant is 150 accounts and the maximum constant is 500 `src/lib/constants.ts:21`.
- A person can subscribe to at most 20 labeling services `src/lib/constants.ts:207`.
- Sorting the follows and followers lists is behind `FollowSortEnable` `src/view/com/profile/ProfileFollows.tsx:53`.

**Platform differences:** None found in the profile screens read, beyond the shared web-versus-phone shell.

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| No profile-specific error string was read in this pass | Unknown. Follow and list failures were not traced end to end. | `src/screens/Profile` |

**Switches:** `FollowSortEnable` as above. `ImportContactsSettingsDisable` hides a contacts entry on the followers screen `src/view/com/profile/ProfileFollowers.tsx:194`.

**Related:** Data: Profile, Follow, List, Starter pack in [data-model.md](data-model.md).

**Where in the code:** `src/screens/Profile`, `lexicons/app/bsky/actor/profile.json`, `lexicons/app/bsky/graph/follow.json`, `lexicons/app/bsky/graph/starterpack.json`

**Confidence:** Medium. Limits were read from constants. The follow button's failure text was not read.

### CAP-search: Search and topics

**What it does:** The Search tab opens an Explore screen. People can also open a hashtag or a topic page.

**Who uses it:** Members and visitors. Routes: `/search`, `/hashtag/:tag`, `/topic/:topic` `src/routes.ts:11`. On the web the screen title is "Explore" `src/Navigation.tsx:932`.

**Rules and limits:**

- The screen passes a `q` query string into the Explore shell `src/screens/Search/index.tsx:10`.
- A handful of staff accounts are hardcoded as Discover debug viewers `src/lib/constants.ts:34`. That is an internal switch, not a member setting.

**Platform differences:** None found beyond the shell. The web title says Explore while the route name stays Search `src/Navigation.tsx:932`.

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| No search-specific error string was found in the screen entry file | Unknown | `src/screens/Search/index.tsx` |

**Switches:** `DebugFeedContext` shows extra feed debug actions for some accounts `src/components/PostControls/DiscoverDebug.tsx:23`.

**Related:** [CAP-feeds](#cap-feeds-home-and-feeds).

**Where in the code:** `src/screens/Search/index.tsx`, `src/screens/Hashtag.tsx`, `src/screens/Topic.tsx`, `lexicons/app/bsky/feed/searchPosts.json`

**Confidence:** Medium for where search lives. Low for ranking and empty states, which were not read.

## Notifications

### CAP-notifications: Notifications

**What it does:** A member sees activity such as replies, follows, and likes, and can open notification settings.

**Who uses it:** Members. The screen requires a session `src/Navigation.tsx:939`. The route is `/notifications` `src/routes.ts:14`. Unread counts come from `app.bsky.notification.getUnreadCount` `lexicons/app/bsky/notification/getUnreadCount.json`.

**Rules and limits:**

- The screen loads grouped notifications `src/screens/Notifications/index.tsx:25`.
- Push registration is sent to a notification service via an atproto proxy header `src/lib/constants.ts:296`.
- A moderation-inbox badge shows "99+" once the unread count reaches 100 `src/lib/constants.ts:81`.

**Platform differences:** Phones can receive a push (see [platforms.md](platforms.md)). The web screen is the same route with `requireAuth`.

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| No notification-list error sentence was read in this pass | Unknown | `src/screens/Notifications/index.tsx` |

**Switches:** `ImportContactsSettingsDisable` also hides a contacts row inside the notifications list `src/screens/Notifications/components/PageList.tsx:559`.

**Related:** [CAP-moderation](#cap-moderation-moderation-and-age-rules) for the separate moderation inbox.

**Where in the code:** `src/screens/Notifications/index.tsx`, `lexicons/app/bsky/notification/listNotifications.json`

**Confidence:** Medium. The entry points were read. Individual notification types were not listed one by one.

## Messages

### CAP-messages: Messages

**What it does:** Members send direct messages and, when the switch allows, group messages. Each person chooses who may message them and who may invite them to a group.

**Who uses it:** Members. Messages require a session `src/Navigation.tsx:944`. The chat service is `https://api.bsky.chat` `src/lib/constants.ts:17`.

**Rules and limits:**

- A message may be 1,000 graphemes `src/lib/constants.ts:71`.
- A group name may be 50 graphemes `src/lib/constants.ts:73`.
- Up to 5 emoji reactions `src/lib/constants.ts:230`.
- Who can message you is everyone, people you follow, or no one. If nothing is saved, the client treats it as people you follow `src/state/queries/messages/actor-declaration.ts:32`.
- The same three choices exist for group invites `src/screens/Messages/Settings.tsx:90`.
- The composer refuses an empty send and a send that is already in flight `src/screens/Messages/components/MessageComposer.tsx:163`.
- Sends are queued and posted with `chat.bsky.convo.sendMessage` `src/state/messages/convo/agent.ts:1160`.

**Platform differences:** On the web, the messages screen uses a split inbox-and-thread layout `src/Navigation.tsx:945`. On iOS, sending flushes a pending autocorrect suggestion first so the uncorrected text is not what gets sent `src/screens/Messages/components/MessageComposer.tsx:204`.

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| Message longer than 1,000 graphemes | Toast: "Message is too long (count/1000)" | `src/screens/Messages/components/MessageComposer.tsx:169` |
| Network failure while sending | The pending message is marked recoverable | `src/state/messages/convo/agent.ts:1197` |
| Other server rejection | The pending message is marked unrecoverable | `src/state/messages/convo/agent.ts:1200` |
| A block exists between the two people | The client invalidates block state. The server text it matches is "block between recipient and sender". | `src/state/messages/convo/agent.ts:1203` |
| Recipient only accepts messages from people they follow, or has turned messages off | The client recognizes those server texts and does not log them as unknown | `src/state/messages/convo/agent.ts:1218` |

**Switches:** Group chats are hidden when GrowthBook `GroupChatsDisable` is on `src/screens/Messages/Settings.tsx:72`. Age assurance can lock group invites via `groupChatDisabled` `src/screens/Messages/Settings.tsx:73`.

**Related:** [Send a message](journeys/send-message.md). Data: Conversation in [data-model.md](data-model.md).

**Where in the code:** `src/screens/Messages/components/MessageComposer.tsx`, `src/state/messages/convo/agent.ts`, `lexicons/chat/bsky/convo/sendMessage.json`

**Confidence:** High for length, the default audience, and the send call. Medium for the exact sentence a person sees on each server rejection, because several branches match the server text and then do not set a new sentence.

## Safety

### CAP-moderation: Moderation and age rules

**What it does:** A member blocks accounts, mutes accounts or threads, subscribes to labeling services, reports content, and reads a moderation inbox of their own reports and notices about their account. Age rules can block access to the app or to parts of it.

**Who uses it:** Members. Moderation, the inbox, muted accounts, and blocked accounts all require a session `src/Navigation.tsx:210`. Routes start at `/moderation` `src/routes.ts:21`.

**Rules and limits:**

- At most 20 labeling services `src/lib/constants.ts:207`.
- A report reason may be 2,000 graphemes `src/lib/constants.ts:79`.
- The inbox lists reports the member filed and notices on their account, and a notice can be appealed `src/screens/ModerationInbox/Notice.tsx:356`.
- Reports aimed at a labeler are sent to that labeler's service. The default moderation proxy is Bluesky's labeler `src/lib/constants.ts:287`.
- Age assurance can replace the app with a no-access screen `src/view/shell/index.tsx:269`. The app floor is 13, and a region config can be higher `src/ageAssurance/const.ts:14`.
- Debug region fixtures use minimum ages of 13, 16, and 18. Those are debug values, not the live region table `src/ageAssurance/debug.ts:50`.

**Platform differences:** On-device age signals are used on iOS 26 and later and on Android 6 (API 23) and later. Web does not use them and falls back to another provider `src/ageAssurance/const.ts:28`. Android blocks the fine-location permission; location is approximate. See [platforms.md](platforms.md).

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| Age assurance cannot load account data | A "data unavailable" screen replaces the app | `src/view/shell/index.tsx:267` |
| Age assurance grants no access | A no-access screen replaces the app | `src/view/shell/index.tsx:269` |
| Under the region's minimum age at sign-up | Next does nothing, and a banner states the region's minimum age | `src/screens/Signup/StepInfo/index.tsx:118` |

**Switches:** Age-assurance region config, including `minAccessAge`, comes from the server `src/screens/Signup/StepInfo/index.tsx:89`. GrowthBook `AATest` is checked during navigation startup `src/Navigation.tsx:1111`.

**Related:** [CAP-accounts](#cap-accounts-accounts-and-sign-in).

**Where in the code:** `src/screens/Moderation`, `src/screens/ModerationInbox`, `src/ageAssurance/const.ts`, `lexicons/app/bsky/graph/block.json`, `lexicons/com/atproto/moderation`

**Confidence:** Medium. Inbox, age floor, and labeler cap were read. The full label-preference matrix was not.

## Media

### CAP-media: Photos, video, GIFs, and link cards

**What it does:** A post can include photos, one video, a GIF, or a link card. Alt text can be required by the member's own setting.

**Who uses it:** Members, from the composer.

**Rules and limits:**

- Photos: up to 10 per post, longest edge 4,000 pixels, file size 2,000,000 bytes in the post image config `src/lib/constants.ts:108` and `src/view/com/composer/state/composer.ts:175`.
- Alt text may be 2,000 characters `src/lib/constants.ts:77`. Requiring it is off unless the member turns it on `src/state/persisted/schema.ts:171`.
- Video: up to 10 minutes and 300 megabytes (decimal megabytes, not mebibytes) `src/lib/constants.ts:212`. Accepted types include mp4, mpeg, webm, quicktime, and gif `src/lib/constants.ts:220`.
- GIFs are searched through `https://gifs.bsky.app`, which proxies Klipy `src/lib/constants.ts:200`.
- Link cards are fetched from `https://cardyb.bsky.app/v1/extract` in production `src/lib/constants.ts:121`.

**Platform differences:** Web and native image compression are separate switches `src/lib/media/image/compressToFit.ts:18`.

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| Video file is over 300 MB | "The selected video is larger than 300 MB. Please try again with a smaller file." | `src/view/com/composer/state/video.ts:499` |
| Compression fails | "An error occurred while compressing the video." | `src/view/com/composer/state/video.ts:503` |
| The account may not upload video | "You are not allowed to upload videos." | `src/view/com/composer/state/video.ts:514` |
| Video is still rolling out | "Hold up! We're gradually giving access to video, and you're still waiting in line. Check back soon!" | `src/view/com/composer/state/video.ts:517` |
| Daily byte or video cap hit | "You've reached your daily limit for video uploads (too many bytes)" or "(too many videos)" | `src/view/com/composer/state/video.ts:525` |
| The app cannot tell whether upload is allowed | "We were unable to determine if you are allowed to upload videos. Please try again." | `src/view/com/composer/state/video.ts:521` |

**Switches:** Server-side video permission, plus the two compression switches above. The numeric daily caps are not in this repo; the app shows the server's reason.

**Related:** [CAP-posts](#cap-posts-posts-and-threads).

**Where in the code:** `src/lib/constants.ts`, `src/view/com/composer/state/video.ts`, `src/view/com/composer/state/composer.ts`

**Confidence:** High for the limits and the video messages.

## Saved and live

### CAP-bookmarks: Bookmarks

**What it does:** A member saves a post and later opens the saved list at `/saved` `src/routes.ts:96`.

**Who uses it:** Members. The screen records a `bookmarks:view` metric when opened `src/screens/Bookmarks.tsx:51`.

**Rules and limits:**

- Creating or deleting a bookmark updates the list on screen immediately, then confirms with the server `src/state/queries/bookmarks/useBookmarkMutation.ts:44`.
- If the saved post is gone, the list can show a "not found" row `src/screens/Bookmarks.tsx:137`.

**Platform differences:** None found.

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| Create or delete fails | The optimistic bookmark is reverted. Non-network failures are logged. No toast was found in this file. | `src/state/queries/bookmarks/useBookmarkMutation.ts:51` |

**Switches:** none found.

**Related:** Data: Bookmark in [data-model.md](data-model.md).

**Where in the code:** `src/screens/Bookmarks.tsx`, `lexicons/app/bsky/bookmark/createBookmark.json`

**Confidence:** Medium. The screen and the mutation's failure path were read. A member-facing sentence for failure was not found.

### CAP-live: Live status and live events

**What it does:** A profile can show that the person is live. Separately, the app can highlight feeds that are live events.

**Who uses it:** Members viewing a profile, and members whose account is allowed to go live.

**Rules and limits:**

- A live profile status uses the record state `app.bsky.actor.status#live` `src/features/liveNow/index.tsx:135`.
- Whether viewers should see it depends on an allow-list of domains, plus per-account exceptions, from remote app config `src/features/liveNow/index.tsx:158`.
- Live events are a query the app keeps in memory and filters by the member's preferences `src/features/liveEvents/context.tsx:38`.

**Platform differences:** None found in the files read.

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| The status is not a live status, or the host is not allowed | Viewers do not see the live treatment. No error sentence was read. | `src/features/liveNow/index.tsx:165` |

**Switches:** GrowthBook `LiveNowBetaDisable` turns the beta off `src/features/liveNow/index.tsx:64`. A beta dialog is skipped when that switch is on `src/components/dialogs/nuxs/LiveNowBetaDialog.tsx:28`.

**Related:** Data: Actor status in [data-model.md](data-model.md).

**Where in the code:** `src/features/liveNow/index.tsx`, `src/features/liveEvents/context.tsx`, `lexicons/app/bsky/actor/status.json`

**Confidence:** Medium. Display rules were read. The "go live" publishing flow was not read end to end.

### CAP-atmosphere: Atmosphere

**What it does:** A separate area titled Atmosphere, with Discover, Explore, and Apps tabs.

**Who uses it:** Members, and only when a switch is on. The route requires a session `src/Navigation.tsx:195`. The path is `/atmosphere` `src/routes.ts:12`.

**Rules and limits:**

- If `AtmosphereScreenEnable` is off, the screen renders the not-found screen instead of the tabs `src/screens/Atmosphere/index.tsx:32`.
- The same switch hides the entry in the phone drawer and in the desktop left nav `src/view/shell/Drawer.tsx:228`.

**Platform differences:** The entry point differs (drawer versus left nav) but the switch is the same.

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| The switch is off | The screen shows the not-found screen. | `src/screens/Atmosphere/index.tsx:32` |

**Switches:** GrowthBook `AtmosphereScreenEnable`.

**Related:** [CAP-search](#cap-search-search-and-topics).

**Where in the code:** `src/screens/Atmosphere/index.tsx`, `src/view/shell/desktop/LeftNav.tsx`

**Confidence:** Medium. The gate and the three tab titles were read. What each tab lists was not.

## Setup and sharing

### CAP-growth: Getting started

**What it does:** After sign-up the app starts an onboarding flow. There are also screens to find contacts and to scan an invite, and starter packs for a first set of follows.

**Who uses it:** New members. Onboarding is started by a successful `createAccount` `src/screens/Signup/state.ts:357`. Find-contacts is `/find-contacts` `src/routes.ts:97`. Invite scan is `/invite/scan` and requires a session `src/Navigation.tsx:369`.

**Rules and limits:**

- Interests can be required during onboarding when a switch is on `src/screens/Onboarding/StepInterests/index.tsx:38`.
- Importing contacts during onboarding is skipped when `ImportContactsOnboardingDisable` is on `src/screens/Onboarding/index.tsx:50`.
- A "joined this week" figure shown in the product is a hardcoded estimate, 560000 as of 2024-12-18, not a live server count `src/lib/constants.ts:32`.

**Platform differences:** None found in the onboarding entry that was read.

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| No onboarding error sentence was read in this pass | Unknown | `src/screens/Onboarding/index.tsx` |

**Switches:** `ImportContactsOnboardingDisable`, and the interests-required switch in `src/screens/Onboarding/StepInterests/index.tsx:38`.

**Related:** [Create an account](journeys/create-account.md), [CAP-profiles](#cap-profiles-profiles-follows-lists-and-starter-packs).

**Where in the code:** `src/screens/Onboarding/index.tsx`, `src/screens/Signup/state.ts`, `src/features/inviteFriends`

**Confidence:** Medium for the handoff into onboarding and the two switches. Low for the rest of the onboarding steps.

### CAP-settings: Settings

**What it does:** A member changes language, appearance, accessibility, content filters, notification preferences, interests, app icon, app passwords, and beta features.

**Who uses it:** Members. Settings require a session `src/Navigation.tsx:266`. The route is `/settings` `src/routes.ts:16`, with child routes for each group in `src/routes.ts:53`.

**Rules and limits:**

- App passwords, saved feeds, thread preferences, external embeds, and activity privacy are separate screens under settings `src/routes.ts:53`.
- External embeds can be shown or hidden. The stored values are `show` and `hide` `src/state/persisted/schema.ts:9`.
- Beta features have their own screen, and a dialog can show GrowthBook state `src/screens/Settings/BetaFeaturesSettings.tsx` and `src/screens/Settings/components/GrowthbookDialog.tsx`.

**Platform differences:** App icon settings are a native concern (`/settings/app-icon` `src/routes.ts:69`). Web does not install an app icon.

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| No settings-wide error sentence was read in this pass | Unknown | `src/screens/Settings` |

**Switches:** GrowthBook, edited and inspected from the beta and GrowthBook screens above. Many other behaviours are preferences on the account, via `app.bsky.actor.putPreferences` `lexicons/app/bsky/actor/putPreferences.json`.

**Related:** [CAP-accounts](#cap-accounts-accounts-and-sign-in).

**Where in the code:** `src/routes.ts`, `src/screens/Settings`, `src/state/persisted/schema.ts`

**Confidence:** Medium for the map of screens. Low for each individual preference's default.

### CAP-sharing: Sharing and public link pages

**What it does:** People share posts out of the app. The web product also serves an embed snippet, warning pages for risky links, and images used when a starter pack or chat invite is shared.

**Who uses it:** Members sharing from the app. Visitors and other sites hit the public embed and link pages.

**Rules and limits:**

- The embed script is `https://embed.bsky.app/static/embed.js` `src/lib/constants.ts:19`.
- The link service has blocked-link and warning pages. A dev-only preview returns 404 unless `NODE_ENV` is development `bskylink/README.md:23`.
- The card service draws images for a starter pack, a chat invite, and a stack of avatars `bskyogcard/src/routes/index.ts:13`.
- Extra share destinations in the post menu appear only when `ShareDestinationsEnable` is on `src/components/PostControls/ShareMenu/ShareMenuItems.tsx:36`.

**Platform differences:** iOS and Android ship native add-ons for sharing into Bluesky, an iOS share extension path, an App Clip, and a notification extension. See [platforms.md](platforms.md). Web uses the embed and the link pages instead.

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| A shared link is blocked or warned | The link service shows a warning page. Copy lives in the link-warning content file. | `bskylink/src/html/linkWarningContents.ts` |

**Switches:** `ShareDestinationsEnable`.

**Related:** [CAP-posts](#cap-posts-posts-and-threads), [integrations.md](integrations.md).

**Where in the code:** `src/lib/constants.ts`, `bskylink/README.md`, `bskyogcard/src/routes/index.ts`, `modules/Share-with-Bluesky`

**Confidence:** Medium. Service entry points were read. The in-app share sheet's full destination list was not.
