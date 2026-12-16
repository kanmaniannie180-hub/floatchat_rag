# Shared by the deploy scripts. Records which processes a script started, so that stop.ps1
# stops those and nothing else.
$ErrorActionPreference = 'Stop'
$Root = Split-Path -Parent $PSScriptRoot
$RunDir = Join-Path $PSScriptRoot '.run'
New-Item -ItemType Directory -Force $RunDir | Out-Null

function Get-Recorded($Name) {
    # the live process a script recorded under this name, or $null
    $file = Join-Path $RunDir "$Name.json"
    if (-not (Test-Path $file)) { return $null }
    $record = Get-Content $file -Raw | ConvertFrom-Json
    $process = Get-Process -Id $record.pid -ErrorAction SilentlyContinue
    # the start time guards against a process id that Windows has since reused
    if ($process -and $process.StartTime.ToUniversalTime().Ticks -eq $record.started) { return $process }
    return $null
}

function Save-Record($Name, $Process) {
    @{ pid = $Process.Id; started = $Process.StartTime.ToUniversalTime().Ticks } |
        ConvertTo-Json | Set-Content (Join-Path $RunDir "$Name.json") -Encoding ascii
}

function Get-Status($Method, $Url) {
    try { return [int](Invoke-WebRequest -Uri $Url -Method $Method -UseBasicParsing -TimeoutSec 10).StatusCode }
    catch { if ($_.Exception.Response) { return [int]$_.Exception.Response.StatusCode } return 0 }
}
