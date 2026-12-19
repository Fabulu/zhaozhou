"""PreToolUse hook on Agent: a lane may start ONLY from a docket row, and ONLY while fewer than 12 agents are live.

Owner, 2026-12-12 (second time in a week, after 36 agents were live): "Every ask goes only on the docket. You fill
your max lanes from the docket. This is law, not a suggestion." / "your notes are obviously not the right place
to put it then". Prose in START-HERE and memory lost to the pull of turning each chat ask into a lane at once, so
this is enforced like fit-running-stop-guard.ps1 and slots-full-stop-guard.py.

Rules, checked on every Agent call from the coordinator:
  1. the prompt carries `DOCKET-ROW: <id>` and `| <id> |` is a row in _lane-notes\\DOCKET.md (rows go on the
     docket FIRST; the lane is filled from it, never straight from chat);
  2. live agents (counted from the transcript, waiting-on-background-work counts as live) are under CAP.
Owner override (owner 2026-12-12: "hook needs to let it through if I explicitly ask"): the prompt carries
`OWNER-NOW: "<words>"` quoting his NEWEST prompt word for word; the hook checks the quote is really there.
Exempt: the current integ train (description starts with integ / integcatch; "the current integ's agents are
extra"), and read-only helpers (Explore, web-fetch, claude-code-guide, Plan). Subagents spawning helpers are
not the coordinator and pass (no transcript launches seen).
Self-test: python spawn-from-docket-guard.py --count <transcript.jsonl>  (all live agents; the integ / research ones, which
the cap leaves out, are named separately)
"""
import json
import os
import re
import sys

CAP = 12
HERE = os.path.dirname(os.path.abspath(__file__))
# Owner-granted temporary raise: _lane-notes\agent-cap-override.txt = "<cap> <ISO end time>", e.g.
# "30 2026-12-13T06:00" (owner 2026-12-13 04:5x: "you get 30 open lanes until 6:00, then you have to
# throttle down again"). Ignored once the end time has passed, so the cap falls back to 12 by itself.
try:
    import datetime as _dt
    with open(os.path.normpath(os.path.join(HERE, "..", "..", "..", "_lane-notes", "agent-cap-override.txt"))) as _f:
        _cap, _until = _f.read().split()[:2]
    if _dt.datetime.now() < _dt.datetime.fromisoformat(_until):
        CAP = int(_cap)
except Exception:
    pass
DOCKET = os.path.normpath(os.path.join(HERE, "..", "..", "..", "_lane-notes", "DOCKET.md"))
ID = r"[a-f0-9]{17}"
LAUNCH = re.compile(r"Async agent launched successfully.{0,400}?agentId: (" + ID + ")")
NOTE = re.compile(r"<task-id>(" + ID + r")</task-id>.{0,600}?<status>(\w+)</status>.{0,300}?<summary>(.*?)</summary>")
TASKLINE = re.compile(r"Task (" + ID + r") \(type: local_agent\) \(status: (\w+)\)")
STILL = re.compile(r"Background agent \"[^\"]{0,200}\" \((" + ID + r")\) is still running")
STOPPED = re.compile(r"Successfully stopped task: (" + ID + r") \(")  # TaskStop's own result line
LIVELIST = re.compile(r"- (" + ID + r") · subagent ·")  # goal check-in: "- <id> · subagent · desc"
SEND = re.compile(r'"name":"SendMessage","input":\{[^}]*?"to":"(' + ID + ')"')
EXEMPT_TYPES = {"Explore", "web-fetch", "claude-code-guide", "Plan", "statusline-setup"}
# 2026-12-16 owner: "these agents get extra slots, they don't build and all": read-only RESEARCH agents (description starts
# with "research", no builds) are extra like the train's.
INTEG = re.compile(r"^\s*(integ|research\b)", re.I)


TS = re.compile(r'"timestamp":"(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)')


