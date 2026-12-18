<#
.SYNOPSIS
PowerShell runner for standalone skill repository fin-financial-health-ratio-audit.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/fin-financial-health-ratio-audit'
)

$ErrorActionPreference = 'Stop'
$SkillId = '246'
$SkillSlug = 'fin-financial-health-ratio-audit'
$RepoUrl = 'https://github.com/vbc-official/fin-financial-health-ratio-audit.git'

$RequiredInputs = @(
    @{ Field = 'BCTC 2-3 năm gần nhất'; Detail = 'Bảng Cân đối kế toán, Báo cáo Kết quả kinh doanh và Báo cáo Lưu chuyển tiền tệ.' },
    @{ Field = 'Thông tin ngành nghề'; Detail = 'Ngành hoạt động chính (Sản xuất, Thương mại, Dịch vụ, Xây lắp, Công nghệ) để đối chiếu chuẩn ngành (Benchmark).' },
    @{ Field = 'Chi tiết nợ vay & Lãi vay'; Detail = 'Phân tách nợ vay ngắn hạn, dài hạn, chi phí lãi vay và lịch trả nợ gốc trong năm tới.' },
    @{ Field = 'Thuyết minh công nợ & Tồn kho'; Detail = 'Chi tiết tuổi nợ phải thu, hàng tồn kho chậm luân chuyển và các giao dịch với bên liên kết.' }
)
$Checklist = @(
    'Bảng chẩn đoán 16 chỉ số tài chính cốt lõi qua 3 năm (kèm trạng thái Xanh/Vàng/Đỏ).',
    'Bảng phân tách DuPont ROE và Điểm số rủi ro Altman Z-Score.',
    'Báo cáo nhận diện Top 5 rủi ro tài chính tiềm ẩn (Red Flags) và Chất lượng dòng tiền.',
    'Kế hoạch hành động cải thiện các chỉ số yếu kém trong 90-180 ngày.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Chẩn đoán sức khỏe tài chính doanh nghiệp qua 16 chỉ số cốt lõi'
            Category = 'Tài chính Doanh nghiệp, Dòng tiền & Gọi vốn'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
