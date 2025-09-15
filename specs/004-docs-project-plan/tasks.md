# Tasks: YouTubeLM Web Page Generator

**Input**: Design documents from `/specs/004-docs-project-plan/`

## Phase 3.1: Backend Setup
- [ ] T001 [P] `backend/`ディレクトリにFlaskプロジェクトの基本構造を作成する (`app.py`, `requirements.txt`)
- [ ] T002 [P] `backend/requirements.txt` に依存関係（Flask, yt-dlp, google-cloud-storage, vertexai）を追加する
- [ ] T003 [P] `backend/` に `pytest` の設定ファイル `pytest.ini` を作成する

## Phase 3.2: Frontend Setup
- [ ] T004 [P] `frontend/` ディレクトリに `npx create-next-app@latest` でNext.jsプロジェクトを作成する
- [ ] T005 [P] `frontend/` で `npx tailwindcss init -p` を実行しTailwind CSSをセットアップする
- [ ] T006 [P] `frontend/` に `shadcn/ui` と `Vercel AI Elements` をインストールし設定する

## Phase 3.3: Backend TDD (Tests First)
- [ ] T007 [P] `backend/tests/contract/test_api.py` に `/analyze` エンドポイントの契約テストを作成する (must fail)
- [ ] T008 [P] `backend/tests/integration/test_youtube.py` にYouTubeメタデータ取得の結合テストを作成する (must fail)
- [ ] T009 [P] `backend/tests/integration/test_transcript.py` にトランスクリプト取得の結合テストを作成する (must fail)

## Phase 3.4: Backend Core Implementation
- [ ] T010 `backend/src/api/main.py` に `/analyze` エンドポイントとSSEストリーミングの基本ロジックを実装する
- [ ] T011 `backend/src/domain/youtube.py` にYouTube APIからメタデータを取得するロジックを実装する
- [ ] T012 `backend/src/domain/transcript.py` に `yt-dlp` を使ってトランスクリプトを取得するロジックを実装する
- [ ] T013 `backend/src/domain/ai_service.py` にGemini APIを使ってMarkdownとHTMLを生成するロジックを実装する
- [ ] T014 `backend/src/domain/storage.py` にGCSへファイルをアップロードするロジックを実装する
- [ ] T015 `backend/src/api/main.py` ですべてのドメインロジックを統合し、エンドポイントを完成させる

## Phase 3.5: Frontend TDD (Tests First)
- [ ] T016 [P] `frontend/tests/integration/test_form.py` にURL入力とスタイル選択フォームの結合テストを作成する (must fail)
- [ ] T017 [P] `frontend/tests/integration/test_sse.py` にSSE受信と進捗表示の結合テストを作成する (must fail)

## Phase 3.6: Frontend Core Implementation
- [ ] T018 `frontend/src/app/page.tsx` にURL入力フォームとスタイル選択ドロップダウンのUIコンポーネントを実装する
- [ ] T019 `frontend/src/app/page.tsx` でバックエンドAPIを呼び出し、SSEイベントをリッスンするロジックを実装する
- [ ] T020 `frontend/src/components/streaming-display.tsx` にSSEで受信した進捗をリアルタイムに表示するコンポーネントを実装する
- [ ] T021 `frontend/src/app/` に生成されたページへ自動遷移するロジックを実装する
- [ ] T022 `frontend/src/components/share-button.tsx` にXへの共有ボタンコンポーネントを実装する

## Phase 3.7: Polish
- [ ] T023 [P] バックエンドの各ドメインサービスにユニットテストを追加する
- [ ] T024 [P] フロントエンドの各コンポーネントにユニットテストを追加する
- [ ] T025 [P] `README.md` を更新し、プロジェクトの概要と使い方を記述する

## Dependencies
- Setup (T001-T006) must be done first.
- Backend TDD (T007-T009) must be done before Backend Core Implementation (T010-T015).
- Frontend TDD (T016-T017) must be done before Frontend Core Implementation (T018-T022).
- T011, T012, T013, T014 can be implemented in parallel.
- T018, T020, T022 can be implemented in parallel.

## Parallel Example
```
# Launch T001-T006 together:
Task: "`backend/`ディレクトリにFlaskプロジェクトの基本構造を作成する (`app.py`, `requirements.txt`)"
Task: "`frontend/` ディレクトリに `npx create-next-app@latest` でNext.jsプロジェクトを作成する"
...

# Launch T007-T009 together:
Task: "`backend/tests/contract/test_api.py` に `/analyze` エンドポイントの契約テストを作成する (must fail)"
...
```
