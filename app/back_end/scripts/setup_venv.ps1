# Google Cloud Functions Python プロジェクトのセットアップスクリプト (PowerShell)
Write-Host "Google Cloud Functions Python プロジェクトのセットアップを開始します..." -ForegroundColor Green

# 仮想環境の確認・作成
if (Test-Path "venv") {
    Write-Host "既存の仮想環境が見つかりました。" -ForegroundColor Cyan
    $response = Read-Host "既存の仮想環境を削除して再作成しますか？ (y/N)"
    if ($response -eq "y" -or $response -eq "Y") {
        Write-Host "既存の仮想環境を削除中..." -ForegroundColor Yellow
        Remove-Item -Recurse -Force venv
        Write-Host "仮想環境を作成中..." -ForegroundColor Yellow
        python -m venv venv
    } else {
        Write-Host "既存の仮想環境を使用します。" -ForegroundColor Green
    }
} else {
    Write-Host "仮想環境を作成中..." -ForegroundColor Yellow
    python -m venv venv
}

if ($LASTEXITCODE -ne 0) {
    Write-Host "仮想環境の作成に失敗しました。Pythonがインストールされているか確認してください。" -ForegroundColor Red
    Read-Host "Enterキーを押して終了..."
    exit 1
}

# 仮想環境の有効化
Write-Host "仮想環境を有効化中..." -ForegroundColor Yellow
& .\venv\Scripts\Activate.ps1

# pipのアップグレード
Write-Host "pipをアップグレード中..." -ForegroundColor Yellow
python -m pip install --upgrade pip

if ($LASTEXITCODE -ne 0) {
    Write-Host "pipのアップグレードに失敗しました。" -ForegroundColor Red
    Read-Host "Enterキーを押して終了..."
    exit 1
}

# 必要なパッケージのインストール
Write-Host "依存関係をインストール中..." -ForegroundColor Yellow
Write-Host "※既にインストール済みのパッケージはスキップされます" -ForegroundColor Gray
pip install -r requirements.txt

if ($LASTEXITCODE -ne 0) {
    Write-Host "パッケージのインストールに失敗しました。requirements.txtを確認してください。" -ForegroundColor Red
    Read-Host "Enterキーを押して終了..."
    exit 1
}

Write-Host "セットアップが完了しました！" -ForegroundColor Green
Write-Host ""
Write-Host "使用方法:" -ForegroundColor Cyan
Write-Host "  仮想環境を有効化: .\venv\Scripts\Activate.ps1" -ForegroundColor White
Write-Host "  仮想環境を無効化: deactivate" -ForegroundColor White
Write-Host "  開発サーバー起動: python main.py" -ForegroundColor White
Write-Host ""
Read-Host "Enterキーを押して終了..."
