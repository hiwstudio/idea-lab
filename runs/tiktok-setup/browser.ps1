param(
    [Parameter(Mandatory=$true)][ValidatePattern('^[a-z0-9]+(-[a-z0-9]+)*$')][string]$Account,
    [ValidateSet('Check','Open','Studio')][string]$Action = 'Check'
)
$ErrorActionPreference = 'Stop'
$root = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..\..'))
$registry = Get-Content -Raw -LiteralPath (Join-Path $root 'workspace\registry\accounts.json') | ConvertFrom-Json
$items = @($registry.accounts)
foreach ($field in @('slug','port','profile_path')) {
    if (@($items | Group-Object -Property $field | Where-Object Count -gt 1).Count) { throw "Duplicate registry $field." }
}
$entry = @($items | Where-Object slug -eq $Account)
if ($entry.Count -ne 1) { throw "Account '$Account' is not registered exactly once." }
$entry = $entry[0]
$port = [int]$entry.port
if ($port -lt 9401 -or $port -gt 9499) { throw 'Port must be in the reserved TikTok range 9401-9499.' }
$profile = [IO.Path]::GetFullPath($entry.profile_path)
$expected = [IO.Path]::GetFullPath((Join-Path $env:LOCALAPPDATA "ChannelTikTok\$Account"))
if ($profile -ne $expected) { throw 'Profile path must be the dedicated ChannelTikTok account directory.' }
$chrome = 'C:\Program Files\Google\Chrome\Application\chrome.exe'
if (-not (Test-Path -LiteralPath $chrome)) { throw 'Configured Google Chrome executable is missing.' }

function Get-PortListeners {
    @([Net.NetworkInformation.IPGlobalProperties]::GetIPGlobalProperties().GetActiveTcpListeners() | Where-Object Port -eq $port)
}
function Assert-OwnBrowser {
    $listeners = @(Get-PortListeners)
    if (-not $listeners.Count) { throw "Port $port is not listening." }
    foreach ($listener in $listeners) {
        if (-not [Net.IPAddress]::IsLoopback($listener.Address)) { throw "Port $port is exposed beyond loopback; refusing attachment." }
    }
    $connections = @(Get-NetTCPConnection -State Listen -LocalPort $port -ErrorAction Stop)
    foreach ($ownerId in @($connections.OwningProcess | Select-Object -Unique)) {
        $process = Get-CimInstance Win32_Process -Filter "ProcessId = $ownerId" -ErrorAction Stop
        $normalizedCommand = if ($process.CommandLine) { $process.CommandLine.Replace('"','') } else { '' }
        $profilePattern = '(?i)--user-data-dir=' + [regex]::Escape($profile) + '(?=\s|$)'
        if ($process.Name -ne 'chrome.exe' -or $normalizedCommand -notmatch $profilePattern -or
            $normalizedCommand -notmatch "--remote-debugging-port=$port(\s|$)") {
            throw "Port $port belongs to an unverified process. No browser was attached or closed."
        }
    }
    $version = Invoke-RestMethod -Uri "http://127.0.0.1:$port/json/version" -TimeoutSec 5
    if (-not $version.Browser -or -not $version.webSocketDebuggerUrl) { throw 'The endpoint is not a Chrome debugging endpoint.' }
    return $version.Browser
}

$listeners = @(Get-PortListeners)
$browserVersion = $null
if ($listeners.Count) { $browserVersion = Assert-OwnBrowser }
if ($Action -ne 'Check') {
    $runningProfiles = @(Get-CimInstance Win32_Process -Filter "Name = 'chrome.exe'" | Where-Object {
        $_.CommandLine -and $_.CommandLine.Replace('"','') -match ('(?i)--user-data-dir=' + [regex]::Escape($profile) + '(?=\s|$)')
    })
    if (-not $listeners.Count -and $runningProfiles.Count) { throw 'This profile is already running without its registered port. Close that profile manually before relaunching.' }
    New-Item -ItemType Directory -Path $profile -Force | Out-Null
    $url = if ($Action -eq 'Studio') { 'https://www.tiktok.com/tiktokstudio/upload?from=upload' } else { 'https://www.tiktok.com/login' }
    Start-Process -FilePath $chrome -ArgumentList @(
        "--user-data-dir=`"$profile`"", "--remote-debugging-port=$port", '--remote-debugging-address=127.0.0.1',
        '--no-first-run', '--no-default-browser-check', '--new-window', $url
    )
    for ($attempt=0; $attempt -lt 20; $attempt++) {
        if (@(Get-PortListeners).Count) { break }
        Start-Sleep -Milliseconds 500
    }
    $browserVersion = Assert-OwnBrowser
    $receipt = [ordered]@{
        checked_at_utc = [DateTime]::UtcNow.ToString('o'); account = $Account; port = $port
        profile_path = $profile; browser = $browserVersion; loopback_only = $true
        ownership_verified = $true; login_verified = $false; upload_performed = $false
    }
    $receipt | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $root "$Account\qa\browser-startup.json") -Encoding UTF8
}
[PSCustomObject]@{
    account = $Account; port = $port; profile_path = $profile
    endpoint = "http://127.0.0.1:$port"; browser_running = [bool]$browserVersion
    port_available = (-not [bool]$browserVersion); browser = $browserVersion
    expected_handle = $entry.handle; account_status = $entry.status
    login_verification = 'Requires visible signed-in TikTok identity check; CDP availability is not login proof.'
} | ConvertTo-Json
