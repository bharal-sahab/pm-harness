---
id: JRN-send-message
type: journey
title: Send a direct message
status: draft
updated: 2026-11-16
source_commit: 9747031e9b73e33d671f3db94dfc0e917bd7864c
capabilities: [CAP-messages]
---

# Journey: Send a direct message

**Actor:** A member  **Trigger:** They open a conversation  **Outcome:** The other person has the message in that chat

## The flow

```mermaid
sequenceDiagram
  actor Member
  participant App as BlueskyApp
  participant Chat as ChatService
  Member->>App: Types a message
  App->>App: Check length and emptiness
  App->>Chat: sendMessage
  Chat-->>App: Message id or an error
```

## Step by step

| # | What the user does or sees | What the system does | Code |
|---|----------------------------|----------------------|------|
| 1 | Opens Messages. | The screen requires a session. On the web it is a split inbox and thread. | `src/Navigation.tsx:944` |
| 2 | Types. | Empty text with no attachment is ignored. A second send while one is in flight is ignored. | `src/screens/Messages/components/MessageComposer.tsx:164` |
| 3 | Sends. | Over 1,000 graphemes, a toast appears and nothing is sent. Otherwise the text is handed to `onSendMessage`. | `src/screens/Messages/components/MessageComposer.tsx:167` |
| 4 | The message appears in the thread. | The chat client calls `chat.bsky.convo.sendMessage` with the conversation id. On success the message is shown before the live event log catches up. | `src/state/messages/convo/agent.ts:1160` |

## Business rules

- The chat service is `https://api.bsky.chat`, separate from the account host `src/lib/constants.ts:17`.
- If a person has never set who can message them, the client treats the setting as "people I follow" `src/state/queries/messages/actor-declaration.ts:35`.
- The settings screen offers Everyone, People I follow, and No one `src/screens/Messages/Settings.tsx:75`.
- Group chats disappear when `GroupChatsDisable` is on. Age assurance can lock group invites `src/screens/Messages/Settings.tsx:72`.

## What can go wrong

| Situation | What the user experiences | What the system does | Code |
|-----------|---------------------------|----------------------|------|
| Message too long | Toast: "Message is too long (count/1000)". | Send does not start. | `src/screens/Messages/components/MessageComposer.tsx:169` |
| The network drops | The message stays pending and is marked recoverable. | Statuses in a known network-failure set take this branch. | `src/state/messages/convo/agent.ts:1197` |
| The other person blocked them | The client refreshes block state. The server text it matches is "block between recipient and sender". | Failure is unrecoverable. | `src/state/messages/convo/agent.ts:1203` |
| The recipient only accepts messages from people they follow, or has messages turned off | The send fails. The client recognizes those server sentences. | A dedicated toast for each sentence was not found in this function. | `src/state/messages/convo/agent.ts:1218` |
| The account is disabled | The conversation is disabled. | Matches the server text "Account is disabled". | `src/state/messages/convo/agent.ts:1212` |

## Events and notifications

- Chat push is a separate registration on the notification service `src/lib/constants.ts:296`.
- The conversation list can be muted. The call is `chat.bsky.convo.muteConvo` `lexicons/chat/bsky/convo/muteConvo.json`.

## Open questions

- Which of the recognized server errors is actually rendered as a sentence in the thread, versus only changing an internal failed state `src/state/messages/convo/agent.ts:1195`?
