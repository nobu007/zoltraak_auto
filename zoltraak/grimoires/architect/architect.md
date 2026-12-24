`source_content`

# 上記の要件定義をもとに、ディレクトリ・ファイル構成を生成するPythonコードを出力してください

## 指示
- 処理ロジックは実装せず、ディレクトリと空ファイル（または最小プレースホルダ）の構成のみ作成する
- すべてのファイルは `generated/` + `source_file_name` + `/` の配下に作成する
- `pathlib.Path` の `mkdir(parents=True, exist_ok=True)` と `touch(exist_ok=True)` を使用する
- Markdown のコードブロック記法（```）は使わず、そのまま実行できる Python コードのみ出力する
- 完了時に作成したルートディレクトリとファイル一覧を標準出力に表示する
