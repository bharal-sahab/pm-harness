---
id: PROD-domain-glossary
type: product-page
title: social-app glossary
status: draft
updated: 2026-11-16
source_commit: 9747031e9b73e33d671f3db94dfc0e917bd7864c
---

# Glossary

Business terms as this product uses them. The code name is there so a ticket is recognizable.

| Term | Meaning in this product | Also called | Code name | Defined in |
|------|-------------------------|-------------|-----------|------------|
| Handle | The name in the URL and on the profile, such as `name.bsky.social`. It can change. | Username | `handle` | `src/lib/strings/handles.ts:54` |
| Account | The signed-in identity, including the host it lives on and the session | User, when engineers are being loose | `SessionAccount` | `src/state/session/types.ts:5` |
| Profile | The public card: name, bio, picture, banner | Actor, in the schema | `app.bsky.actor.profile` | `lexicons/app/bsky/actor/profile.json:3` |
| Post | A piece of text plus optional images, video, link, or quote | The composer calls it a post | `app.bsky.feed.post` | `lexicons/app/bsky/feed/post.json:3` |
| Thread | A root post and its replies | | `reply` on the post, plus threadgate | `lexicons/app/bsky/feed/post.json:50` |
| Reply controls | Who is allowed to reply | Threadgate | `app.bsky.feed.threadgate` | `lexicons/app/bsky/feed/threadgate.json` |
| Quote controls | Who is allowed to embed or quote the post | Postgate | `app.bsky.feed.postgate` | `lexicons/app/bsky/feed/postgate.json:23` |
| Following feed | Posts from accounts you follow | Timeline | saved feed value `following` | `src/lib/constants.ts:180` |
| Discover | The default algorithmic home feed | What's hot, Explore is the web title of Search, not of this feed | `whats-hot` | `src/lib/constants.ts:168` |
| Custom feed | A feed made by someone, that a member can pin | Feed generator | `app.bsky.feed.generator` | `src/lib/constants.ts:168` |
| List | A named set of accounts, used to moderate, curate, or fill a starter pack | | `app.bsky.graph.list` | `lexicons/app/bsky/graph/defs.json:3` |
| Moderation list | A list you mute or block as a group | Modlist | `modlist` | `lexicons/app/bsky/graph/defs.json:3` |
| Starter pack | A shareable list of accounts and up to three feeds, meant for new members | | `app.bsky.graph.starterpack` | `lexicons/app/bsky/graph/starterpack.json:3` |
| Label | A mark from a moderation service, or a warning the author put on their own post | Content warning, when it is self-applied | `com.atproto.label` | `lexicons/app/bsky/feed/post.json:62` |
| Labeler | A service the member subscribes to, up to 20, whose labels the app applies | | `labeler` | `src/lib/constants.ts:207` |
| Chat request | A conversation that has not been accepted yet. Sending accepts it locally | | status `request` | `src/state/messages/convo/agent.ts:1046` |
| App password | A limited password for third-party clients. It cannot reactivate a deactivated account | | App Password | `src/screens/Deactivated.tsx:88` |
| Age assurance | The check that can block the app, turn off adult content, or turn off chat | | `AgeAssuranceAccess` | `src/ageAssurance/types.ts:22` |
| Atmosphere | An activity timeline and an apps explore surface, behind a flag | | `atmosphere_screen:enable` | `src/analytics/features/types.ts:24` |
| Bookmark | A post the member saved for later | Saved | `app.bsky.bookmark` | `src/state/queries/bookmarks/useBookmarkMutation.ts:33` |

## Easily confused

- **Handle vs account id:** The handle is what people type. The DID is the permanent id. Follows and messages are stored against the DID. `src/state/queries/profile.ts:429`
- **Discover vs Explore:** Discover is a home feed (`whats-hot`). On the web, the Search tab's title is "Explore". `src/lib/constants.ts:168` `src/Navigation.tsx:934`
- **Mute vs block vs unfollow:** Unfollow stops their posts appearing because you follow them. Mute hides them without removing the follow record. Block is a separate graph record used for moderation. The follow mutation and the mute mutation are different calls. `src/state/queries/profile.ts:396` `src/state/queries/profile.ts:447`
- **Threadgate vs postgate:** Threadgate limits replies. Postgate limits quotes and embeds. `lexicons/app/bsky/feed/threadgate.json` `lexicons/app/bsky/feed/postgate.json:23`
- **Deactivated vs taken down:** Deactivated is something the member can reverse with `activateAccount`, unless they are on an app password. Taken down is a moderation state. The member can submit an appeal. `src/screens/Deactivated.tsx:75` `src/screens/Takendown.tsx:45`
- **AppView vs account host:** The host stores the member's own records. The AppView is the index the feed is read from. A post can be saved and still not show in the thread for a moment. `src/view/com/composer/Composer.tsx:1080`
