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
    顧客を見つける          :a3, 2025-08-27, 2025-08-30

    section イテレーション
    スプリント1             :s1, after a3, 1w
    スプリント2             :s2, after s1, 1w
    スプリント3             :s3, after s2, 1w

    section 提出準備
    リリース準備            :c1, after s3, 4d
    Zenn記事作成            :c2, after s3, 4d
    デモ動画作成            :c3, after s3, 4d
```
