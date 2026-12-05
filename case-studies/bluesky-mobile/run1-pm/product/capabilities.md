---
id: PROD-capabilities
type: product-page
title: social-app capabilities
status: draft
updated: 2026-11-16
source_commit: 9747031e9b73e33d671f3db94dfc0e917bd7864c
---

# Capabilities

Each capability is something a person can accomplish in the Bluesky app. IDs stay stable so later specs can point at them.

The app runs on iOS, Android, and the web. On a phone or tablet with no session, the app shows the logged-out screen instead of the main routes. On the web, only screens marked as requiring a session do that. Notifications and Messages are marked that way. `src/view/shell/createNativeStackNavigatorWithAuth.tsx:124` `src/Navigation.tsx:937`

## Summary

| ID | Capability | Audience | Surface | Confidence |
|----|------------|----------|---------|------------|
| CAP-accounts | Accounts and session | Members | iOS, Android, web | High |
| CAP-home-feeds | Home and feeds | Members; visitors on the web | Home tab, `/` | Medium |
| CAP-posts | Posts and threads | Members; visitors can read on the web | Composer, thread URL | High |
| CAP-profiles | Profiles and follows | Members; visitors can read on the web | Profile tab, `/profile/:name` | High |
| CAP-lists | Lists | Members | `/lists`, list URL | Medium |
| CAP-search | Search and discovery | Members; visitors on the web | Search tab, `/search` | Medium |
| CAP-notifications | Notifications | Members | Notifications tab | Medium |
| CAP-messages | Messages | Members | Messages tab | High |
| CAP-moderation | Moderation and safety | Members | Moderation screens, age gate | Medium |
| CAP-starter-packs | Starter packs, invites, and contacts | Members | Starter pack screens, onboarding | Medium |
| CAP-bookmarks | Bookmarks | Members | `/saved` | Medium |
| CAP-video-live | Video and live | Members | Video feed, live status | Medium |
| CAP-atmosphere | Atmosphere | Members, when the switch is on | `/atmosphere` | Medium |
| CAP-settings | Settings | Members | `/settings` | Medium |
| CAP-sharing | Sharing and link safety | Members, and sites that embed a post | Embed host, link service | Medium |

## Accounts and session

### CAP-accounts: Accounts and session

**What it does:** A person creates an account, signs in, and comes back later. The app can hold more than one account and switch between them. Some accounts are waiting in a signup queue, deactivated, or taken down, and those states replace the normal app.

**Who uses it:** Members, on iOS, Android, and web. A visitor who is not signed in sees the logged-out screen on native, and on the web until they open a screen that requires a session. `src/view/shell/createNativeStackNavigatorWithAuth.tsx:124`

**Rules and limits:**

