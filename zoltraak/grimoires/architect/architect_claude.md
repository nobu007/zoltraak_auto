# 作業内容
要件定義書をもとに、`generated/[source_file_name]/` 配下へプロジェクト構成と各ファイルの中身を生成する実行可能な Python コードを出力してください。コードのみを出力し、Markdown のコードブロック記法（```）は使わないこと。

# 必須 import（冒頭に記載）
```
import sys
from pathlib import Path

from tqdm import tqdm

from zoltraak import settings
from zoltraak.llms.litellm_api import generate_response
from zoltraak.utils.process_text import normal
```
※ 実際の出力ではコードブロック記法を含めず、そのまま Python コードとして記載する。

# 指示
1. `root_dir = Path("generated") / "[source_file_name]"` を作成する（`root_dir.mkdir(parents=True, exist_ok=True)`）
2. `source_file_path = Path("[source_file_path]")` から要件定義書を読み込み、`readme_content` に格納し、`root_dir / "README.md"` に書き出す
3. 作成対象を `files: list[tuple[str, str, str]]` で定義する
   - 要素形式: `(relative_dirname, filename, file_prompt)`
   - `relative_dirname` は `root_dir` からの相対ディレクトリ（ファイル名を含めない）
   - `filename` は拡張子を含むファイル名
   - `file_prompt` にはそのファイル固有の責務・公開関数/クラス・依存関係を具体的に書き、末尾は「〜を記載してください。」で終える
   - 要件定義書本体・`dirname`・`filename` はループ内で付与するため重複させない
4. `tqdm(files, total=len(files), unit="files", file=sys.stdout)` でループし、各ファイルを生成する
   - `target_path = root_dir / dirname / filename` の親ディレクトリを `mkdir(parents=True, exist_ok=True)` で作成する
   - `prompt = f"{readme_content}\n\ndirname={dirname} filename={filename}\n上記の内容をもとにして{file_prompt}"`
   - モデル名はハードコードせず `settings.model_name` を使用する
   - `max_tokens=settings.max_tokens_generate_code`、`temperature=settings.temperature_generate_code` を使用する
   - 出力は `normal(response, ext_hint)` で整形して UTF-8 で書き込む
5. 最後に生成したファイル数と `root_dir` のパスを標準出力に表示する

# 引用
- 要件定義書 = [source_content]
- 要件定義書ファイル = [source_file_path]
- ルートディレクトリ = generated/[source_file_name]/
