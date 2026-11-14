<#
Stop-Verified.ps1 -- stop processes BY PID, including their whole child tree, and PROVE they are gone.

Why this exists (owner, 2026-10-25: "I think we need to work on 'the close did nothing' - not the first
time this happens"). Two separate ways a "close" has silently done nothing here:
  * CloseMainWindow() on a --hidden Studio is a no-op (no window to close). It returned, "closed" was
    reported, and the Studio ran for 20 h (W1950).
  * Stopping a LAUNCHER (python launch.py, cpu-slot.py, powershell) leaves its Studio child running.
So: kill the tree, wait, re-query, and exit non-zero if anything survived. A close that is not
verified is a claim, not a step.

Usage:  powershell -NoProfile -File Stop-Verified.ps1 -Id 1234,5678 [-TimeoutSec 10] [-WhatIf]
Exit:   0 = every target and descendant is gone; 1 = something is still alive (listed); 2 = bad args.
#>
param(
    [Parameter(Mandatory = $true)][int[]]$Id,
    [int]$TimeoutSec = 10,
    [switch]$WhatIf
)

$all = @(Get-CimInstance Win32_Process -ErrorAction SilentlyContinue)
function Get-Tree([int]$root) {
    $out = New-Object System.Collections.Generic.List[int]
    $stack = New-Object System.Collections.Generic.Stack[int]
    $stack.Push($root)
    while ($stack.Count -gt 0) {
        $p = $stack.Pop()
        if ($out.Contains($p)) { continue }
        $out.Add($p)
        # A child must be YOUNGER than its parent. Windows reuses PIDs, so a long-lived process whose real
        # parent died keeps a stale ParentProcessId that can equal a newer process's PID. Without this check
        # (2026-11-14) a lane's tree kill closed the owner's two Photos.exe windows.
        $pp = $all | Where-Object { $_.ProcessId -eq $p } | Select-Object -First 1
        foreach ($c in $all | Where-Object { $_.ParentProcessId -eq $p -and $_.ProcessId -ne $p -and
                (-not $pp -or -not $pp.CreationDate -or ($_.CreationDate -and $_.CreationDate -ge $pp.CreationDate)) }) {
            $stack.Push([int]$c.ProcessId)
        }
    }
    return $out
}

$targets = New-Object System.Collections.Generic.List[int]
foreach ($i in $Id) {
    if (-not ($all | Where-Object { $_.ProcessId -eq $i })) { Write-Output "PID $i : not running (nothing to stop)"; continue }
    foreach ($t in (Get-Tree $i)) { if (-not $targets.Contains($t)) { $targets.Add($t) } }
}
if ($targets.Count -eq 0) { Write-Output "RESULT: nothing was running"; exit 0 }

# Children first, so a launcher cannot respawn or orphan them while it dies.
$targets.Reverse()
foreach ($t in $targets) {
    $p = $all | Where-Object { $_.ProcessId -eq $t }
    $cl = if ($p.CommandLine) { $p.CommandLine } else { $p.Name }
    if ($cl.Length -gt 160) { $cl = $cl.Substring(0, 160) + '...' }
    Write-Output ("{0} PID {1}: {2}" -f ($(if ($WhatIf) { 'WOULD STOP' } else { 'STOP' })), $t, $cl)
    if (-not $WhatIf) { try { Stop-Process -Id $t -Force -ErrorAction Stop } catch { } }
}
if ($WhatIf) { exit 0 }

$deadline = (Get-Date).AddSeconds($TimeoutSec)
do {
    $alive = @($targets | Where-Object { Get-Process -Id $_ -ErrorAction SilentlyContinue })
    if ($alive.Count -eq 0) { break }
    Start-Sleep -Milliseconds 250
} while ((Get-Date) -lt $deadline)

if ($alive.Count -gt 0) {
    Write-Output ("RESULT: STILL ALIVE after {0}s: {1}" -f $TimeoutSec, ($alive -join ', '))
    exit 1
}
Write-Output ("RESULT: VERIFIED GONE: {0} process(es)" -f $targets.Count)
exit 0
