# Implementation Plan: [FEATURE]


**Branch**: `004-docs-project-plan` | **Date**: 2025-09-15 | **Spec**: 004-docs-project-plan
**Input**: Feature specification from `/specs/004-docs-project-plan/spec.md`

## Execution Flow (/plan command scope)
```
1. Load feature spec from Input path
   → If not found: ERROR "No feature spec at {path}"
2. Fill Technical Context (scan for NEEDS CLARIFICATION)
   → Detect Project Type from context (web=frontend+backend, mobile=app+api)
   → Set Structure Decision based on project type
3. Evaluate Constitution Check section below
   → If violations exist: Document in Complexity Tracking
   → If no justification possible: ERROR "Simplify approach first"
   → Update Progress Tracking: Initial Constitution Check
4. Execute Phase 0 → research.md
   → If NEEDS CLARIFICATION remain: ERROR "Resolve unknowns"
5. Execute Phase 1 → contracts, data-model.md, quickstart.md, agent-specific template file (e.g., `CLAUDE.md` for Claude Code, `.github/copilot-instructions.md` for GitHub Copilot, or `GEMINI.md` for Gemini CLI).
6. Re-evaluate Constitution Check section
   → If new violations: Refactor design, return to Phase 1
   → Update Progress Tracking: Post-Design Constitution Check
7. Plan Phase 2 → Describe task generation approach (DO NOT create tasks.md)
8. STOP - Ready for /tasks command
```

**IMPORTANT**: The /plan command STOPS at step 7. Phases 2-4 are executed by other commands:
- Phase 2: /tasks command creates tasks.md
- Phase 3-4: Implementation execution (manual or via tools)

## Summary
YouTube動画のURLを入力すると、その内容を分析・要約し、美しいWebページを生成するAIサービス。バックエンドはFlask、フロントエンドはNext.jsとTailwind CSSで構築し、SSEでリアルタイムに進捗を通知する。

## Technical Context
**Language/Version**: Python 3.11, TypeScript
**Primary Dependencies**: Flask, Next.js, shadcn/ui, Vercel AI Elements, Tailwind CSS, yt-dlp, google-cloud-storage, vertexai
**Storage**: Google Cloud Storage
**Testing**: pytest, npm test
**Target Platform**: Web (PC)
**Project Type**: web
**Performance Goals**: 30秒以内に処理完了
**Constraints**: バックエンドからフロントエンドへのストリーミングにはSSEを使用する
**Scale/Scope**: 同時アクセスユーザー数の想定：10

## Constitution Check
*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**Simplicity**:
- Projects: 2 (backend, frontend)
- Using framework directly? Yes (Flask, Next.js)
- Single data model? Yes
- Avoiding patterns? Yes

**Architecture**:
- EVERY feature as library? No, monolithic backend and frontend.
- Libraries listed: N/A
- CLI per library: N/A
- Library docs: N/A

**Testing (NON-NEGOTIABLE)**:
- RED-GREEN-Refactor cycle enforced? No
- Git commits show tests before implementation? No
- Order: Contract→Integration→E2E→Unit strictly followed? No
- Real dependencies used? No
- Integration tests for: new libraries, contract changes, shared schemas? No
- FORBIDDEN: Implementation before test, skipping RED phase. No.

**Observability**:
- Structured logging included? Yes, Google Cloud Logging for backend.
- Frontend logs → backend? No
- Error context sufficient? Yes, will be enforced.

**Versioning**:
- Version number assigned? No
- BUILD increments on every change? No
- Breaking changes handled? N/A

## Project Structure

### Documentation (this feature)
```
specs/004-docs-project-plan/
├── plan.md              # This file (/plan command output)
├── research.md          # Phase 0 output (/plan command)
├── data-model.md        # Phase 1 output (/plan command)
├── quickstart.md        # Phase 1 output (/plan command)
├── contracts/           # Phase 1 output (/plan command)
└── tasks.md             # Phase 2 output (/tasks command - NOT created by /plan)
```

### Source Code (repository root)
```
# Option 2: Web application (when "frontend" + "backend" detected)
backend/
├── src/
│   ├── models/
│   ├── services/
│   └── api/
└── tests/

frontend/
├── src/
│   ├── components/
│   ├── pages/
│   └── services/
└── tests/
```

**Structure Decision**: Option 2: Web application

