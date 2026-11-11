# owner-sends-notify.ps1 -- UserPromptSubmit hook.
#
# Owner, 2026-11-11: "I sent them from studio using the buttons. We had this
# issue before where you wouldn't find it even if I asked. Fix this forever."
#
# The Studio's clip / send buttons write to
#   C:\programmieren\zencrifice\_upheaval-evidence\owner-clips\<stamp>-<level>-<note>\
#     clip.json (note, level, exe_dir), situation.json, moment.png, streams\0.urec
# and game screenshots go to Pictures\Tribute Upheaval\Screenshots. Neither is
# the HomeAI phone inbox, so checking only owner_inbox_claim misses them.
# This hook announces every new send on the next prompt, so nobody has to know
# where to look. Per session marker, so parallel sessions do not eat each
# other's notices. First prompt of a session shows the last 24 h.

$ErrorActionPreference = 'SilentlyContinue'
$sid = 'default'
try { $in = [Console]::In.ReadToEnd() | ConvertFrom-Json; if ($in.session_id) { $sid = $in.session_id } } catch {}

$stateDir = Join-Path $env:USERPROFILE '.claude\owner-sends-seen'
New-Item -ItemType Directory -Force $stateDir | Out-Null
$marker = Join-Path $stateDir "$sid.txt"
$since = (Get-Date).AddHours(-24)
if (Test-Path $marker) { try { $since = [datetime]::Parse((Get-Content $marker -Raw).Trim()) } catch {} }
$now = Get-Date

$lines = @()
$clips = 'C:\programmieren\zencrifice\_upheaval-evidence\owner-clips'
if (Test-Path $clips) {
  Get-ChildItem $clips -Directory | Where-Object { $_.CreationTime -gt $since -or $_.LastWriteTime -gt $since } | Sort-Object Name | ForEach-Object {
    $note = ''; $level = ''
    $cj = Join-Path $_.FullName 'clip.json'
    if (Test-Path $cj) { try { $c = [IO.File]::ReadAllText($cj) | ConvertFrom-Json; $note = $c.note; $level = $c.level } catch {} }
    $png = Join-Path $_.FullName 'moment.png'
    $lines += "- CLIP $($_.Name) level=$level note=`"$note`" image=$png"
  }
}
$shots = Join-Path $env:USERPROFILE 'Pictures\Tribute Upheaval\Screenshots'
if (Test-Path $shots) {
  Get-ChildItem $shots -File -Filter *.png | Where-Object { $_.LastWriteTime -gt $since } | Sort-Object Name | ForEach-Object {
    $lines += "- SCREENSHOT $($_.FullName) (sidecar .json beside it)"
  }
}

Set-Content -Path $marker -Value $now.ToString('o') -Encoding ASCII
if ($lines.Count -gt 0) {
  Write-Output "OWNER SENDS FROM STUDIO since $($since.ToString('yyyy-MM-dd HH:mm')) -- these are the owner's own messages: read every clip.json note and LOOK at every image before anything else:"
  $lines | ForEach-Object { Write-Output $_ }
}
exit 0
