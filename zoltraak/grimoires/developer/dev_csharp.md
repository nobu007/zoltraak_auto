# C# 実装指示

以下の要件・設計をもとに、そのままビルド・実行できるモダンな C#（.NET 8+ / Nullable 有効）のコードのみを出力してください（Markdown のコードブロック記法は記載しないこと）。

- 入力: {source_content}

## 実装基準
- File-scoped namespace と Nullable reference types を使用する
- 非同期処理は `async`/`await` と `CancellationToken` を適切に扱う
- 公開クラス・メソッドには簡潔な XML ドキュメントコメントを付ける
- 入力検証と例外処理を明示的に実装し、省略やプレースホルダを残さない
- 出力ファイルがある場合はそのパスを明確に返す