- Sign-up collects an email, a password, a birth date, and a handle, in that order. A captcha step is included when the server says phone verification is required. `src/screens/Signup/state.ts:18` `src/screens/Signup/state.ts:317`
- A handle on the account's own service must be 3 to 18 characters, letters, numbers, and hyphens, and cannot start or end with a hyphen. The full handle, including the domain, cannot be longer than 253 characters. `src/lib/strings/handles.ts:64` `src/screens/Signup/StepHandle/index.tsx:267`
- After the account is created, onboarding starts. Its steps are profile, interests, suggested accounts, suggested starter packs, find-contacts intro, find contacts, and finished. `src/screens/Onboarding/state.ts:9` `src/screens/Signup/state.ts:357`
- If the access token's scope is `com.atproto.signupQueued`, the app shows a waiting screen and checks the queue every 60 seconds. `src/state/session/session-data.ts:13` `src/screens/SignupQueued.tsx:74`
- If the account status is `takendown` or `deactivated`, that screen replaces the rest of the app on native and web. `src/view/shell/index.tsx:261`
- A taken-down member can submit an appeal. The appeal text cannot be longer than 2,000 characters (counted as graphemes, the visible characters). `src/screens/Takendown.tsx:42` `src/lib/constants.ts:79`
- Sign-in accepts a username or email, a password, and a second-factor code when the server asks for one. The app can also point the username at a hosting provider other than the default `bsky.social`. `src/screens/Login/LoginForm.tsx:312` `src/lib/constants.ts:12`

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| Username left blank | "Please enter your username" | `src/screens/Login/LoginForm.tsx:186` |
| Password left blank | "Please enter your password" | `src/screens/Login/LoginForm.tsx:192` |
| Wrong username or password | "Incorrect username or password" | `src/screens/Login/LoginForm.tsx:160` |
| Bad second-factor code | "Invalid 2FA confirmation code." | `src/screens/Login/LoginForm.tsx:151` |
| The hosting provider cannot be reached | "Unable to contact your service. Please check your Internet connection." | `src/screens/Login/LoginForm.tsx:164` |
| The username cannot be matched to a provider | The form offers to set the hosting provider manually | `src/screens/Login/LoginForm.tsx:336` |
| Email missing at sign-up | "Please enter your email." | `src/screens/Signup/state.ts:279` |
| Email fails the format check | "Your email appears to be invalid." | `src/screens/Signup/state.ts:287` |
| Password missing | "Please choose your password." | `src/screens/Signup/state.ts:295` |
| Handle missing | "Please choose your handle." | `src/screens/Signup/state.ts:303` |
| Birth date missing at submit | "Please enter your date of birth." | `src/screens/Signup/state.ts:313` |
| Captcha required but missing | "Please complete the verification captcha." | `src/screens/Signup/state.ts:325` |
| Server rejects the invite code | "Invite code not accepted. Check that you input it correctly and try again." | `src/screens/Signup/state.ts:366` |
| Handle already taken, invalid password, unsupported domain, or email already taken | The server's own message is shown. Handle problems send the person back to the handle step. | `src/screens/Signup/state.ts:255` `src/screens/Signup/state.ts:377` |
| Reactivating a deactivated account while signed in with an app password | "You're signed in with an App Password. Please sign in with your main password to continue deactivating your account." | `src/screens/Deactivated.tsx:88` |
| Any other failure while reactivating | "Something went wrong, please try again" | `src/screens/Deactivated.tsx:92` |

**Switches:** The default account host is `https://bsky.social`. Staging is `https://staging.bsky.dev`. `src/lib/constants.ts:10` Sign-up can include an invite code. `src/screens/Signup/state.ts:340`

**Related:** [Create an account](journeys/create-account.md). Data: Account and profile in [data-model.md](data-model.md).

**Where in the code:** `src/screens/Login/LoginForm.tsx`, `src/screens/Signup/state.ts`, `src/state/session/index.tsx`, `src/view/shell/index.tsx`

**Confidence:** High. The sign-in, sign-up, queue, deactivated, and taken-down paths were read end to end. The app-password screen itself was not opened.

## Home and feeds

### CAP-home-feeds: Home and feeds

**What it does:** Home is a pager of the feeds a member has pinned. New accounts are set up with Discover ("What's hot") and Following. A video feed exists as a saved feed the app knows about. If nothing is pinned, Home shows an empty state.

**Who uses it:** Members, from the Home tab. On the web the Home route is not marked as requiring a session. What a logged-out visitor actually sees in that feed was not traced. `src/Navigation.tsx:927` `src/view/screens/Home.tsx:93`

**Rules and limits:**

- Pinned feeds come from the member's saved preferences. The selected feed is remembered, and Home asks for notification permission when it is focused. `src/view/screens/Home.tsx:136` `src/view/screens/Home.tsx:141`
- Discover is the feed generator `whats-hot` owned by the Bluesky app account. The video feed is `thevids` on the same account. Following is the saved feed whose value is `following`. `src/lib/constants.ts:168` `src/lib/constants.ts:180`
- A few feed URIs are listed as shut down, including "the-algorithm". `src/lib/constants.ts:196`
- Tapping Home when already there scrolls back to the top (a soft reset) instead of opening a second copy. `src/view/shell/bottom-bar/BottomBar.tsx:108`

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| Preferences or the pinned-feed list are still loading | A spinner, not an error message | `src/view/screens/Home.tsx:107` |
| No feeds are pinned | The no-feeds-pinned screen | `src/screens/Home/NoFeedsPinned.tsx` |

No other user-facing Home error string was found in the Home screen.

**Switches:** `following_v2:enable` turns on a newer Following feed. On iOS and Android it is meant to keep the member's place and hold new posts until they ask to see them. On the web the same flag can render that Home variant, but the place-keeping behavior stays native-only. End-to-end tests force the flag on. `src/features/followingV2/eligibility.ts:21` `src/analytics/features/types.ts:22` A dot on the Home tab when the focused feed has new posts also follows this flag, including on the web. `src/view/shell/bottom-bar/BottomBar.tsx:197`

