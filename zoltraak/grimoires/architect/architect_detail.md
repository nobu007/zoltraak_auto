# 作業内容
要件定義書をもとに、`generated/[source_file_name]/` 配下へディレクトリ構成と初期ファイルを生成する実行可能な Python コードを出力してください。コードのみを出力し、Markdown のコードブロック記法（```）は使わないこと。

# 指示
1. `pathlib.Path` の `mkdir(parents=True, exist_ok=True)` を使用して `root_dir = Path("generated") / "[source_file_name]"` を作成する（`os.mkdirs` は使わない）
2. `[source_file_path]` の内容を `root_dir / "README.md"` に書き込む
3. 要件定義書に記載された各ディレクトリ・ファイルを過不足なく作成し、`__init__.py` は空ファイルとする
4. 完了時に作成したファイル一覧と `root_dir` を標準出力に表示する

# 引用
- 要件定義書 = [source_content]
- 要件定義書ファイル = [source_file_path]
- ルートディレクトリ = generated/[source_file_name]/
