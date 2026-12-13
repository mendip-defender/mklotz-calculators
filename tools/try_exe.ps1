# Opens the Windows program at each calculator named, then closes it. Fails if a window does not open or an error box is in the way.
#     ./tools/try_exe.ps1 "./Mklotz Calculators.exe" boltcirc, units
param([Parameter(Mandatory)][string]$Exe, [Parameter(Mandatory)][string[]]$Names)
$ErrorActionPreference = "Stop"
$Exe = (Resolve-Path $Exe).Path
foreach ($name in $Names) {
    $start = Start-Process $Exe $name -PassThru
    $window = $null
    for ($i = 0; $i -lt 120 -and -not $window -and -not $start.HasExited; $i++) {
        Start-Sleep -Milliseconds 500
        # the program unpacks itself and then starts a second process, which owns the window
        $window = Get-Process | Where-Object { $_.Path -eq $Exe -and $_.MainWindowTitle }
    }
    if (-not $window) { throw "${name}: no window opened" }
    if ($window.MainWindowTitle -ne "Marv Klotz's Workshop Calculators") { throw "${name}: unexpected window, $($window.MainWindowTitle)" }
    Start-Sleep 2
    $window.Refresh()
    [void]$window.CloseMainWindow()
    if (-not $start.WaitForExit(20000)) { throw "${name}: did not close, so an error box is probably showing" }
    if ($start.ExitCode) { throw "${name}: exit code $($start.ExitCode)" }
    "$name opened and closed"
}