## Phase 0: Outline & Research
1. **Extract unknowns from Technical Context** above:
   - For each NEEDS CLARIFICATION → research task
   - For each dependency → best practices task
   - For each integration → patterns task

2. **Generate and dispatch research agents**:
   ```
   For each unknown in Technical Context:
     Task: "Research {unknown} for {feature context}"
   For each technology choice:
     Task: "Find best practices for {tech} in {domain}"
   ```

3. **Consolidate findings** in `research.md` using format:
   - Decision: [what was chosen]
   - Rationale: [why chosen]
   - Alternatives considered: [what else evaluated]

**Output**: research.md with all NEEDS CLARIFICATION resolved

## Phase 1: Design & Contracts
*Prerequisites: research.md complete*

1. **Extract entities from feature spec** → `data-model.md`:
   - Entity name, fields, relationships
   - Validation rules from requirements
   - State transitions if applicable

2. **Generate API contracts** from functional requirements:
   - For each user action → endpoint
   - Use standard REST/GraphQL patterns
   - Output OpenAPI/GraphQL schema to `/contracts/`

3. **Generate contract tests** from contracts:
   - One test file per endpoint
   - Assert request/response schemas
   - Tests must fail (no implementation yet)

4. **Extract test scenarios** from user stories:
   - Each story → integration test scenario
   - Quickstart test = story validation steps

5. **Update agent file incrementally** (O(1) operation):
   - Run `/scripts/bash/update-agent-context.sh gemini` for your AI assistant
   - If exists: Add only NEW tech from current plan
   - Preserve manual additions between markers
   - Update recent changes (keep last 3)
   - Keep under 150 lines for token efficiency
   - Output to repository root

**Output**: data-model.md, /contracts/*, failing tests, quickstart.md, agent-specific file

## Phase 2: Task Planning Approach
*This section describes what the /tasks command will do - DO NOT execute during /plan*

**Task Generation Strategy**:
- Load `/templates/tasks-template.md` as base
- **Backend**:
  - Flaskアプリケーションのセットアップ（`app.py`, `requirements.txt`）
  - SSEストリーミングエンドポイント `/analyze` の実装
  - YouTubeメタデータ取得ロジックの実装 (`youtube.py`)
  - トランスクリプト取得ロジックの実装 (`transcript.py`)
  - Gemini API連携によるMarkdownおよびHTML生成ロジックの実装 (`ai_service.py`)
  - GCSへのファイルアップロードロジックの実装 (`storage.py`)
- **Frontend**:
  - Next.jsアプリケーションのセットアップ
  - Tailwind CSS, shadcn/ui, Vercel AI Elements の導入
  - URL入力フォームとスタイル選択ドロップダウンの実装
  - SSE受信と進捗表示UIの実装
  - 生成されたページへの自動遷移機能の実装
  - Xへの共有ボタンの実装

**Ordering Strategy**:
- TDD order: Tests before implementation 
- Dependency order: Backend API first, then Frontend UI
- Mark [P] for parallel execution (independent files)

**Estimated Output**: 25-30 numbered, ordered tasks in tasks.md

**IMPORTANT**: This phase is executed by the /tasks command, NOT by /plan

## Phase 3+: Future Implementation
*These phases are beyond the scope of the /plan command*

**Phase 3**: Task execution (/tasks command creates tasks.md)  
**Phase 4**: Implementation (execute tasks.md following constitutional principles)  
**Phase 5**: Validation (run tests, execute quickstart.md, performance validation)

## Complexity Tracking
*Fill ONLY if Constitution Check has violations that must be justified*

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| Monolithic backend/frontend | This is a simple prototype for a hackathon. | Microservices architecture is overkill. |


## Progress Tracking
*This checklist is updated during execution flow*

**Phase Status**:
- [x] Phase 0: Research complete (/plan command)
- [x] Phase 1: Design complete (/plan command)
- [x] Phase 2: Task planning complete (/plan command - describe approach only)
- [ ] Phase 3: Tasks generated (/tasks command)
- [ ] Phase 4: Implementation complete
- [ ] Phase 5: Validation passed

**Gate Status**:
- [x] Initial Constitution Check: PASS
- [ ] Post-Design Constitution Check: PASS
- [x] All NEEDS CLARIFICATION resolved
- [ ] Complexity deviations documented

---
*Based on Constitution v2.1.1 - See `/memory/constitution.md`*