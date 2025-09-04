#!/bin/bash
echo "Google Cloud Functions Python プロジェクトのセットアップを開始します..."

# 仮想環境の作成
echo "仮想環境を作成中..."
python3 -m venv venv

# 仮想環境の有効化
echo "仮想環境を有効化中..."
source venv/bin/activate

# pipのアップグレード
echo "pipをアップグレード中..."
python -m pip install --upgrade pip

# 必要なパッケージのインストール
echo "依存関係をインストール中..."
pip install -r requirements.txt

echo "セットアップが完了しました！"
echo "仮想環境を有効化するには: source venv/bin/activate"
echo "仮想環境を無効化するには: deactivate"
