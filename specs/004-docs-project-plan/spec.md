# Feature Specification: YouTubeLM（仮称）- YouTube動画からのWebページ自動生成

**Feature Branch**: `004-docs-project-plan`  
**Created**: 2025-09-15
**Status**: Draft  
**Input**: User description: "@docs/project-plan.md を参照してspecを作成して"

## Execution Flow (main)
```
1. Parse user description from Input
   → If empty: ERROR "No feature description provided"
2. Extract key concepts from description
   → Identify: actors, actions, data, constraints
3. For each unclear aspect:
   → Mark with [NEEDS CLARIFICATION: specific question]
4. Fill User Scenarios & Testing section
   → If no clear user flow: ERROR "Cannot determine user scenarios"
5. Generate Functional Requirements
   → Each requirement must be testable
   → Mark ambiguous requirements
6. Identify Key Entities (if data involved)
7. Run Review Checklist
   → If any [NEEDS CLARIFICATION]: WARN "Spec has uncertainties"
   → If implementation details found: ERROR "Remove tech details"
8. Return: SUCCESS (spec ready for planning)
```

---

## ⚡ Quick Guidelines
- ✅ Focus on WHAT users need and WHY
- ❌ Avoid HOW to implement (no tech stack, APIs, code structure)
- 👥 Written for business stakeholders, not developers

### Section Requirements
- **Mandatory sections**: Must be completed for every feature
- **Optional sections**: Include only when relevant to the feature
- When a section doesn't apply, remove it entirely (don't leave as "N/A")

### For AI Generation
When creating this spec from a user prompt:
1. **Mark all ambiguities**: Use [NEEDS CLARIFICATION: specific question] for any assumption you'd need to make
2. **Don't guess**: If the prompt doesn't specify something (e.g., "login system" without auth method), mark it
3. **Think like a tester**: Every vague requirement should fail the "testable and unambiguous" checklist item
4. **Common underspecified areas**:
   - User types and permissions
   - Data retention/deletion policies  
   - Performance targets and scale
   - Error handling behaviors
   - Integration requirements
   - Security/compliance needs

---

## User Scenarios & Testing *(mandatory)*

### Primary User Story
ユーザーはYouTubeのURLを入力し、好みのスタイルを選択するだけで、動画の内容が要約された美しく分かりやすいWebページを即座に生成できる。これにより、長時間の動画を視聴する手間を省き、要点を素早く把握し、生成されたページをSNSで簡単に共有できる。

### Acceptance Scenarios
1. **Given** ユーザーが有効なYouTubeのURLを入力し、「スタイリッシュ」スタイルを選択する。
2. **When** 「生成」ボタンをクリックする。
3. **Then** 30秒以内に、動画の要点をまとめたスタイリッシュなデザインのWebページが生成され、そのURLに自動で遷移する。

1. **Given** ユーザーが無効なYouTubeのURLを入力する。
2. **When** 「生成」ボタンをクリックする。
3. **Then** エラーメッセージ「無効なYouTube URLです」が表示される。

### Edge Cases
- 字幕（トランスクリプト）がない動画が入力された場合、どう処理するか？
- 非常に長い動画（例：3時間以上）が入力された場合、タイムアウトや処理性能にどう影響するか？
- 対応していない言語の動画が入力された場合、どうユーザーに通知するか？

---

## Requirements *(mandatory)*

### Functional Requirements
- **FR-001**: システムは、ユーザーが入力したYouTube URLを検証しなければならない。
- **FR-002**: システムは、Webページの視覚的スタイルを複数の選択肢から選べるようにしなければならない。
- **FR-003**: システムは、YouTube動画からメタデータ（タイトル、説明など）を取得できなければならない。
- **FR-004**: システムは、YouTube動画から日本語のトランスクリプトを取得できなければならない。
- **FR-005**: システムは、取得したメタデータとトランスクリプトを基に、Vertex AI Geminiを用いて構造化されたMarkdownを生成しなければならない。
- **FR-006**: システムは、生成されたMarkdownと選択されたスタイルを基に、Vertex AI Geminiを用いてHTMLコンテンツを生成しなければならない。
- **FR-007**: 生成されるHTMLは、3分で読める程度の分量でなければならない。
- **FR-008**: 生成されるHTMLは、SNSで共有したくなるような見栄えの良いデザインでなければならない。
- **FR-009**: システムは、生成したHTMLをSNS共有用のメタデータ（OGPなど）を含むHTMLテンプレートに埋め込まなければならない。
- **FR-010**: システムは、生成した最終的なHTMLファイルをGoogle Cloud Storageにアップロードし、推測困難な一意のURLを生成しなければならない。
- **FR-011**: ユーザーは、生成されたWebページからワンクリックでX（旧Twitter）に共有できなければならない。
- **FR-012**: システムは、処理の進行状況をリアルタイムでフロントエンドにストリーミングしなければならない。
- **FR-013**: システムは、クリップボードからYouTubeのURLをペースト入力できなければならない。
- **FR-014**: フロントエンドは、ユーザーがURLを入力した後、YouTube動画のサムネイルとメタデータを表示しなければならない。

### Key Entities *(include if feature involves data)*
- **YouTubeVideo**: ユーザーが入力したYouTube動画。属性としてURL、タイトル、説明、トランスクリプトを持つ。
- **GeneratedPage**: 生成されたWebページ。属性としてHTMLコンテンツ、スタイル、GCS上のURLを持つ。
- **StyleTemplate**: Webページの見た目を定義するテンプレート。

---

## Review & Acceptance Checklist
*GATE: Automated checks run during main() execution*

### Content Quality
- [ ] No implementation details (languages, frameworks, APIs)
- [ ] Focused on user value and business needs
- [ ] Written for non-technical stakeholders
- [ ] All mandatory sections completed

### Requirement Completeness
- [ ] No [NEEDS CLARIFICATION] markers remain
- [ ] Requirements are testable and unambiguous  
- [ ] Success criteria are measurable
- [ ] Scope is clearly bounded
- [ ] Dependencies and assumptions identified

---

## Execution Status
*Updated by main() during processing*

- [ ] User description parsed
- [ ] Key concepts extracted
- [ ] Ambiguities marked
- [ ] User scenarios defined
- [ ] Requirements generated
- [ ] Entities identified
- [ ] Review checklist passed

---
