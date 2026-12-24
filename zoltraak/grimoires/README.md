# Grimoires 構成ガイド

このディレクトリには、`PromptManager` / `GrimoireUtil` が参照する指示書テンプレート（魔導書）を格納しています。

## ディレクトリ構成
- `architect/` : 要件定義書からプロジェクト構成・生成スクリプトを作るテンプレート
- `compiler/` : ユーザ要求から要件定義書・設計書を作るテンプレート
- `developer/` : 設計書から特定言語（Python / C# / Markdown）のコードを生成するテンプレート
- `formatter/` : 出力言語やコードスタイルを整えるテンプレート

## プレースホルダ規約
テンプレートを改修する際は、既存の置換キーを壊さないよう維持してください。
- `{prompt}` : ユーザ入力プロンプト
- `{source_content}` / `[source_content]` : 前レイヤのコンテンツ
- `[source_file_path]` / `[source_file_name]` : 入力ファイルパスと拡張子なし名称
- `{language}` : 出力言語名（`formatter/md_comment_lang.md` で使用）

## 今後の整理方針
- `formatter/md_comment_*.md`（28ファイル）は将来的に `md_comment_lang.md` へ統合予定
- `compiler/biz_consult_copy.md` および `compiler/dev_obj_lisp*` / `encode_lisp.md` は `tests/test_cli.py` から参照されているため、テスト更新とセットで整理する
- 詳細な棚卸し結果は `docs/GRIMOIRES_AUDIT.md` を参照
