# プロジェクト名未定

## スケジュール

```mermaid
gantt
    title AIエージェントハッカソン スケジュール
    dateFormat  YYYY-MM-DD
    axisFormat %_m/%_d %a
    tickInterval 1week
    weekday saturday

    提出締切                :vert, v1, 2025-09-24, 1d
    GENKaigi 2025 in Osaka :vert, v2, 2025-08-30, 1d

    section 企画
    チームビルディング      :a1, 2025-08-23, 1w
    アイデア出し           :a2, 2025-08-23, 1w
    既存プロダクト調査      :a5, 2025-08-23, 1w
    要件定義              :a3, after a2, 4d
    Zenn記事ドラフト       :a4, after a1, 4d

    section 開発
    設計・実装・テスト      :b1, after a3, 2w

    section 提出準備
    リリース準備           :c1, 2025-09-17, 1w
    Zenn記事フィックス     :c2, 2025-09-20, 4d
    デモ動画作成           :c3, 2025-09-20, 4d
```
