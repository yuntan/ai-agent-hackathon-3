---
marp: true
theme: default
paginate: true
header: "YouTubeLM — タイパ重視の動画要約サービス"
footer: "AI Agent Hackathon #3"
style: |
  section.lead {
    text-align: center;
  }
  section.lead h1 {
    font-size: 4rem;
    color: #FF3B30;
  }
  section.lead .concept-message {
    font-weight: bold;
    font-size: 1.6rem;
    text-decoration: underline;
    text-decoration-color: #FF3B30;
    text-decoration-style: double;
    text-underline-offset: 0.4em;
    margin-bottom: 2.5rem;
  }
---

<!-- _class: lead -->

# YouTubeLM

<p class="concept-message">タイパ重視の動画視聴者のための動画要約サービス</p>

**短時間で“わかった気に”から“思い出せる”へ**
**YouTubeから3分で読めるまとめを自動生成**

---

## タイパ時代における視聴体験の課題

- 動画は情報豊富だが、理解に時間と集中力が必要
- 視聴後に内容を忘れてしまい、再視聴するにも通しで見るのは非効率
- そもそも、「どの動画だったか」を思い出せない（インデックスがない）

---

## 既存のサービスの課題

<div style="display:flex; gap: 1rem; align-items:flex-start;">
  <div style="flex: 1;">
    <h3 style="margin: 0 0 1rem;">要約系・汎用チャット</h3>
    <ul>
      <li>NotebookLM</li>
      <li>Chrome拡張（YouTube要約）</li>
      <li>Gemini / ChatGPT / Claude</li>
    </ul>
    <br>
    <p>
      出力が<strong>文章中心</strong>で、<strong>読解に時間</strong>がかかる。<br>
      パッと見で全体像が掴みにくい。
    </p>
  </div>
  <div style="flex: 1;">
    <h3 style="margin: 0 0 1rem;">プレゼン自動生成・デザイン</h3>
    <ul>
      <li>Gamma / Canva</li>
      <li>Gemini Canvas / ChatGPT Canvas / Claude Artifact</li>
      <li>Manus / Devin</li>
    </ul>
    <p>
      <strong>操作が複雑</strong>で、<strong>作成に時間</strong>がかかる。<br>
      "サッと共有"がしづらい。
    </p>
  </div>
</div>

<br>

<strong>差別化:</strong> <u>簡単な操作で、パッと見で読める“視覚的な”要約を、時間をかけずに生成</u>

---

## コンセプト：簡単で、分かりやすく、時間をかけない

- わずか2ステップで生成できる簡単さ
- 3分でパッと見で読める、見て分かりやすい要約ページ
- 時間をかけずに動画の理解を深められる
