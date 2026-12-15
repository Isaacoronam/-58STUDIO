<#
.SYNOPSIS
  Prepara o instala la tarea diaria del publicador local de +58Studio a las 19:00 (America/Caracas).
.DESCRIPTION
  Sin -Install solo muestra el plan y no toca Windows Task Scheduler.
  Con -Install registra la tarea diaria que ejecuta:
      python social\publisher\publisher.py publish --due
  La PC debe estar encendida a la hora; StartWhenAvailable ejecuta al encender si se perdió el inicio.
  La PC debe tener zona horaria UTC-4 (Venezuela Standard Time) para que 19:00 local = 19:00 Caracas.
#>
param(
  [switch]$Install,
  [string]$RunAtLocal = "19:00",
  [string]$TaskName = "58Studio Publisher diario"
)

$ErrorActionPreference = "Stop"
$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path
$Publisher = Join-Path $RepoRoot "social\publisher\publisher.py"
$PythonCmd = Get-Command python -ErrorAction SilentlyContinue
if (-not $PythonCmd) { throw "No se encontró python en PATH." }
$Python = $PythonCmd.Source

$Tz = Get-TimeZone
$Offset = $Tz.BaseUtcOffset
if ($Offset -ne [TimeSpan]::FromHours(-4)) {
  throw "La zona horaria local es '$($Tz.Id)' ($Offset), no UTC-4. Ajusta -RunAtLocal a la hora local equivalente a 19:00 America/Caracas o cambia la zona horaria de la PC."
}

if (-not (Test-Path -LiteralPath $Publisher)) { throw "No existe $Publisher" }
if (-not (Test-Path -LiteralPath (Join-Path $RepoRoot "social\publisher\queue.json"))) { throw "Falta social\publisher\queue.json. Ejecuta node social\tools\build_drafts.js." }

$Arguments = "`"$Publisher`" publish --due"
Write-Host "Tarea:           $TaskName" -ForegroundColor Cyan
Write-Host "Zona horaria:    $($Tz.Id) (UTC-4)"
Write-Host "Hora local:      $RunAtLocal (equivale a 19:00 America/Caracas)"
Write-Host "Directorio:      $RepoRoot"
Write-Host "Ejecutable:      $Python"
Write-Host "Argumentos:      $Arguments"
Write-Host "Comportamiento:  diaria; StartWhenAvailable; no se detiene con batería; instancia única."
Write-Host ""
Write-Host "Antes de instalar: completa social\publisher\README.md (apps, secretos, OAuth, aprobaciones y prueba en seco)."
Write-Host "Aún no hay tokens ni piezas aprobadas: la tarea no publicará nada hasta configurarlos."

if (-not $Install) {
  Write-Host ""
  Write-Host "MODO SIMULACIÓN: no se registró ninguna tarea. Usa -Install cuando todo esté listo." -ForegroundColor Yellow
  exit 0
}

$Action = New-ScheduledTaskAction -Execute $Python -Argument $Arguments -WorkingDirectory $RepoRoot
$Trigger = New-ScheduledTaskTrigger -Daily -At $RunAtLocal
$Settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -MultipleInstances IgnoreNew
$Description = "Publicador oficial de +58Studio: publica como máximo una pieza vencida y aprobada por día (19:00 America/Caracas)."
Register-ScheduledTask -TaskName $TaskName -Action $Action -Trigger $Trigger -Settings $Settings -Description $Description -Force | Out-Null
Write-Host ""
Write-Host "Tarea registrada: $TaskName" -ForegroundColor Green
Write-Host "Compruébala con: Get-ScheduledTask -TaskName '$TaskName' | Format-List TaskName,State,TaskPath"
