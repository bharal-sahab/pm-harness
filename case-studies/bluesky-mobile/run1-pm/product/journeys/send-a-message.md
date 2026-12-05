---
id: JRN-send-a-message
type: journey
title: Send a message
status: draft
updated: 2026-11-16
source_commit: 9747031e9b73e33d671f3db94dfc0e917bd7864c
capabilities: [CAP-messages]
---

# Journey: Send a message

**Actor:** A signed-in member  **Trigger:** They open a conversation and send  **Outcome:** The message is accepted by the chat service, or it stays unsent

## The flow

```mermaid
sequenceDiagram
  actor Member
  participant App
  participant Chat as ChatService
  Member->>App: Open Messages
  alt Email must be verified
    App-->>Member: Verify your email first
  else Allowed to type
    Member->>App: Text up to 1000 characters
    App->>Chat: sendMessage
    Chat-->>App: Message id
    App-->>Member: Message appears
  end
```

## Step by step

| # | What the user does or sees | What the system does | Code |
|---|----------------------------|----------------------|------|
| 1 | Opens Messages | The screen requires a session. On native, no session means the logged-out screen | `src/Navigation.tsx:944` `src/view/shell/createNativeStackNavigatorWithAuth.tsx:124` |
| 2 | Starts a new chat | If email verification applies, the new-chat action is wrapped and explains that email must be verified first. The composer is not editable in that state | `src/screens/Messages/ChatList.tsx:165` `src/screens/Messages/components/MessageComposer.tsx:75` |
| 3 | Types and sends | Empty text with no embed is ignored. Over 1,000 graphemes shows an error toast and does not send. A double tap is ignored | `src/screens/Messages/components/MessageComposer.tsx:163` |
| 4 | The message shows immediately | It is stored as pending, then `chat.bsky.convo.sendMessage` is called with the conversation id | `src/state/messages/convo/agent.ts:1040` `src/state/messages/convo/agent.ts:1160` |
| 5 | The server accepts it | The temporary message is replaced with the real id | `src/state/messages/convo/agent.ts:1172` |

If the conversation was still a request, sending marks it accepted locally before the server responds. `src/state/messages/convo/agent.ts:1046`

## Business rules

- Email verification applies only when all of these are true: the account is on the Bluesky service rather than a self-hosted host, the server is checking confirmation, the email is not confirmed, and the profile was created on or after 18 November 2024 at 19:00 UTC. `src/state/email-verification.tsx:30`
- Message text max is 1,000 graphemes in the app and in the schema. `src/lib/constants.ts:71`
- Conversation status is `request` or `accepted`. Kind is `direct` or `group`. `lexicons/chat/bsky/convo/defs.json`
- Age assurance can disable chat. The long-press menu on the Messages tab returns immediately when chat is disabled. `src/view/shell/bottom-bar/BottomBar.tsx:154`
- A recoverable failure can be retried with `sendMessageBatch`. `src/state/messages/convo/agent.ts:1259`

## What can go wrong

| Situation | What the user experiences | What the system does | Code |
|-----------|---------------------------|----------------------|------|
| Message too long | Toast "Message is too long (N/1000)" | Send does not start | `src/screens/Messages/components/MessageComposer.tsx:169` |
| Email not verified, when the rule applies | "Before you can message another user, you must first verify your email." | New chat does not open | `src/screens/Messages/ChatList.tsx:169` |
| Network failure | The message stays pending and can be retried | Marked recoverable | `src/state/messages/convo/agent.ts:1197` |
| A block between the people | No toast in this function | Unrecoverable, and block state is invalidated | `src/state/messages/convo/agent.ts:1203` |
| "Account is disabled" | The conversation is disabled | Unrecoverable | `src/state/messages/convo/agent.ts:1212` |
| Recipient does not accept the message, or the account or conversation does not exist | No toast in this function | Unrecoverable. Recognized messages include "recipient has disabled incoming messages" and "recipient requires incoming messages to come from someone they follow" | `src/state/messages/convo/agent.ts:1215` |

## Events and notifications

- Chat has its own unread count, separate from activity notifications. `src/view/shell/bottom-bar/BottomBar.tsx:75`
- A message can embed a post or a group join link. `lexicons/chat/bsky/convo/defs.json`

## Open questions

- The exact bubble the member sees for an unrecoverable send. The agent marks the failure and commits, but the component that renders it was not read. `src/state/messages/convo/agent.ts:1241`
