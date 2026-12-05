---
id: PROD-open-questions
type: product-page
title: Open questions about social-app
status: draft
updated: 2026-11-16
---

# Open questions

Things the code could not answer. Take these to engineering or the product owner, then record the answer in the relevant page and delete the row.

| # | Question | Why it matters | Where we looked | Ask |
|---|----------|----------------|-----------------|-----|
| 1 | Who is the moderation inbox for? It loads reports and actioned subjects. Is the reports tab for labeler operators, for members who filed reports, or for both? | The first profile treated "moderators" as an audience. The code does not confirm that. | `src/screens/ModerationInbox/index.tsx` | Safety or moderation |
| 2 | What do age-assurance access levels `safe` and `full` allow, and where is the per-region age table? `none` blocks the app. The region math is delegated to `@bsky/sdk`. | A spec about adult content or chat cannot say who is included until this is known. | `src/ageAssurance/types.ts` `src/view/shell/index.tsx` | Trust and safety |
| 3 | Signup defines `is13` and `is18`, and nothing else in `src/` calls them. Does the birth-date step block under-13 accounts, or does only age assurance do that? | The sign-up journey cannot state a minimum age today. | `src/screens/Signup/state.ts` | Identity |
| 4 | Is Following v2's "keep your place" behavior on for anyone in production, and does the web Home fork change what members see? The flag description promises place-keeping on native only. A comment says more checks are still to come. | Home is the first screen. Two implementations exist. | `src/features/followingV2/eligibility.ts` `src/analytics/features/index.ts` | Home feed |
| 5 | What does a logged-out visitor actually see on web Home? The route does not require a session, but Home waits on preferences and pinned feeds, which may be empty without an account. | Visitors are an audience. Their landing experience is not pinned down. | `src/view/screens/Home.tsx` `src/view/shell/createNativeStackNavigatorWithAuth.tsx` | Web |
| 6 | Does any screen still show `JOINED_THIS_WEEK` (560,000 as of 18 December 2024)? | If it is on a marketing surface, the number is stale. | `src/lib/constants.ts` | Growth |
| 7 | What does the member see when a message fails as unrecoverable (block, disabled account, recipient not accepting messages)? The sender marks the failure. The bubble was not opened. | The message journey's failure copy is incomplete. | `src/state/messages/convo/agent.ts` | Chat |
| 8 | What is on the Atmosphere screen beyond the unpublished schema notes (activity items, actor groups, an apps gallery)? | It is a flagged surface with its own tab. The components were not read. | `lexicons/README.md` `src/screens/Atmosphere/` | Atmosphere |