**Related:** [Publish a post](journeys/publish-a-post.md). Data: Post and feed generator in [data-model.md](data-model.md).

**Where in the code:** `src/view/screens/Home.tsx`, `src/view/com/feeds/FeedPage.tsx`, `src/state/queries/feed.ts`, `src/features/followingV2/eligibility.ts`

**Confidence:** Medium. The Home shell, default feeds, and the Following v2 switch were read. The feed-fetch requests inside `FeedPage` were not.

## Posts and threads

### CAP-posts: Posts and threads

**What it does:** A member writes a post, a reply, or a short thread. Other people can like it, repost it, quote it, or reply, unless the author limited that. A post can include text, images, a gallery, a video, a link card, or another post.

**Who uses it:** Members write posts. On the web, a post has a public URL `/profile/:name/post/:rkey` that is not marked as requiring a session. `src/routes.ts:39`

**Rules and limits:**

- Post text can be empty if there is an embed. Otherwise the limit is 300 graphemes. The stored text can be up to 3,000 bytes. Up to 8 tags, 64 graphemes each, and up to 3 language codes. `lexicons/app/bsky/feed/post.json:24`
- A draft may be longer: 1,000 graphemes. Beyond that it cannot be saved. `src/lib/constants.ts:69` `src/view/com/composer/Composer.tsx:750`
- Images in one post are capped at 10 by `MAX_GALLERY_IMAGES`. The shared post image config is 4,000 pixels on a side and 2,000,000 bytes. `src/view/com/composer/state/composer.ts:175` `src/lib/constants.ts:108`
- Video must be 10 minutes or less and at most 300 megabytes. Accepted types include mp4, mpeg, webm, quicktime, and gif. `src/lib/constants.ts:212` `src/view/com/composer/Composer.tsx:452`
- Alt text can be up to 2,000 characters. If the member turned on "require alt text", a post with an image, GIF, or video and no alt text does not send. `src/lib/constants.ts:77` `src/view/com/composer/Composer.tsx:944` `src/state/preferences/alt-text-required.tsx:27`
- Reply rules live on a threadgate record whose key matches the root post. An empty allow-list means nobody can reply. Up to 5 rules. The author can hide up to 300 replies. Who can quote the post is a separate postgate record. An empty or missing embedding rule means anyone can embed it. `lexicons/app/bsky/feed/threadgate.json` `lexicons/app/bsky/feed/postgate.json:32`
- After the post is saved, the app waits for the AppView to show the new thread. If that wait fails, the post was still published. `src/view/com/composer/Composer.tsx:1080`

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| Video longer than 10 minutes | "Videos must be 10 minutes or less." | `src/view/com/composer/Composer.tsx:452` |
| Alt text required and missing on an image | "One or more images is missing alt text." | `src/view/com/composer/Composer.tsx:944` |
| Alt text required and missing on a GIF | "One or more GIFs is missing alt text." | `src/view/com/composer/Composer.tsx:947` |
| Alt text required and missing on a video | "One or more videos is missing alt text." | `src/view/com/composer/Composer.tsx:954` |
| The parent reply was deleted | "We're sorry! The post you are replying to has been deleted." | `src/view/com/composer/Composer.tsx:1139` |
| The author disabled quote posts | "This post's author has disabled quote posts." | `src/view/com/composer/Composer.tsx:1141` |
| Other publish failure | The cleaned server message is shown in the composer | `src/view/com/composer/Composer.tsx:1134` |
| Draft text over 1,000 graphemes | "One or more posts are too long to save as a draft..." | `src/view/com/composer/Composer.tsx:750` |
| Too many drafts, or the save failed | "You've reached the maximum number of drafts" or "Failed to save draft" | `src/view/com/composer/Composer.tsx:737` |
| Thread has empty posts | "Your thread has empty posts that will be skipped..." and the member can post anyway | `src/view/com/composer/Composer.tsx:1568` |
| Success | "Your post was sent", "Your reply was sent", or "Your posts were sent", with View | `src/view/com/composer/Composer.tsx:1235` |

**Switches:** `composer:language_detection:enable`, `post_gallery_embed:enable`. `src/analytics/features/types.ts:17` The require-alt-text preference is per device. `src/state/preferences/alt-text-required.tsx:29`

**Related:** [Publish a post](journeys/publish-a-post.md). Data: Post in [data-model.md](data-model.md).

