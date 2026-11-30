# Exporte le planning ouvert dans Microsoft Project vers docs/plan.json (via COM).
# Usage : ouvrir planning-projet-logiciel.mpp dans Project, puis
#   powershell -File scripts/export_plan.ps1
$out = Join-Path $PSScriptRoot "..\docs\plan.json"
$app = New-Object -ComObject MSProject.Application
$p = $app.ActiveProject
$types = @{0 = 'FF'; 1 = 'FD'; 2 = 'DF'; 3 = 'DD'}
$tasks = foreach ($t in $p.Tasks) {
    if (-not $t) { continue }
    [ordered]@{
        id = $t.ID; wbs = $t.OutlineNumber; level = $t.OutlineLevel; name = $t.Name
        summary = [bool]$t.Summary; milestone = [bool]$t.Milestone; critical = [bool]$t.Critical
        dur = $t.Duration / 480; work = $t.Work / 480; cost = [double]$t.Cost
        start = $t.Start.ToString('yyyy-MM-dd HH:mm'); finish = $t.Finish.ToString('yyyy-MM-dd HH:mm')
        slack = $t.TotalSlack / 480; overalloc = [bool]$t.Overallocated
        preds = @($t.TaskDependencies | Where-Object { $_.To.ID -eq $t.ID } | ForEach-Object { "$($_.From.ID)$($types[[int]$_.Type])" })
        res = @($t.Assignments | ForEach-Object { [ordered]@{ r = $_.ResourceName; u = [int]($_.Units * 100); s = $_.Start.ToString('yyyy-MM-dd'); f = $_.Finish.ToString('yyyy-MM-dd') } })
    }
}
$res = foreach ($r in $p.Resources) {
    if (-not $r) { continue }
    [ordered]@{
        name = $r.Name; initials = $r.Initials; max = $r.MaxUnits * 100
        std = "$($r.StandardRate)"; ot = "$($r.OvertimeRate)"; cpu = [double]$r.CostPerUse; accrue = $r.AccrueAt
        work = $r.Work / 480; cost = [double]$r.Cost; peak = $r.PeakUnits * 100; over = [bool]$r.Overallocated
    }
}
$s = $p.ProjectSummaryTask
$data = [ordered]@{
    start = $p.ProjectStart.ToString('yyyy-MM-dd'); finish = $p.ProjectFinish.ToString('yyyy-MM-dd')
    dur = $s.Duration / 480; work = $s.Work / 480; cost = [double]$s.Cost; tasks = @($tasks); resources = @($res)
}
[IO.File]::WriteAllText($out, ($data | ConvertTo-Json -Depth 6), (New-Object Text.UTF8Encoding $false))
Write-Host "Exporte vers $out"
