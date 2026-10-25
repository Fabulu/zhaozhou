<#
process-close-guard.ps1 -- PreToolUse hook (Bash + PowerShell). Blocks process "closes" that can
silently do nothing, and points at Stop-Verified.ps1.

Owner 2026-10-25: "I think we need to work on 'the close did nothing' - not the first time this
happens". Advisory prose already said "stop by PID and verify"; it was in the rules and still lost to
habit (the CLAUDE.md lesson about the fit guard: advisory prose loses, so enforce it with a hook).

Blocks (exit 2, the reason goes back to the model):
  * CloseMainWindow / CloseWindow  -- no-op on a --hidden Studio (the 20 h orphan, W1950)
  * by-NAME kills: Stop-Process -Name, taskkill /IM, kill/pkill/killall by name -- the rules say by PID
Reminds (allowed, context injected): any other Stop-Process / taskkill /PID / .Kill() that is not
  Stop-Verified -- it does not kill the child tree, and it does not prove the process is gone.
#>
$ErrorActionPreference = 'SilentlyContinue'
$raw = [Console]::In.ReadToEnd()
try { $j = $raw | ConvertFrom-Json } catch { exit 0 }
$cmd = [string]$j.tool_input.command
if (-not $cmd) { exit 0 }
if ($cmd -match 'Stop-Verified\.ps1') { exit 0 }

$sv = 'C:\programmieren\zencrifice\zhaozhou\tools\hooks\Stop-Verified.ps1'
$use = "Use instead: powershell -NoProfile -File `"$sv`" -Id <pid>[,<pid>] (kills the child tree, waits, re-queries, exits 1 if anything survived). Check the PID's command line first."

if ($cmd -match '(?i)\.CloseMainWindow\s*\(|\bCloseWindow\b') {
    [Console]::Error.WriteLine("BLOCKED by process-close-guard: CloseMainWindow is a no-op on a --hidden Studio; it once left one running for 20 h while 'closed' was reported (W1950). $use")
    exit 2
}
if ($cmd -match '(?i)Stop-Process\b[^|;\r\n]*-(Name|ProcessName)\b|\bspps\s+-n|taskkill(\.exe)?\b[^|;\r\n]*/IM\b|\b(pkill|killall)\b') {
    [Console]::Error.WriteLine("BLOCKED by process-close-guard: killing by NAME hits other lanes' and the owner's processes. Stop by PID only, after checking its command line. $use")
    exit 2
}
if ($cmd -match '(?i)\bStop-Process\b|\btaskkill\b|\.Kill\s*\(|\bkill\s+-?\d|\bkill\s+-9') {
    $ctx = "process-close-guard: this stop does not kill the child tree (a launcher dies, its Studio lives) and does not prove the process is gone. Prefer $sv. If you keep this command, re-query the PID afterwards and do not report 'closed' until it is verified gone."
    @{ hookSpecificOutput = @{ hookEventName = 'PreToolUse'; additionalContext = $ctx } } | ConvertTo-Json -Compress -Depth 4
    exit 0
}
exit 0
