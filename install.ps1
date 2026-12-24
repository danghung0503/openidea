<#
  Cài gói OpenIDEA offline (Windows x64) — không cần mạng, không cài/biên dịch gì.

  - tools\*  -> <local-data>\ai.l0ng.openidea\tools   (language server Java/Spring + Angular, java-analyzer-mani)
  - settings.toml: [tools.java-analyzer] path = bản vá (java-analyzer-mani)  — bỏ qua với -NoPatched
  - Theme: plugins\*.oiplugin, cài trong OpenIDEA: Settings > Plugins > (bánh răng) > Install Plugin from Package File…

  <local-data> = $env:OPENIDEA_LOCAL_DATA_DIR, hoặc thư mục tuỳ chỉnh trong Settings > System Settings > Caches,
                 hoặc %LOCALAPPDATA%.  Cấu hình = $env:OPENIDEA_CONFIG_DIR hoặc %APPDATA%.
#>
[CmdletBinding()]
param(
    [switch]$NoPatched  # dùng java-analyzer gốc thay vì bản vá
)
$ErrorActionPreference = 'Stop'
$Id = 'ai.l0ng.openidea'
$Here = Split-Path -Parent $MyInvocation.MyCommand.Path

function Resolve-Root([string]$envName, [string]$fallback) {
    $v = [Environment]::GetEnvironmentVariable($envName)
    if ([string]::IsNullOrWhiteSpace($v)) { return $fallback }
    return $v
}

$ConfigDir = Join-Path (Resolve-Root 'OPENIDEA_CONFIG_DIR' $env:APPDATA) $Id
$LocalRoot = Resolve-Root 'OPENIDEA_LOCAL_DATA_DIR' ''
if (-not $LocalRoot) {
    $override = Join-Path $ConfigDir 'local-data-dir.txt'
    if ((Test-Path $override) -and (Get-Content -Raw $override).Trim()) {
        $LocalRoot = (Get-Content -Raw $override).Trim()
    } else {
        $LocalRoot = $env:LOCALAPPDATA
    }
}
$LocalDir = Join-Path $LocalRoot $Id
$ToolsDir = Join-Path $LocalDir 'tools'

if (Get-Process -Name 'openidea' -ErrorAction SilentlyContinue) {
    Write-Warning 'OpenIDEA đang chạy — hãy thoát OpenIDEA rồi chạy lại script (file .exe đang dùng sẽ không ghi đè được).'
    exit 1
}

Write-Host "Tools  -> $ToolsDir"
New-Item -ItemType Directory -Force -Path $ToolsDir | Out-Null
Copy-Item -Recurse -Force -Path (Join-Path $Here 'tools\*') -Destination $ToolsDir
# File giải nén từ zip tải trên mạng mang "Mark of the Web" -> SmartScreen chặn exe. Gỡ nhãn này.
Get-ChildItem -Recurse -File $ToolsDir | Unblock-File -ErrorAction SilentlyContinue
# Bộ cài OpenIDEA bản vá (openidea\*-setup.exe) cũng vậy.
Get-ChildItem -File (Join-Path $Here 'openidea') -ErrorAction SilentlyContinue | Unblock-File -ErrorAction SilentlyContinue

$Patched = Join-Path $ToolsDir 'java-analyzer-mani\bin\java-analyzer.exe'
$v = & $Patched --version 2>&1
Write-Host ("  java-analyzer (bản vá): {0}" -f $v)
Get-ChildItem $ToolsDir -Directory | Where-Object { Test-Path (Join-Path $_.FullName '.openidea-tool.json') } | ForEach-Object {
    $m = Get-Content -Raw (Join-Path $_.FullName '.openidea-tool.json') | ConvertFrom-Json
    Write-Host ("  {0,-28} {1}" -f $_.Name, $m.version)
}
# Các language server JS (Angular, TypeScript, YAML…) chạy bằng Node có sẵn trên máy.
$sysNode = Get-Command node -ErrorAction SilentlyContinue
if ($sysNode) { Write-Host ("  node (hệ thống): {0}" -f (& $sysNode.Source --version)) }
else { Write-Warning 'Không thấy node trong PATH — các language server Angular/TypeScript/YAML cần Node.js.' }
# Gói cũ từng kèm node.exe trong tools: gỡ để không che Node của dự án.
Remove-Item -Force -ErrorAction SilentlyContinue (Join-Path $ToolsDir 'node_modules\.bin\node.exe')

# settings.toml: đặt/xoá [tools.java-analyzer] path. TOML literal string ('...') để giữ nguyên dấu \.
New-Item -ItemType Directory -Force -Path $ConfigDir | Out-Null
$Settings = Join-Path $ConfigDir 'settings.toml'
$text = if (Test-Path $Settings) { [IO.File]::ReadAllText($Settings) } else { '' }
if ($text) { Copy-Item $Settings "$Settings.bak-$(Get-Date -Format yyyyMMddHHmmss)" }

$lines = [Collections.Generic.List[string]]::new()
if ($text) { $lines.AddRange([string[]]($text -split "`r?`n")) }
$start = $lines.FindIndex([Predicate[string]]{ param($l) $l.Trim() -eq '[tools.java-analyzer]' })
if ($start -ge 0) {
    # bỏ cả section cũ (đến header kế tiếp)
    $end = $start + 1
    while ($end -lt $lines.Count -and -not $lines[$end].TrimStart().StartsWith('[')) { $end++ }
    $lines.RemoveRange($start, $end - $start)
}
if (-not $NoPatched) {
    while ($lines.Count -gt 0 -and $lines[$lines.Count - 1].Trim() -eq '') { $lines.RemoveAt($lines.Count - 1) }
    $lines.Add('')
    $lines.Add('[tools.java-analyzer]')
    $lines.Add('# Bản vá: @Value ở module thư viện -> application.yml ở module app (mani)')
    $lines.Add("path = '$Patched'")
}
[IO.File]::WriteAllText($Settings, (($lines -join "`r`n").TrimEnd() + "`r`n"), [Text.UTF8Encoding]::new($false))
Write-Host "Settings -> $Settings ($(if ($NoPatched) { 'java-analyzer gốc' } else { 'java-analyzer bản vá' }))"

$themes = Get-ChildItem (Join-Path $Here 'plugins') -Filter *.oiplugin -ErrorAction SilentlyContinue
Write-Host ''
Write-Host 'Xong. Bước còn lại (theme):'
Write-Host '  OpenIDEA > Settings > Plugins > biểu tượng bánh răng > Install Plugin from Package File…'
foreach ($t in $themes) { Write-Host "    chọn: $($t.FullName)" }
Write-Host '  rồi Settings > Appearance > Theme = "VSCode Theme".'