**Where in the code:** `src/view/com/composer/Composer.tsx`, `lexicons/app/bsky/feed/post.json`, `src/view/screens/PostThread.tsx`

**Confidence:** High for the composer limits and the messages above. The lower-level `post()` writer was not opened line by line.

## Profiles and follows

### CAP-profiles: Profiles and follows

**What it does:** Each account has a profile: display name, description, avatar, banner, pronouns, website, and up to 10 links. A member follows or unfollows another account. The profile shows followers, follows, and people you both know.

**Who uses it:** Members. Profile URLs on the web (`/profile/:name`, followers, follows) are not marked as requiring a session. `src/routes.ts:33`

**Rules and limits:**

- Display name is at most 64 graphemes. Description is at most 256. Pronouns are at most 20. Avatar and banner are PNG or JPEG, at most 1,000,000 bytes. `lexicons/app/bsky/actor/profile.json:19` `src/lib/constants.ts:63`
- Follow writes a follow record on the member's own account host. The button updates immediately, then the write catches up. Duplicate follows are ignored by the AppView. `src/state/queries/profile.ts:379` `lexicons/app/bsky/graph/follow.json`
- After a follow, the app asks for up to 8 suggested accounts related to the person just followed. `src/state/queries/profile.ts:370`
- Mute is separate from unfollow. A full mute clears a repost-only mute. `src/state/queries/profile.ts:476`

**Errors users can hit:**

No user-facing error string was found in the follow mutation. A failed follow would leave the optimistic "pending" state until the queue finishes; the failure message itself was not in the file that was read. `src/state/queries/profile.ts:396`

**Switches:** `follow_sort:enable` is defined. It was not traced into the profile screen. `src/analytics/features/types.ts:21`

**Related:** [Follow someone](journeys/follow-someone.md). Data: Profile and follow in [data-model.md](data-model.md).

**Where in the code:** `src/screens/Profile/`, `src/state/queries/profile.ts`, `lexicons/app/bsky/actor/profile.json`

**Confidence:** High for the follow action and the profile field limits. The profile screen layout was not read screen by screen.

## Lists

### CAP-lists: Lists

**What it does:** A member keeps a named list of accounts. A list is for moderation (mute or block everyone on it), for curation (a list feed, or who may reply), or for reference (the people inside a starter pack).

**Who uses it:** Members, at `/lists` and `/profile/:name/lists/:rkey`. `src/routes.ts:19` `src/routes.ts:37`

**Rules and limits:**

- A list needs a name, 1 to 64 characters, and a purpose. The purposes are `modlist`, `curatelist`, and `referencelist`. `lexicons/app/bsky/graph/list.json:15` `lexicons/app/bsky/graph/defs.json:3` `lexicons/app/bsky/graph/defs.json:77` `lexicons/app/bsky/graph/defs.json:223`
- The list view's description, when present, is at most 300 graphemes. `lexicons/app/bsky/graph/defs.json:59`

**Errors users can hit:**

No user-facing error string was found in the list lexicon. The list screens were not opened.

**Switches:** none found in the files read for this area.

**Related:** [Follow someone](journeys/follow-someone.md) uses the same social graph. Data: List in [data-model.md](data-model.md).

**Where in the code:** `lexicons/app/bsky/graph/list.json`, `src/view/com/lists/`, `src/state/queries/list.ts`

**Confidence:** Medium. Purposes and name limits come from the schema. The screens that create a list were not read.

## Search and discovery

### CAP-search: Search and discovery

**What it does:** Search finds people and posts. Hashtags and topics have their own pages. On the web the screen's title is "Explore".

**Who uses it:** Members, and visitors on the web. The Search route is not marked as requiring a session. `src/Navigation.tsx:932` `src/routes.ts:12` `src/routes.ts:80`

**Rules and limits:**

- Post search and actor search are separate API calls (`searchPosts`, `searchActors`). A newer post search, `searchPostsV2`, is also in the schema set. `lexicons/app/bsky/feed/searchPosts.json` `src/state/queries/search-posts-v2.ts`
- Trending topics are tied to the account `trending.bsky.app`. How many topics to show can be a remote value. `src/lib/constants.ts:165` `src/analytics/features/types.ts:32`

**Errors users can hit:**

No user-facing search error string was captured. The Search screen modules were not read for failures.

**Switches:** `trending_discover:values` and `trending_explore_topics_count:value`. `src/analytics/features/types.ts:31`

