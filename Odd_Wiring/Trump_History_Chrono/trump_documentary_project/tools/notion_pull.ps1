param(
    [string]$RepositoryRoot = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path,
    [switch]$WhatIf
)

$ErrorActionPreference = 'Stop'

$ntn = Get-Command ntn -ErrorAction SilentlyContinue
if (-not $ntn) {
    $ntn = Get-ChildItem "$env:LOCALAPPDATA\Microsoft\WinGet\Packages" -Recurse -Filter ntn.exe -ErrorAction SilentlyContinue | Select-Object -First 1
}
if (-not $ntn) { throw 'Notion CLI (ntn) was not found. Install it and run ntn login first.' }
$ntnPath = if ($ntn -is [System.Management.Automation.ApplicationInfo]) { $ntn.Source } else { $ntn.FullName }

$files = @(
    @{ PageId='4277cd65-57c4-815c-99e2-ffb7a0bdaa5e'; Path='trump_documentary_project\DESIGN.md'; Mode='markdown' }
    @{ PageId='4277cd65-57c4-81b0-9124-d8034bfa8f05'; Path='trump_documentary_project\README.md'; Mode='markdown' }
    @{ PageId='4277cd65-57c4-8100-b53d-fcac460a3ae4'; Path='trump_documentary_project\00_project_admin\DECISION_LOG.md'; Mode='markdown' }
    @{ PageId='4277cd65-57c4-815f-b154-dce56ad508e4'; Path='trump_documentary_project\00_project_admin\PROJECT_BIBLE.md'; Mode='markdown' }
    @{ PageId='4277cd65-57c4-8146-ace1-df64576266c0'; Path='trump_documentary_project\00_project_admin\TOOL_INTEGRATION_AUDIT.md'; Mode='markdown' }
    @{ PageId='4277cd65-57c4-81e2-89a9-de1011a98358'; Path='trump_documentary_project\00_project_admin\VIDIQ_SPEND_LOG.csv'; Mode='raw' }
    @{ PageId='4277cd65-57c4-81b1-a4d7-e3cfe57d465b'; Path='trump_documentary_project\01_research\ARCHIVE_ASSET_PLAN.csv'; Mode='raw' }
    @{ PageId='4277cd65-57c4-81e0-a841-f26d3baa558e'; Path='trump_documentary_project\01_research\CLAIM_LEDGER.csv'; Mode='raw' }
    @{ PageId='4277cd65-57c4-817b-b098-e9b05dc97688'; Path='trump_documentary_project\01_research\LEGAL_PROCEEDINGS_TIMELINE.csv'; Mode='raw' }
    @{ PageId='4277cd65-57c4-8110-98d0-e9975b48a119'; Path='trump_documentary_project\01_research\MASTER_OUTLINE.md'; Mode='markdown' }
    @{ PageId='4277cd65-57c4-8154-9f4e-e3f1722d7e5c'; Path='trump_documentary_project\01_research\MASTER_TIMELINE.csv'; Mode='raw' }
    @{ PageId='4277cd65-57c4-8126-bb4f-c3a7cb656d31'; Path='trump_documentary_project\01_research\PERPLEXITY_SEARCH_INTEGRATION.md'; Mode='markdown' }
    @{ PageId='4277cd65-57c4-814f-8ddc-ddbbfc868455'; Path='trump_documentary_project\01_research\PHASE2_RESEARCH_SUMMARY.md'; Mode='markdown' }
    @{ PageId='4277cd65-57c4-817d-b649-f50a186ecd79'; Path='trump_documentary_project\01_research\PHASE3_RESEARCH_REPORT.md'; Mode='markdown' }
    @{ PageId='4277cd65-57c4-8197-be76-dae338ccf5c6'; Path='trump_documentary_project\01_research\SOURCE_AUDIT_AND_STORYLINE.md'; Mode='markdown' }
    @{ PageId='4277cd65-57c4-81c6-a4cb-f34324c6bf28'; Path='trump_documentary_project\01_research\SOURCE_CONTENT_REVIEW.csv'; Mode='raw' }
    @{ PageId='4277cd65-57c4-81e7-8336-ea37a68b4626'; Path='trump_documentary_project\01_research\SOURCE_REGISTER.csv'; Mode='raw' }
    @{ PageId='4277cd65-57c4-81e8-9d8c-e1d42f7fdaf1'; Path='trump_documentary_project\01_research\VIDIQ_REMOTION_HYPERFRAMES_WORKFLOW.md'; Mode='markdown' }
    @{ PageId='4277cd65-57c4-8164-ab9d-fecd3c463cdb'; Path='trump_documentary_project\01_research\VIDIQ_TITLE_STUDY.md'; Mode='markdown' }
    @{ PageId='4277cd65-57c4-8183-bc99-d4eaf16c06f8'; Path='trump_documentary_project\05_publish\REMOTE_LIVE_BROADCAST_ARCHITECTURE.md'; Mode='markdown' }
    @{ PageId='4277cd65-57c4-81bb-8389-fc118e163632'; Path='trump_documentary_project\05_publish\code_templates\ffmpeg_stream.sh'; Mode='raw' }
    @{ PageId='4277cd65-57c4-81a5-9501-dedf72eb4c93'; Path='trump_documentary_project\05_publish\code_templates\oauth_service.py'; Mode='raw' }
    @{ PageId='4277cd65-57c4-81fe-ac46-fb1ebb123d59'; Path='trump_documentary_project\05_publish\code_templates\odd-wiring-ffmpeg.service'; Mode='raw' }
    @{ PageId='4277cd65-57c4-8175-85d1-f41ccd319f64'; Path='trump_documentary_project\05_publish\code_templates\README.md'; Mode='markdown' }
    @{ PageId='4277cd65-57c4-8119-861a-c27f383d6c62'; Path='trump_documentary_project\05_publish\code_templates\requirements.txt'; Mode='raw' }
    @{ PageId='4277cd65-57c4-81d6-abb9-f600e5ff6553'; Path='trump_documentary_project\05_publish\code_templates\youtube_live_api.py'; Mode='raw' }
    @{ PageId='4277cd65-57c4-8176-8a01-ef20991e9cc0'; Path='trump_documentary_project\05_publish\github_workflows\validate-cloud-code.yml'; Mode='raw' }
    @{ PageId='4277cd65-57c4-816c-ade7-c5b6ba46d097'; Path='trump_documentary_project\tools\perplexity_search.py'; Mode='raw' }
    @{ PageId='4277cd65-57c4-8130-9b5b-d080f12b6318'; Path='trump_documentary_project\tools\README.md'; Mode='markdown' }
)

