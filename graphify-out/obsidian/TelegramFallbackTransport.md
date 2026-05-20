---
source_file: "/home/tsukii0607/.hermes/hermes-agent/gateway/platforms/telegram_network.py"
type: "code"
community: "Community 0"
location: "L53"
tags:
  - graphify/code
  - graphify/INFERRED
  - community/Community_0
---

# TelegramFallbackTransport

## Connections
- [[.__init__()_161]] - `method` [EXTRACTED]
- [[.aclose()_1]] - `method` [EXTRACTED]
- [[.handle_async_request()_1]] - `method` [EXTRACTED]
- [[Add an in-progress reaction when message processing begins.]] - `uses` [INFERRED]
- [[Apply Telegram group trigger rules.          DMs remain unrestricted. Groupsupe]] - `uses` [INFERRED]
- [[Buffer Telegram media-group items so albums arrive as one logical event.]] - `uses` [INFERRED]
- [[Buffer a text event and reset the flush timer.          When Telegram splits a l]] - `uses` [INFERRED]
- [[Build a MessageEvent from a Telegram message.]] - `uses` [INFERRED]
- [[Build paginated model buttons. Returns (keyboard, page_info_text).]] - `uses` [INFERRED]
- [[Cache a thread_id - topic_name mapping discovered from an incoming message.]] - `uses` [INFERRED]
- [[Check if Telegram dependencies are available.]] - `uses` [INFERRED]
- [[Check if message reactions are enabled via configenv._1]] - `uses` [INFERRED]
- [[Compile optional regex wake-word patterns for group triggers.]] - `uses` [INFERRED]
- [[Connect to Telegram via polling or webhook.          By default, uses long polli]] - `uses` [INFERRED]
- [[Convert standard markdown to Telegram MarkdownV2 format.          Protected regi]] - `uses` [INFERRED]
- [[Create a forum topic in a private (DM) chat.          Uses Bot API 9.4's createF]] - `uses` [INFERRED]
- [[Describe a Telegram sticker via vision analysis, with caching.          For stat]] - `uses` [INFERRED]
- [[Determine if this message chunk should thread to the original message.]] - `uses` [INFERRED]
- [[Edit a previously sent Telegram message.]] - `uses` [INFERRED]
- [[Escape Telegram MarkdownV2 special characters with a preceding backslash.]] - `uses` [INFERRED]
- [[Get information about a Telegram chat.]] - `uses` [INFERRED]
- [[Handle incoming command messages.]] - `uses` [INFERRED]
- [[Handle incoming locationvenue pin messages.]] - `uses` [INFERRED]
- [[Handle incoming media messages, downloading images to local cache.]] - `uses` [INFERRED]
- [[Handle incoming text messages.          Telegram clients split long messages int]] - `uses` [INFERRED]
- [[Handle inline keyboard button clicks.]] - `uses` [INFERRED]
- [[Handle model picker inline keyboard callbacks (mpmmmbmxmg).]] - `uses` [INFERRED]
- [[Load or create configured DM topics for specified chats.          Reads config.e]] - `uses` [INFERRED]
- [[Look up DM topic config by chat_id and thread_id.          Returns the topic con]] - `uses` [INFERRED]
- [[Merge photo events into a pending batch and schedule flush.]] - `uses` [INFERRED]
- [[Re-read dm_topics from config.yaml and load any new thread_ids into cache.]] - `uses` [INFERRED]
- [[Reconnect polling after a transient network interruption.          Triggered by]] - `uses` [INFERRED]
- [[Retry Telegram Bot API requests via fallback IPs while preserving TLSSNI.]] - `rationale_for` [EXTRACTED]
- [[Return True for transient network errors that warrant a reconnect attempt.]] - `uses` [INFERRED]
- [[Return a batching key for Telegram photosalbums.]] - `uses` [INFERRED]
- [[Return validated fallback IPs from config (populated by _apply_env_overrides).]] - `uses` [INFERRED]
- [[Return whether group chats should require an explicit bot trigger.]] - `uses` [INFERRED]
- [[Save a newly created thread_id back into config.yaml so it persists across resta]] - `uses` [INFERRED]
- [[Send a buffered photo burstalbum as a single MessageEvent.]] - `uses` [INFERRED]
- [[Send a documentfile natively as a Telegram file attachment.]] - `uses` [INFERRED]
- [[Send a local image file natively as a Telegram photo.]] - `uses` [INFERRED]
- [[Send a message to a Telegram chat.]] - `uses` [INFERRED]
- [[Send a video natively as a Telegram video message.]] - `uses` [INFERRED]
- [[Send an animated GIF natively as a Telegram animation (auto-plays inline).]] - `uses` [INFERRED]
- [[Send an image natively as a Telegram photo.                  Tries URL-based sen]] - `uses` [INFERRED]
- [[Send an inline-keyboard approval prompt with interactive buttons.          The b]] - `uses` [INFERRED]
- [[Send an inline-keyboard update prompt (Yes  No buttons).          Used by the g]] - `uses` [INFERRED]
- [[Send an interactive inline-keyboard model picker.          Two-step drill-down]] - `uses` [INFERRED]
- [[Send audio as a native Telegram voice message or audio file.]] - `uses` [INFERRED]
- [[Send typing indicator.]] - `uses` [INFERRED]
- [[Session-scoped key for text message batching._1]] - `uses` [INFERRED]
- [[Set a single emoji reaction on a Telegram message.]] - `uses` [INFERRED]
- [[Stop pollingwebhook, cancel pending album flushes, and disconnect.]] - `uses` [INFERRED]
- [[Strip MarkdownV2 escape backslashes to produce clean plain text.      Also remov]] - `uses` [INFERRED]
- [[Swap the in-progress reaction for a final successfailure reaction.          Unl]] - `uses` [INFERRED]
- [[Telegram bot adapter.          Handles     - Receiving messages from users and]] - `uses` [INFERRED]
- [[Telegram platform adapter.  Uses python-telegram-bot library for - Receiving me]] - `uses` [INFERRED]
- [[TelegramAdapter]] - `uses` [INFERRED]
- [[Wait for the quiet period then dispatch the aggregated text.          Uses a lon_1]] - `uses` [INFERRED]
- [[_MockContextTypes]] - `uses` [INFERRED]
- [[telegram_network.py]] - `contains` [EXTRACTED]

#graphify/code #graphify/INFERRED #community/Community_0