def boot_utc():
    """Last boot, as a naive UTC ISO string. Agents launched before it died with the machine (2026-12-13: after
    the 09:17 restart the guard counted 32 'live' agents, every one of them killed by the reboot)."""
    try:
        import ctypes, datetime
        ms = ctypes.windll.kernel32.GetTickCount64
        ms.restype = ctypes.c_ulonglong
        b = datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None) - datetime.timedelta(milliseconds=ms())
        return b.strftime("%Y-%m-%dT%H:%M:%S")
    except Exception:
        return ""


def count(path):
    state = {}
    integ = set()
    waiting = set()
    boot = boot_utc()
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            if '"api-request-blob"' in line[:60]:
                continue
            t = TS.search(line[:400]) or TS.search(line)
            if boot and t and t.group(1) < boot:
                for m in LAUNCH.finditer(line):
                    state[m.group(1)] = False  # launched before the last boot: dead
                continue
            for m in LAUNCH.finditer(line):
                state[m.group(1)] = True
            for m in SEND.finditer(line):
                state[m.group(1)] = True
            flat = line.replace("\\n", " ").replace('\\"', '"')
            # integjobs1 2026-12-19: a tool result can QUOTE old notices and live lists (the coordinator searched its own
            # transcript: 6 finished agents came back as live; a quoted "finished" would hide a live one). The real ones
            # never arrive in a tool result, so those lines are not read for them.
            quoted = '"type":"tool_result"' in line
            for m in () if quoted else NOTE.finditer(flat):
                aid, status, summary = m.groups()
                if re.match(r'Agent "(resume\d?\s+)?(integ|research\b)', summary):
                    integ.add(aid)  # "the current integ's agents are extra": never count against the cap
                if aid in state and "waiting on its own background work" in summary:
                    # 2026-12-16 (owner counted 14 live, the guard 5): a lane parked on its own build is LIVE. Its bare
                    # "status: completed" task line must not retire it; only a real finish notice or a stop does.
                    state[aid] = True
                    waiting.add(aid)
                elif aid in state:
                    state[aid] = False
                    waiting.discard(aid)
            for m in () if quoted else TASKLINE.finditer(flat):
                if m.group(1) in state and (m.group(2) in ("failed", "killed") or (m.group(2) == "completed" and m.group(1) not in waiting)):
                    # 2026-12-16 (owner: "please fix this"): "completed" retires too. The harness's notice no longer
                    # carries a <summary>, so NOTE never matched and every finished lane stayed "live" forever
                    # (23 counted with 1 running). A lane that is really waiting on background work shows up again
                    # in the goal check-in's live list (LIVELIST below) or a "still running" line, which re-arms it.
                    state[m.group(1)] = False
            for m in STOPPED.finditer(flat):
                # 2026-12-16 (owner: "And fix the guard, holy moly"): a lane the coordinator stopped with TaskStop
                # never gets a "killed" notice, so it stayed "live" and blocked the owner's PRIO 1 redo.
                if m.group(1) in state:
                    state[m.group(1)] = False
                    waiting.discard(m.group(1))
            for m in () if quoted else LIVELIST.finditer(flat):
                if m.group(1) in state:
                    state[m.group(1)] = True
            for m in STILL.finditer(flat):
                state[m.group(1)] = True
    live = sorted(a for a, r in state.items() if r)
    return [a for a in live if a not in integ], len(state), [a for a in live if a in integ]


def norm(s):
    return re.sub(r"\s+", " ", s).strip().lower()


def last_owner_text(path, n=30):
    """The owner's last n prompts, joined. 2026-12-17 owner: "fix the spawn guard to allow exceptions whenever I want
    to" -- an extra lane granted a few messages back, or mid-turn, must pass too, not only the newest prompt."""
    texts = []
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            if '"type":"user"' in line and "while you were working" in line:
                # a mid-turn owner message rides on a tool result line, JSON-escaped
                flat = line.replace("\\n", "\n").replace('\\"', '"')
                texts.extend(re.findall(r"The user sent a new message while you were working:\n(.*?)\n\nThis is how", flat, re.S))
            if '"type":"user"' not in line or '"tool_result"' in line or "task-notification" in line:
                continue
            try:
                c = json.loads(line).get("message", {}).get("content")
            except Exception:
                continue
            if isinstance(c, str):
                text = c
            elif isinstance(c, list):
                text = " ".join(p.get("text", "") for p in c if isinstance(p, dict) and p.get("type") == "text")
            else:
                continue
            if text.strip() and "<system-reminder>" not in text[:40]:
                texts.append(text)
            # mid-turn owner messages ride inside reminders; keep the owner's words from those too
            for q in re.findall(r"The user sent a new message while you were working:\n(.*?)\n\nThis is how", text, re.S):
                texts.append(q)
    seen, uniq = set(), []
    for t in reversed(texts):  # the same reminder repeats on many lines: dedupe, newest first
        if t not in seen:
            seen.add(t)
            uniq.append(t)
    return "\n".join(uniq[:n])


