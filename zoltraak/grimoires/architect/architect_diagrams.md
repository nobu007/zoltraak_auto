# 作業内容
要件定義書をもとに、`generated/[source_file_name]/` 配下へディレクトリ構成とアーキテクチャ図（PNG / Mermaid）を生成する実行可能な Python コードを出力してください。コードのみを出力し、Markdown のコードブロック記法（```）は使わないこと。

# 指示
1. `pathlib.Path` の `mkdir(parents=True, exist_ok=True)` を使用して `root_dir = Path("generated") / "[source_file_name]"` を作成する（存在しない `os.mkdirs` は使わない）
2. 必要なディレクトリ・空ファイルを作成し、`[source_file_path]` の内容を `root_dir / "README.md"` に書き込む
3. `diagrams` パッケージを使用して `root_dir / "diagrams" / "app_architecture"` にアーキテクチャ図 PNG を出力する（`show=False` を指定し、空の `with Cluster(...)` ブロックを残さない）
4. 生成コードはインポート・構文エラーのない即座に実行可能な状態にする

# 引用
- 要件定義書 = [source_content]
- 要件定義書ファイル = [source_file_path]
- ルートディレクトリ = generated/[source_file_name]/
