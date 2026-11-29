"""Stop hook: refuse to end the coordinator's turn while agent slots sit empty.

Owner, 2026-11-29: "You failed to reach agent limit again. You get an F" / "Make sure this never happens again".
Prose rules (START-HERE "15 slots, kept full", slots-never-sit-empty memory) lost to the pull of reporting a
status, the same way the fit rule did, so this is enforced like fit-running-stop-guard.ps1.

How it counts: it reads this session's transcript (transcript_path on stdin). An agent is RUNNING from its
"Async agent launched" result (or a SendMessage to it) until a task-notification for it says completed / failed /
killed, unless that notification says it is "waiting on its own background work" (still alive).
Loop guard: a BUDGET of BLOCKS blocks per user prompt, not stop_hook_active (that flag is set by any other Stop
hook and would disable this one for the session; see CLAUDE.md on the fit guard).
Only the coordinator session is checked: sessions that never launched a background agent pass.
Self-test: python slots-full-stop-guard.py --count <transcript.jsonl>
"""
import hashlib
import json
import os
import re
import sys

CAP = 15
BLOCKS = 3
STATE = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".slots-guard-state.json")
ID = r"[a-f0-9]{17}"
LAUNCH = re.compile(r"Async agent launched successfully.{0,400}?agentId: (" + ID + ")")
NOTE = re.compile(r"<task-id>(" + ID + r")</task-id>.{0,600}?<status>(\w+)</status>.{0,300}?<summary>(.*?)</summary>")
SEND = re.compile(r'"name":"SendMessage","input":\{[^}]*?"to":"(' + ID + ')"')


def count(path):
    state, last_user = {}, ""
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            if '"api-request-blob"' in line[:60]:
                continue  # whole-request replays would resurrect finished agents
            if '"type":"user"' in line and '"tool_result"' not in line and "task-notification" not in line:
                last_user = line[-4000:]
            for m in LAUNCH.finditer(line):
                state[m.group(1)] = True
            for m in SEND.finditer(line):
                state[m.group(1)] = True
            for m in NOTE.finditer(line.replace("\\n", " ").replace('\\"', '"')):
                aid, status, summary = m.groups()
                if aid in state and "waiting on its own background work" not in summary:
                    state[aid] = False
    running = sorted(a for a, r in state.items() if r)
    return running, len(state), hashlib.sha1(last_user.encode()).hexdigest()


def main():
    if sys.argv[1:2] == ["--count"]:
        running, seen, _ = count(sys.argv[2])
        print("running %d of %d seen: %s" % (len(running), seen, " ".join(running)))
        return 0
    try:
        raw = sys.stdin.buffer.read().decode("utf-8", "replace").lstrip("﻿").strip()
        data = json.loads(raw) if raw else {}
        path = data.get("transcript_path") or ""
        if not os.path.isfile(path):
            return 0
        running, seen, key = count(path)
    except Exception as e:
        sys.stderr.write("slots-full-stop-guard: %r\n" % (e,))  # loud, never silent: a quiet guard reads as good news
        return 0  # a broken guard must not wedge the session
    if seen == 0 or len(running) >= CAP:
        return 0
    try:
        st = json.load(open(STATE, encoding="utf-8"))
    except Exception:
        st = {}
    used = st.get(key, 0)
    if used >= BLOCKS:
        return 0
    with open(STATE, "w", encoding="utf-8") as f:
        json.dump({key: used + 1}, f)
    free = CAP - len(running)
    print(json.dumps({"decision": "block", "reason":
        "SLOTS: %d of %d agents running, %d free. Owner law: never end a turn with free slots. Fill them now "
        "from the docket (owner asks first; _lane-notes\\docketaudit1\\open.tsv), one short brief each, "
        "then stop. (block %d of %d for this prompt)" % (len(running), CAP, free, used + 1, BLOCKS)}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
