# 作業内容
要件定義書をもとに、`generated/[source_file_name]/` 配下へ開発着手用のスケルトンとテスト構成を生成する実行可能な Python コードを出力してください。コードのみを出力し、Markdown のコードブロック記法（```）は使わないこと。

# 指示
1. `pathlib.Path` で `root_dir = Path("generated") / "[source_file_name]"` を作成する
2. `[source_file_path]` の内容を `root_dir / "README.md"` に書き込む
3. ソースディレクトリ・`tests/`・設定ファイル（`pyproject.toml` 等）を作成し、既存コードと整合する最小のスケルトンを配置する
4. 構文エラー・存在しない API 呼び出し（`os.mkdirs` 等）を含めず、即座に実行可能な状態にする

# 引用
- 要件定義書 = [source_content]
- 要件定義書ファイル = [source_file_path]
- ルートディレクトリ = generated/[source_file_name]/
