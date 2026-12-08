[CmdletBinding()]
param(
    [string]$AdbPath = 'adb',
    [string]$Serial,
    [string]$OutputDirectory
)
$ErrorActionPreference = 'Stop'
$projectRoot = Split-Path (Split-Path $PSScriptRoot -Parent) -Parent
if (-not $OutputDirectory) { $OutputDirectory = Join-Path $projectRoot 'logs' }
New-Item -ItemType Directory -Force -Path $OutputDirectory | Out-Null
$report = [ordered]@{
    schema_version = 1
    timestamp_utc = [DateTime]::UtcNow.ToString('o')
    status = 'pending'
    adb_version = $null
    device_list = @()
    selected_serial = $null
    checks = [ordered]@{}
    errors = @()
}
$exitCode = 0
try {
    $adb = (Get-Command $AdbPath -ErrorAction Stop).Source
    $report.adb_version = (& $adb version 2>&1 | Out-String).Trim()
    if ($LASTEXITCODE -ne 0) { throw 'ADB no pudo informar su versión.' }
    $listing = @(& $adb devices -l 2>&1 | ForEach-Object { "$_" })
    if ($LASTEXITCODE -ne 0) { throw 'Falló adb devices.' }
    $report.device_list = $listing
    $devices = @($listing | Where-Object { $_ -match '^\S+\s+(device|unauthorized|offline|recovery|sideload)\b' })
    if (-not $Serial) {
        if ($devices.Count -ne 1) { throw 'Conectar un único dispositivo o indicar -Serial. Revisar device_list.' }
        $Serial = ($devices[0] -split '\s+')[0]
    }
    $report.selected_serial = $Serial
    $state = (& $adb -s $Serial get-state 2>&1 | Out-String).Trim()
    if ($LASTEXITCODE -ne 0 -or $state -ne 'device') { throw "Dispositivo no disponible o no autorizado: $state" }
    $commands = [ordered]@{
        identity = 'id'
        manufacturer = 'getprop ro.product.manufacturer'
        model = 'getprop ro.product.model'
        device = 'getprop ro.product.device'
        soc = 'getprop ro.soc.model'
        platform = 'getprop ro.board.platform'
        abi = 'getprop ro.product.cpu.abilist'
        android = 'getprop ro.build.version.release'
        sdk = 'getprop ro.build.version.sdk'
        security_patch = 'getprop ro.build.version.security_patch'
        lineage = 'getprop ro.lineage.version'
        build = 'getprop ro.build.display.id'
        kernel = 'uname -a'
        cpu = 'cat /proc/cpuinfo'
        memory = 'cat /proc/meminfo'
        storage = 'df -k /data /sdcard'
        selinux = 'getenforce'
        verified_boot = 'getprop ro.boot.verifiedbootstate'
        battery = 'dumpsys battery'
        thermal = 'dumpsys thermalservice'
        termux_package = 'pm list packages com.termux'
        background_limits = 'settings get global background_process_limit'
        tools = 'command -v sh; command -v toybox; command -v sqlite3; command -v python; command -v git; command -v cmake; command -v clang'
    }
    foreach ($name in $commands.Keys) {
        $result = @(& $adb -s $Serial shell $commands[$name] 2>&1 | ForEach-Object { "$_" })
        $report.checks[$name] = @{ command = $commands[$name]; exit_code = $LASTEXITCODE; output = $result }
    }
    $report.status = 'collected_review_required'
} catch {
    $report.status = 'blocked'
    $report.errors += $_.Exception.Message
    $exitCode = 1
} finally {
    $file = Join-Path $OutputDirectory ('diagnostico-' + [DateTime]::UtcNow.ToString('yyyyMMdd-HHmmss-fff') + '.json')
    $report | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath $file -Encoding utf8
    Write-Output "Estado: $($report.status)"
    Write-Output "Informe privado: $file"
    foreach ($problem in $report.errors) { Write-Output "Bloqueo: $problem" }
}
exit $exitCode