**Related:** no journey in this pass. Data: Post and profile in [data-model.md](data-model.md).

**Where in the code:** `src/screens/Search/`, `src/routes.ts`, `src/state/queries/actor-search.ts`

**Confidence:** Medium. Routes and the Explore title are certain. Ranking and empty states were not read.

## Notifications

### CAP-notifications: Notifications

**What it does:** A signed-in member gets an activity list: likes, reposts, follows, mentions, replies, quotes, and a few less obvious reasons such as a verification change or a contact match. The tab shows an unread count. The member can mark them seen and choose what pushes to the phone.

**Who uses it:** Members. The screen requires a session. `src/Navigation.tsx:939`

**Rules and limits:**

- Known reasons include like, repost, follow, mention, reply, quote, starterpack-joined, verified, unverified, like-via-repost, repost-via-repost, subscribed-post, and contact-match. `lexicons/app/bsky/notification/listNotifications.json:105`
- The app can register and unregister a push token. `lexicons/app/bsky/notification/registerPush.json`
- Unread badges show "99+" once the count reaches 100. The same cap is used for the moderation inbox badge. `src/lib/constants.ts:81`

**Errors users can hit:**

No user-facing notification error string was captured. The notification list screen was not opened.

**Switches:** Notification preferences have their own settings screen. `src/screens/Settings/NotificationSettings/` Home asks for push permission when the member lands there. `src/view/screens/Home.tsx:141`

**Related:** [Publish a post](journeys/publish-a-post.md) and [Follow someone](journeys/follow-someone.md) are what create most of these alerts.

**Where in the code:** `src/screens/Notifications/`, `lexicons/app/bsky/notification/listNotifications.json`, `src/state/queries/notifications/unread.tsx`

**Confidence:** Medium. The reason list and the auth gate were read. The row rendering was not.

## Messages

### CAP-messages: Messages

**What it does:** Signed-in members talk in a direct conversation or a group. A new conversation can sit as a request until it is accepted. Groups can be locked, muted, and joined by a link.

**Who uses it:** Members. Messages requires a session. `src/Navigation.tsx:944`

**Rules and limits:**

- A message is at most 1,000 graphemes (10,000 bytes in the schema). A group name is at most 50 graphemes. `src/lib/constants.ts:71` `lexicons/chat/bsky/convo/defs.json`
- An empty message with no embed is not sent. A second tap while the first send is still clearing the box is ignored. `src/screens/Messages/components/MessageComposer.tsx:164` `src/state/messages/convo/agent.ts:1032`
- Conversation status is `request` or `accepted`. Sending a message moves a request to accepted locally. Kind is `direct` or `group`. Lock status is `unlocked`, `locked`, or `locked-permanently`. `lexicons/chat/bsky/convo/defs.json` `src/state/messages/convo/agent.ts:1046`
- On the Bluesky service (not a self-hosted account), if the server is checking email confirmation, the email is unconfirmed, and the profile was created on or after 18 November 2024 19:00 UTC, the member must verify email before starting a chat. The composer is also not editable in that state. `src/state/email-verification.tsx:39` `src/screens/Messages/ChatList.tsx:169` `src/screens/Messages/components/MessageComposer.tsx:75`
- Age assurance can disable chat, and the long-press menu on the Messages tab does nothing in that case. `src/ageAssurance/types.ts:53` `src/view/shell/bottom-bar/BottomBar.tsx:154`
- The send goes to the chat service through `chat.bsky.convo.sendMessage`. A network failure is treated as recoverable and can be retried in a batch. Other failures are unrecoverable. `src/state/messages/convo/agent.ts:1160` `src/state/messages/convo/agent.ts:1197`

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| Message longer than 1,000 graphemes | "Message is too long (N/1000)" | `src/screens/Messages/components/MessageComposer.tsx:169` |
| Starting a chat before email is verified, when the rule applies | "Before you can message another user, you must first verify your email." | `src/screens/Messages/ChatList.tsx:169` |
| The server says a block exists between the people | The send is unrecoverable and the app invalidates block state. This function does not show a toast. | `src/state/messages/convo/agent.ts:1203` |
| "Account is disabled" | The conversation is disabled | `src/state/messages/convo/agent.ts:1212` |
| Recipient requires messages from people they follow, or has disabled incoming messages, or the account or convo does not exist | The send is unrecoverable. No toast is raised in this function. | `src/state/messages/convo/agent.ts:1215` |
| Network failure while sending | Marked recoverable so it can be retried | `src/state/messages/convo/agent.ts:1197` |

