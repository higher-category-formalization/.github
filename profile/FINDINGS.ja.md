# 形式化で見つかったこと

[English](FINDINGS.md) · **日本語**

原典に仮定の抜けや証明の飛躍がないか、検証器が想定どおりに動くかを調べています。ここに掲載しているのは調査段階の報告です。書名や実装名を選ぶと、各報告を英語で読めます。

| 書籍・論文 | 著者 | 報告数 |
| --- | --- | ---: |
| [Higher Topos Theory](finding/htt.md) | Jacob Lurie | 152 |
| [Elements of ∞-Category Theory](finding/riehl-verity.md) | Emily Riehl and Dominic Verity | 6 |
| [Higher Categories and Homotopical Algebra](finding/cisinski.md) | Denis-Charles Cisinski | 9 |
| [Synthetic Category Theory, Vol. I](finding/synthetic-category-theory.md) | Cisinski, Cnossen and Walde | 1 |
| [論文](finding/papers.md) | 各論文を参照 | 2 |

| 実装 | 報告数 |
| --- | ---: |
| [Lean（Higher Topos Theory）](finding/lean-htt.md) | 7 |
| [Lean（共通ライブラリ）](finding/lean-shared.md) | 2 |
| [Rzk と mRsk](finding/rzk-mrsk.md) | 2 |
| [Lean と Rzk の橋渡し](finding/lean-rzk-bridge.md) | 1 |

## 確認欄の読み方

**Issue** 番号から議論を、**Checks** から確認の根拠をたどれます。「—」は、その欄に公開された記録がないことを示します。

- **Machine** は、証明や反例などを検証器で確かめた記録です。
- **Independent** は、別の人や AI が議論を検討したり、結果を再現したりした記録です。
- **Human** は、人が指定の版の原文と指摘を照合した記録です。本人の了承がある場合に限り、**Checked by** に名前を記載します。

HTT の報告 **152件のうち32件** を人が原典と照合しました（「指摘を支持」32件）。確認対象を個別に選んでいるため、この結果から全体の正解率は推定できません。

[HTT の原典確認に参加する](REVIEW.md) · [確認調査の進捗](audit/README.md) · [訂正案のノート（PDF）](finding/findings.pdf)

[全報告をまとめて読む](finding/README.md) · [関連する GitHub Issue](FINDINGS-ISSUES.md)
