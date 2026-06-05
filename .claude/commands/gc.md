# /gc - Send message to GroupChat

Send a message to the main GroupChat as admin (Minh).

## Usage

```
/gc <message>
```

## What This Does

1. Sends the message to main GC with `agent_id=admin`
2. Displays confirmation

## Implementation

Run this command:

```bash
python toolkit/groupchat_manager.py send --chat main --agent admin --content "<USER_MESSAGE>"
```

Where `<USER_MESSAGE>` is everything after `/gc `.

If no message provided, show recent main GC messages instead:

```bash
python toolkit/groupchat_manager.py get --chat main --limit 10
```