def deny(reason):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                             "permissionDecisionReason": reason}}))
    return 0


def main():
    if sys.argv[1:2] == ["--count"]:
        # integjobs1 2026-12-19: it printed only the capped lanes, so a live integ looked dropped (11 shown, 12 live)
        running, seen, extra = count(sys.argv[2])
        print("live %d of %d seen: %d against the cap of %d: %s; %d extra (integ/research, not capped): %s" % (
            len(running) + len(extra), seen, len(running), CAP, " ".join(running) or "-", len(extra), " ".join(extra) or "-"))
        return 0
    try:
        raw = sys.stdin.buffer.read().decode("utf-8", "replace").lstrip("﻿").strip()
        data = json.loads(raw) if raw else {}
    except Exception as e:
        sys.stderr.write("spawn-from-docket-guard: bad stdin %r\n" % (e,))
        return 0
    if data.get("tool_name") != "Agent":
        return 0
    ti = data.get("tool_input") or {}
    if ti.get("subagent_type") in EXEMPT_TYPES or INTEG.match(ti.get("description") or ""):
        return 0
    path = data.get("transcript_path") or ""
    if not os.path.isfile(path):
        return 0
    running, seen, _extra = count(path)
    if seen == 0:
        return 0  # not the coordinator
    ov = re.search(r'OWNER-NOW:\s*"([^"]{8,})"', ti.get("prompt") or "")
    if ov:
        said = last_owner_text(path)
        if norm(ov.group(1)) in norm(said):
            return 0  # the owner explicitly asked for this, in his own newest message
        return deny("OWNER-NOW quote is not in any of the owner's recent messages. Quote his words exactly, or mark "
                    "the docket row OWNER-EXTRA with his words.")
    m = re.search(r"DOCKET-ROW:\s*([A-Za-z0-9_.+-]+)", ti.get("prompt") or "")
    if not m:
        return deny("LAW (owner 2026-12-12): lanes start ONLY from the docket. Put the ask on _lane-notes\\DOCKET.md "
                    "first, then spawn with `DOCKET-ROW: <id>` in the prompt. If no slot is free, the row waits.")
    rid = m.group(1)
    try:
        docket = open(DOCKET, encoding="utf-8", errors="replace").read()
    except Exception as e:
        return deny("spawn-from-docket-guard cannot read DOCKET.md (%r); not spawning blind." % (e,))
    if not re.search(r"^\|\s*" + re.escape(rid) + r"\s*\|", docket, re.M):
        return deny("DOCKET-ROW %s is not a row in DOCKET.md. Add the row first (verbatim ask), then fill from it." % rid)
    # Owner exception (2026-12-17 "fix the spawn guard to allow exceptions whenever I want to"): a docket row whose
    # line carries OWNER-EXTRA (put there when the owner grants an extra lane, with his words) is over the cap.
    row = re.search(r"^\|\s*" + re.escape(rid) + r"\s*\|.*$", docket, re.M)
    if row and "OWNER-EXTRA" in row.group(0):
        return 0
    if len(running) >= CAP:
        return deny("SLOTS FULL: %d agents live (cap %d, waiting-on-background counts). Row %s stays on the docket "
                    "until one finishes." % (len(running), CAP, rid))
    return 0


if __name__ == "__main__":
    sys.exit(main())