**Switches:** `group_chats:disable`. `src/analytics/features/types.ts:16` Chat can also be turned off by age assurance. `src/ageAssurance/types.ts:54`

**Related:** [Send a message](journeys/send-a-message.md). Data: Conversation and message in [data-model.md](data-model.md).

**Where in the code:** `src/screens/Messages/`, `src/state/messages/convo/agent.ts`, `lexicons/chat/bsky/convo/defs.json`

**Confidence:** High for the length limit, the email rule, and the send failure branches. The on-screen failed-message bubble was not opened.

## Moderation and safety

### CAP-moderation: Moderation and safety

**What it does:** A member can mute or block accounts and lists, hide a thread, and set who may reply. Labels from moderation services change what is shown. The app also has an age gate: if access is "none", or if account data for the check failed, the normal app does not open. A moderation inbox lists reports and actioned subjects.

**Who uses it:** Members. Who is meant to use the reports tab, as opposed to the notices about their own account, was not settled. See [open questions](open-questions.md).

**Rules and limits:**

- Account status `takendown` or `deactivated` replaces the shell before age assurance runs. If age-assurance account data failed, the member sees a data-unavailable screen. If access is `none`, they see a no-access screen. `src/view/shell/index.tsx:261`
- Age status is unknown, pending, assured, or blocked. Access is unknown, none, safe, or full. Flags include adult content off, chat off, and group chat off. `src/ageAssurance/types.ts:22` `src/ageAssurance/types.ts:50`
- A member can subscribe to at most 20 labelers. `src/lib/constants.ts:207`
- Thread reply rules and quote rules are the threadgate and postgate records described under posts. `lexicons/app/bsky/feed/threadgate.json`
- The inbox unread badge uses the same 99+ cap as notifications. `src/view/shell/desktop/LeftNav.tsx:697`

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| Account status is taken down | The appeal screen replaces the app | `src/screens/Takendown.tsx:30` |
| Age assurance access is none | No-access screen instead of the app | `src/view/shell/index.tsx:269` |
| Age assurance cannot load account data | Data-unavailable screen | `src/view/shell/index.tsx:267` |
| Appeal text over 2,000 graphemes | The submit button is disabled | `src/screens/Takendown.tsx:78` |

The exact copy on the no-access screen was not opened.

**Switches:** Age assurance config comes from the server (`getConfig`, `getState`) and from on-device age signals that stay on the device and are tied to the region where they were captured. `lexicons/app/bsky/ageassurance/getConfig.json` `src/ageAssurance/types.ts:7` Labeler subscriptions are sent on AppView requests. `src/state/session/clients.ts:20`

**Related:** [Publish a post](journeys/publish-a-post.md) for reply and quote limits. Data: labels and threadgate in [data-model.md](data-model.md).

**Where in the code:** `src/view/shell/index.tsx`, `src/ageAssurance/types.ts`, `src/lib/moderation.ts`, `src/screens/ModerationInbox/index.tsx`

**Confidence:** Medium. The gates that block the app were read. The label-by-label behavior in `src/lib/moderation.ts` was not.

## Starter packs, invites, and contacts

### CAP-starter-packs: Starter packs, invites, and contacts

**What it does:** A member can publish a starter pack: a named list of accounts, plus up to three feeds, that a new person can join from. Onboarding can suggest starter packs and can offer to find contacts. There is an invite scanner and a find-contacts flow.

**Who uses it:** Members, and a new member during onboarding. A starter pack has a public URL. `src/routes.ts:91` `src/screens/Onboarding/state.ts:9`

**Rules and limits:**

- The pack needs a name (1 to 50 graphemes) and a list. It can attach at most 3 feeds. `lexicons/app/bsky/graph/starterpack.json:14`
- The wizard's people limit defaults to 150 and is capped at 500, even if the remote config asks for more. `src/screens/StarterPack/Wizard/State.tsx:132` `src/lib/constants.ts:21`
- The list inside a starter pack uses the reference-list purpose. `lexicons/app/bsky/graph/defs.json:223`
- Opening a `/start/:name/:rkey` link while signed in sends the member to the starter pack screen. `src/view/screens/Home.tsx:74`

**Errors users can hit:**