function Invoke-NotionGet([string]$Path) {
    $json = & $ntnPath api $Path 'page_size==100' 2>&1 | Out-String
    if ($LASTEXITCODE -ne 0) { throw $json.Trim() }
    return ($json | ConvertFrom-Json)
}

function Get-PlainText($RichText) {
    return (($RichText | ForEach-Object { $_.plain_text }) -join '')
}

function Convert-BlocksToText($Blocks, [string]$Mode) {
    $lines = [System.Collections.Generic.List[string]]::new()
    foreach ($block in $Blocks) {
        $type = $block.type
        $value = $block.$type
        if ($type -eq 'code') { $lines.Add((Get-PlainText $value.rich_text)); continue }
        if ($type -eq 'paragraph') { $lines.Add((Get-PlainText $value.rich_text)); continue }
        if ($type -match '^heading_([1-3])$') { $lines.Add(('#' * [int]$Matches[1]) + ' ' + (Get-PlainText $value.rich_text)); continue }
        if ($type -eq 'bulleted_list_item') { $lines.Add('- ' + (Get-PlainText $value.rich_text)); continue }
        if ($type -eq 'numbered_list_item') { $lines.Add('1. ' + (Get-PlainText $value.rich_text)); continue }
        if ($type -eq 'quote') { $lines.Add('> ' + (Get-PlainText $value.rich_text)); continue }
        if ($type -eq 'to_do') { $mark = if ($value.checked) { 'x' } else { ' ' }; $lines.Add("- [$mark] " + (Get-PlainText $value.rich_text)); continue }
    }
    $text = $lines -join [Environment]::NewLine
    if ($Mode -eq 'raw' -and $Blocks.Count -eq 1 -and $Blocks[0].type -eq 'code') { return $text.TrimEnd() + [Environment]::NewLine }
    return $text.TrimEnd() + [Environment]::NewLine
}

foreach ($file in $files) {
    $target = Join-Path $RepositoryRoot $file.Path
    if (-not (Test-Path (Split-Path $target))) { New-Item -ItemType Directory -Path (Split-Path $target) -Force | Out-Null }
    $response = Invoke-NotionGet "v1/blocks/$($file.PageId)/children"
    $content = Convert-BlocksToText $response.results $file.Mode
    if ($WhatIf) { Write-Output "WOULD_WRITE $($file.Path)"; continue }
    [System.IO.File]::WriteAllText($target, $content, (New-Object System.Text.UTF8Encoding($false)))
    Write-Output "WROTE $($file.Path)"
}