The invalid-invite-code message during sign-up is listed under accounts. No separate starter-pack wizard error string was captured.

**Switches:** `starter_packs:config` supplies the people limit. `src/analytics/features/types.ts:30` `import_contacts:onboarding:disable` and `import_contacts:settings:disable` can turn contact import off. `src/analytics/features/types.ts:13` `onboarding:interests:required:enable` can require the interests step. `src/analytics/features/types.ts:23`

**Related:** [Create an account](journeys/create-account.md). Data: Starter pack in [data-model.md](data-model.md).

**Where in the code:** `src/screens/StarterPack/`, `src/screens/Onboarding/`, `src/features/inviteFriends/`

**Confidence:** Medium. Limits and onboarding step names were read. The wizard steps after the limit were not.

## Bookmarks

### CAP-bookmarks: Bookmarks

**What it does:** A member saves a post and later opens the saved list at `/saved`.

**Who uses it:** Members. `src/routes.ts:96` `src/Navigation.tsx:691`

**Rules and limits:**

- Saving sends the post URI and CID to `app.bsky.bookmark.createBookmark` on the AppView. Removing sends the URI. The heart (the post's saved state) flips immediately and flips back if the call fails. `src/state/queries/bookmarks/useBookmarkMutation.ts:31`

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| Create or delete fails | The saved state reverts. A non-network failure is logged. No toast was found in this mutation. | `src/state/queries/bookmarks/useBookmarkMutation.ts:51` |

**Switches:** none found.

**Related:** [Publish a post](journeys/publish-a-post.md). Data: Bookmark in [data-model.md](data-model.md).

**Where in the code:** `src/screens/Bookmarks.tsx`, `src/state/queries/bookmarks/useBookmarkMutation.ts`, `lexicons/app/bsky/bookmark/createBookmark.json`

**Confidence:** Medium. The mutation was read. The saved-list screen was not.

## Video and live

### CAP-video-live: Video and live

**What it does:** Members can watch a video feed, attach a video to a post, and set a live status that points at an allowed livestream host. The video tab bar hides while the video feed is open.

**Who uses it:** Members. The video feed route is `/video-feed`. `src/routes.ts:95` `src/Navigation.tsx:750`

**Rules and limits:**

- Post video limits are under posts: 10 minutes, 300 megabytes. Uploads go to `https://video.bsky.app`. `src/lib/constants.ts:209`
- The known video feed is the `thevids` generator. `src/lib/constants.ts:170`
- Live status is off when `live_now_beta:disable` is on, or when there is no signed-in account. Allowed hosts start as twitch.tv, stream.place, bluecast.app, youtube.com, substack.com, and beehiiv.com, plus hosts from app config, with per-account exceptions. `src/features/liveNow/index.tsx:35` `src/features/liveNow/index.tsx:64`

**Errors users can hit:**

The over-length video message is listed under posts. No separate live-status error string was captured in the config hook.

**Switches:** `live_now_beta:disable`. `src/analytics/features/types.ts:15` App config can add hosts. `src/features/liveNow/index.tsx:60`

**Related:** [Publish a post](journeys/publish-a-post.md).

**Where in the code:** `src/screens/VideoFeed/`, `src/features/liveNow/index.tsx`, `lexicons/app/bsky/video/uploadVideo.json`

**Confidence:** Medium. Limits, the feed URI, and the live-host rules were read. The player screen was not.

## Atmosphere

### CAP-atmosphere: Atmosphere

**What it does:** A separate tab and URL for an activity timeline and an explore list of other apps. The schemas are unpublished on purpose, so they are copied into this repo instead of downloaded with the rest.

**Who uses it:** Members, and only when `atmosphere_screen:enable` is on. The desktop nav checks that flag before showing the item. `src/view/shell/desktop/LeftNav.tsx:706` `src/routes.ts:13`

**Rules and limits:**

- The activity timeline is `getAtmosphereTimelineV2`, using the signed-in AppView. "View all" on a group loads 25 subjects at a time through `getAtmosphereRecordViews`. The Apps tab is opened from Explore's "See more". `lexicons/README.md:39`
- The route exists in the native tab list even when the flag is off. Whether the tab is visible was confirmed for the desktop nav, not for every phone layout. `src/Navigation.tsx:685`

**Errors users can hit:**

No user-facing Atmosphere error string was found in the files read. An unscoped lexicon update fails when it tries to download these unpublished schemas. That is a developer failure, not a member-facing one. `lexicons/README.md:35`

**Switches:** `atmosphere_screen:enable`. `src/analytics/features/types.ts:24`

**Related:** no journey in this pass.

**Where in the code:** `src/screens/Atmosphere/`, `lexicons/README.md`, `src/view/shell/desktop/LeftNav.tsx`

**Confidence:** Medium for the flag and the schema notes. The screen components were not read.

## Settings

### CAP-settings: Settings

**What it does:** A member changes language, appearance, accessibility, content and media, privacy, notifications, interests, app icon, app passwords, and beta features. External embed preferences and the Following feed have their own screens.

**Who uses it:** Members, at `/settings` and the screens under it. `src/routes.ts:16` `src/screens/Settings/Settings.tsx`

**Rules and limits:**

- The settings list includes account, privacy and security, content and media, notification, appearance, accessibility, language, and about. `src/screens/Settings/`
- Beta features are the GrowthBook flags whose rules target the beta-user attribute, and only the ones with a written description. Today those descriptions exist for "Social proofing on posts" and, on native, "Keep your place in the Following feed". `src/analytics/features/index.ts:92` `src/analytics/features/index.ts:178`
- App passwords are a separate settings screen. Signing in with one blocks reactivating a deactivated account. `src/screens/Settings/AppPasswords.tsx` `src/screens/Deactivated.tsx:85`

**Errors users can hit:**

No settings-wide error string was captured. The deactivated-account app-password message is under accounts.

**Switches:** This is where several of the flags in [integrations.md](integrations.md) become visible to a beta member. `src/screens/Settings/BetaFeaturesSettings.tsx`

**Related:** every other capability has at least one preference here.

**Where in the code:** `src/screens/Settings/`, `src/state/preferences/`, `src/analytics/features/index.ts`

**Confidence:** Medium. The screen list and the beta-feature rule were read. Each settings form was not.

## Sharing and link safety

### CAP-sharing: Sharing and link safety

**What it does:** Other websites can embed a Bluesky post. The app builds link cards for URLs inside posts. A separate link service can warn or block a URL before the app saves it. Sharing a post out of the app can be turned on by a flag.

**Who uses it:** Members composing a post, and anyone who embeds a post on another site.

**Rules and limits:**

- The embed service is `https://embed.bsky.app`, and the script is `/static/embed.js`. `src/lib/constants.ts:18`
- Link cards are fetched from `https://cardyb.bsky.app/v1/extract`. In local development the app uses the staging card host instead. Favicons come from the same host, at most 64 pixels. `src/lib/constants.ts:121` `src/lib/constants.ts:136`
- `bskylink` exposes `GET /safelink/check`. The caller passes `u`. A non-http(s) URL returns 400 `InvalidUrl`. If Safelink is disabled, the action is `none`. Otherwise the action is the rule's action, or `none` when the rule is ok. Rule details are not returned. `bskylink/src/routes/safelinkCheck.ts:13`
- The web app itself is served by the `bskyweb` Go service, either from files baked into the binary or from a build stored in S3 for a specific commit. `bskyweb/README.md:46`
- Quote and embed permission on a single post is the postgate record. `lexicons/app/bsky/feed/postgate.json:23`

**Errors users can hit:**

| When | Message or outcome | Code |
|------|--------------------|------|
| Safelink check gets a bad `u` | HTTP 400, message `"u" parameter must be an http(s) URL` | `bskylink/src/routes/safelinkCheck.ts:21` |
| Author disabled embedding | The composer shows "This post's author has disabled quote posts." | `src/view/com/composer/Composer.tsx:1141` |

The member-facing warning page copy was not read. The preview routes are documented as blocked and warning pages. `bskylink/README.md`

**Switches:** `share_destinations:enable`. `src/analytics/features/types.ts:25` Safelink can be turned off in the link service config, and then every check returns `none`. `bskylink/src/routes/safelinkCheck.ts:29` `FEATURE_GATE_BOOTSTRAP` can turn off the GrowthBook snapshot that `bskyweb` embeds in the web page. `bskyweb/README.md:81`

**Related:** [Publish a post](journeys/publish-a-post.md).

**Where in the code:** `bskyembed/`, `bskylink/src/routes/safelinkCheck.ts`, `bskyweb/README.md`, `src/lib/constants.ts`

**Confidence:** Medium. The check route, embed host, and card host were read. The warning-page copy and the embed player were not.
