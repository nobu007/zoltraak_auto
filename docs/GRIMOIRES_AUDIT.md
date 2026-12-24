# zoltraak_auto メンテ再開・grimoires 全78ファイル監査レポート

対象コミット: `e9880d0` (2025-01-20) / 作業日: 2026-12-24

## 1. 実施済み変更（`.patch` および `.zip` に反映済み）

### コード・CI・Docker

* `zoltraak/__init__.py`: 非推奨の `pkg_resources` を `importlib.metadata` に置換

* `zoltraak/llms/litellm_api.py`: `litellm` の遅延 import 化、`ModelStatsLogger` の安全な継承フォールバック、`API_MODELS` の `None` チェック、ファイル経由レジューム型プロキシモード（`ZOLTRAAK_PROXY_DIR`）を追加

* `zoltraak/eval/eval.py`: `deepeval` の遅延 import 化、`GEMINI_API_KEYS` の `None` チェック（`GEMINI_API_KEY` フォールバック付き）

* `.github/workflows/ci.yml`: `actions/checkout@v2` / `setup-python@v2` を `@v4` に更新、`pip install -e .[dev,test,lint]` を Poetry ベースへ修正

* `Dockerfile`: `appuser` / `root` で二重実行されていた Poetry インストールを削除

### 現代化済みコア魔導書（7ファイル）

* `architect/architect.md`: `pathlib.Path` ベース・実行可能コードのみ出力するよう整理

* `architect/architect_claude.md`: `os.mkdirs` バグ・文字化け・バッククォート混入・`gemini/gemini-1.5-flash` 直書きを解消し、`settings.model_name` 参照＋`pathlib.Path` 化

* `compiler/dev_obj.md`: 重複していた `## 4.` 番号を修正、ASCII 図を Mermaid（`classDiagram` / `sequenceDiagram`）へ移行し、型安全性・エラー処理・セキュリティ・テスト方針を追加

* `developer/dev_python.md`: Python 3.11+ 型ヒント・`pathlib`・Ruff 準拠・docstring 方針へ刷新

* `formatter/py_comment.md`: `black`＋全行右コメント指定を廃止し、Ruff＋Google スタイル docstring＋意図コメントへ移行

* `formatter/md_comment.md`: 簡潔な日本語 Markdown・Mermaid 優先・完全コード出力へ整理

* `formatter/md_comment_lang.md`: 多言語共通テンプレートを整理（28言語ファイルの統合先）

## 2. ファイル経由プロキシモードの使い方

```
export ZOLTRAAK_PROXY_DIR=.zoltraak_proxy

```

1. `generate_response` / `generate_response_raw` 呼び出し時にキャッシュを確認

2. 未作成なら `.zoltraak_proxy/pending_request.json` を出力し、`ProxyResponseRequired` を送出して停止

3. 会話側の AI や任意のスクリプトが回答を `response_path` に保存して再実行するとキャッシュヒットして続行

## 3. 検証結果（この環境での実測）

* `py_compile`（修正済み 3 ファイル）: **OK**

* `zoltraak` / `settings` / `grimoires_util` / `prompt_manager` / `litellm_api` / `eval` の import（`litellm`・`deepeval` 未導入状態）: **OK**（警告なし）

* `ZOLTRAAK_PROXY_DIR` による一時停止 → 応答書込 → 再実行キャッシュヒット（`generate_response` & `generate_response_raw`）: **OK**

* `eval._resolve_gemini_api_key()` の `None` 安全確認: **OK**

* 未検証: `magic_workflow` 全体実行はサブモジュール `InstantPromptBox` 未初期化（`git submodule update --init --recursive` が必要）および `litellm` / `deepeval` / Docker 未導入のため手元または CI で確認推奨

## 4. `grimoires/` 全78ファイル仕分け集計

| 区分 | ファイル数 | 
| ----- | ----- | 
| 現代化候補 | 32 | 
| 統合候補 | 27 | 
| 現代化済み | 7 | 
| 整理候補（実験） | 6 | 
| 維持（個別検証） | 3 | 
| 現代化候補（改名） | 1 | 
| 整理候補（複製） | 1 | 
| 整理候補（重複） | 1 | 

## 5. 全78ファイル一覧

| ファイル | 容量 | 行数 | 区分 | メモ | 
| ----- | ----- | ----- | ----- | ----- | 
| `architect/architect.md` | 737B | 10 | 現代化済み | 今回リライト済み（下記詳細参照） | 
| `architect/architect_claude.md` | 2,470B | 37 | 現代化済み | 今回リライト済み（下記詳細参照） | 
| `architect/architect_daiagrams.md` | 2,394B | 41 | 現代化候補（改名） | `architect_diagrams.md` へリネーム＋Mermaid/現行ライブラリ対応 | 
| `architect/architect_detail.md` | 1,545B | 22 | 現代化候補 | 型ヒント・Mermaid・テスト方針・現行フレームワーク前提へ順次更新 | 
| `architect/architect_detail_dir.md` | 2,953B | 71 | 現代化候補 | 型ヒント・Mermaid・テスト方針・現行フレームワーク前提へ順次更新 | 
| `architect/architect_develop.md` | 1,663B | 25 | 現代化候補 | 型ヒント・Mermaid・テスト方針・現行フレームワーク前提へ順次更新 | 
| `architect/architect_functor.md` | 671B | 12 | 現代化候補 | 型ヒント・Mermaid・テスト方針・現行フレームワーク前提へ順次更新 | 
| `compiler/biz_consult.md` | 3,766B | 99 | 維持（個別検証） | 特定用途テンプレート。必要に応じて表現・構成を更新 | 
| `compiler/biz_consult_copy.md` | 7,114B | 167 | 整理候補（複製） | `biz_consult.md` との差分確認後に統合・削除 | 
| `compiler/book_lecture_main.md` | 2,375B | 53 | 現代化候補 | 型ヒント・Mermaid・テスト方針・現行フレームワーク前提へ順次更新 | 
| `compiler/book_lecture_quiz.md` | 1,660B | 58 | 現代化候補 | 型ヒント・Mermaid・テスト方針・現行フレームワーク前提へ順次更新 | 
| `compiler/dev_akirapp.md` | 1,093B | 20 | 現代化候補 | 型ヒント・Mermaid・テスト方針・現行フレームワーク前提へ順次更新 | 
| `compiler/dev_aws.md` | 2,744B | 54 | 現代化候補 | 型ヒント・Mermaid・テスト方針・現行フレームワーク前提へ順次更新 | 
| `compiler/dev_code_python.md` | 504B | 21 | 現代化候補 | 型ヒント・Mermaid・テスト方針・現行フレームワーク前提へ順次更新 | 
| `compiler/dev_front.md` | 443B | 11 | 現代化候補 | 型ヒント・Mermaid・テスト方針・現行フレームワーク前提へ順次更新 | 
| `compiler/dev_func.md` | 1,463B | 30 | 現代化候補 | 型ヒント・Mermaid・テスト方針・現行フレームワーク前提へ順次更新 | 
| `compiler/dev_info_structure.md` | 1,617B | 29 | 現代化候補 | 型ヒント・Mermaid・テスト方針・現行フレームワーク前提へ順次更新 | 
| `compiler/dev_info_structure_final.md` | 1,581B | 29 | 現代化候補 | 型ヒント・Mermaid・テスト方針・現行フレームワーク前提へ順次更新 | 
| `compiler/dev_obj.md` | 2,027B | 37 | 現代化済み | 今回リライト済み（下記詳細参照） | 
| `compiler/dev_obj_file.md` | 4,519B | 160 | 現代化候補 | 型ヒント・Mermaid・テスト方針・現行フレームワーク前提へ順次更新 | 
| `compiler/dev_obj_final.md` | 4,714B | 172 | 現代化候補 | 型ヒント・Mermaid・テスト方針・現行フレームワーク前提へ順次更新 | 
| `compiler/dev_obj_lisp.md` | 1,413B | 1 | 整理候補（実験） | 難読化・実験用プロンプト。`examples/` またはアーカイブへ移動推奨 | 
| `compiler/dev_obj_lisp_g.md` | 2,759B | 1 | 整理候補（実験） | 難読化・実験用プロンプト。`examples/` またはアーカイブへ移動推奨 | 
| `compiler/dev_obj_lisp_g_base64.md` | 2,221B | 3 | 整理候補（実験） | 難読化・実験用プロンプト。`examples/` またはアーカイブへ移動推奨 | 
| `compiler/dev_obj_mermaid.md` | 2,523B | 49 | 現代化候補 | 型ヒント・Mermaid・テスト方針・現行フレームワーク前提へ順次更新 | 
| `compiler/dev_obj_modify.md` | 1,617B | 29 | 整理候補（重複） | `compiler/dev_info_structure.md` とバイト単位で完全一致 | 
| `compiler/dev_pypi.md` | 6,868B | 130 | 現代化候補 | 型ヒント・Mermaid・テスト方針・現行フレームワーク前提へ順次更新 | 
| `compiler/dev_react_fastapi.md` | 1,594B | 38 | 現代化候補 | 型ヒント・Mermaid・テスト方針・現行フレームワーク前提へ順次更新 | 
| `compiler/dev_request_python.md` | 409B | 16 | 現代化候補 | 型ヒント・Mermaid・テスト方針・現行フレームワーク前提へ順次更新 | 
| `compiler/dev_reveal_rite.md` | 1,397B | 35 | 維持（個別検証） | 特定用途テンプレート。必要に応じて表現・構成を更新 | 
| `compiler/dev_reveal_strict.md` | 5,657B | 129 | 維持（個別検証） | 特定用途テンプレート。必要に応じて表現・構成を更新 | 
| `compiler/dev_streamlit.md` | 1,856B | 45 | 現代化候補 | 型ヒント・Mermaid・テスト方針・現行フレームワーク前提へ順次更新 | 
| `compiler/dev_streamlit_mini.md` | 710B | 16 | 現代化候補 | 型ヒント・Mermaid・テスト方針・現行フレームワーク前提へ順次更新 | 
| `compiler/encode_lisp.md` | 100B | 3 | 整理候補（実験） | 難読化・実験用プロンプト。`examples/` またはアーカイブへ移動推奨 | 
| `compiler/front_faq.md` | 972B | 34 | 現代化候補 | 型ヒント・Mermaid・テスト方針・現行フレームワーク前提へ順次更新 | 
| `compiler/front_hp.md` | 1,047B | 35 | 現代化候補 | 型ヒント・Mermaid・テスト方針・現行フレームワーク前提へ順次更新 | 
| `compiler/general_def.md` | 447B | 12 | 現代化候補 | 型ヒント・Mermaid・テスト方針・現行フレームワーク前提へ順次更新 | 
| `compiler/general_md.md` | 202B | 9 | 現代化候補 | 型ヒント・Mermaid・テスト方針・現行フレームワーク前提へ順次更新 | 
| `compiler/general_prompt.md` | 3,274B | 80 | 現代化候補 | 型ヒント・Mermaid・テスト方針・現行フレームワーク前提へ順次更新 | 
| `compiler/general_reqdef.md` | 3,832B | 85 | 現代化候補 | 型ヒント・Mermaid・テスト方針・現行フレームワーク前提へ順次更新 | 
| `compiler/ref_create_directory.py` | 768B | 26 | 現代化候補 | 型ヒント・Mermaid・テスト方針・現行フレームワーク前提へ順次更新 | 
| `compiler/structure_full.md` | 1,298B | 37 | 現代化候補 | 型ヒント・Mermaid・テスト方針・現行フレームワーク前提へ順次更新 | 
| `developer/dev_csharp.md` | 429B | 11 | 現代化候補 | 型ヒント・Mermaid・テスト方針・現行フレームワーク前提へ順次更新 | 
| `developer/dev_markdown.md` | 3,346B | 132 | 現代化候補 | 型ヒント・Mermaid・テスト方針・現行フレームワーク前提へ順次更新 | 
| `developer/dev_python.md` | 1,050B | 13 | 現代化済み | 今回リライト済み（下記詳細参照） | 
| `encryption/emoji.md` | 432B | 3 | 整理候補（実験） | 難読化・実験用プロンプト。`examples/` またはアーカイブへ移動推奨 | 
| `formatter/md_comment.md` | 361B | 5 | 現代化済み | 今回リライト済み（下記詳細参照） | 
| `formatter/md_comment_ar.md` | 222B | 5 | 統合候補 | `md_comment_lang.md` の `{language}` 変数に統合可能 | 
| `formatter/md_comment_bn.md` | 223B | 5 | 統合候補 | `md_comment_lang.md` の `{language}` 変数に統合可能 | 
| `formatter/md_comment_de.md` | 219B | 5 | 統合候補 | `md_comment_lang.md` の `{language}` 変数に統合可能 | 
| `formatter/md_comment_en.md` | 221B | 5 | 統合候補 | `md_comment_lang.md` の `{language}` 変数に統合可能 | 
| `formatter/md_comment_es.md` | 221B | 5 | 統合候補 | `md_comment_lang.md` の `{language}` 変数に統合可能 | 
| `formatter/md_comment_fa.md` | 223B | 5 | 統合候補 | `md_comment_lang.md` の `{language}` 変数に統合可能 | 
| `formatter/md_comment_fr.md` | 219B | 5 | 統合候補 | `md_comment_lang.md` の `{language}` 変数に統合可能 | 
| `formatter/md_comment_hi.md` | 221B | 5 | 統合候補 | `md_comment_lang.md` の `{language}` 変数に統合可能 | 
| `formatter/md_comment_hu.md` | 225B | 5 | 統合候補 | `md_comment_lang.md` の `{language}` 変数に統合可能 | 
| `formatter/md_comment_id.md` | 226B | 5 | 統合候補 | `md_comment_lang.md` の `{language}` 変数に統合可能 | 
| `formatter/md_comment_it.md` | 221B | 5 | 統合候補 | `md_comment_lang.md` の `{language}` 変数に統合可能 | 
| `formatter/md_comment_ko.md` | 222B | 5 | 統合候補 | `md_comment_lang.md` の `{language}` 変数に統合可能 | 
| `formatter/md_comment_lang.md` | 336B | 5 | 現代化済み | 今回リライト済み（下記詳細参照） | 
| `formatter/md_comment_my.md` | 223B | 5 | 統合候補 | `md_comment_lang.md` の `{language}` 変数に統合可能 | 
| `formatter/md_comment_nl.md` | 221B | 5 | 統合候補 | `md_comment_lang.md` の `{language}` 変数に統合可能 | 
| `formatter/md_comment_pl.md` | 222B | 5 | 統合候補 | `md_comment_lang.md` の `{language}` 変数に統合可能 | 
| `formatter/md_comment_pt.md` | 227B | 5 | 統合候補 | `md_comment_lang.md` の `{language}` 変数に統合可能 | 
| `formatter/md_comment_ro.md` | 224B | 5 | 統合候補 | `md_comment_lang.md` の `{language}` 変数に統合可能 | 
| `formatter/md_comment_ru.md` | 221B | 5 | 統合候補 | `md_comment_lang.md` の `{language}` 変数に統合可能 | 
| `formatter/md_comment_sw.md` | 223B | 5 | 統合候補 | `md_comment_lang.md` の `{language}` 変数に統合可能 | 
| `formatter/md_comment_th.md` | 220B | 5 | 統合候補 | `md_comment_lang.md` の `{language}` 変数に統合可能 | 
| `formatter/md_comment_tl.md` | 234B | 5 | 統合候補 | `md_comment_lang.md` の `{language}` 変数に統合可能 | 
| `formatter/md_comment_tr.md` | 223B | 5 | 統合候補 | `md_comment_lang.md` の `{language}` 変数に統合可能 | 
| `formatter/md_comment_uk.md` | 225B | 5 | 統合候補 | `md_comment_lang.md` の `{language}` 変数に統合可能 | 
| `formatter/md_comment_ur.md` | 220B | 5 | 統合候補 | `md_comment_lang.md` の `{language}` 変数に統合可能 | 
| `formatter/md_comment_vi.md` | 226B | 5 | 統合候補 | `md_comment_lang.md` の `{language}` 変数に統合可能 | 
| `formatter/md_comment_zh.md` | 232B | 5 | 統合候補 | `md_comment_lang.md` の `{language}` 変数に統合可能 | 
| `formatter/md_comment_zh_hk_tw.md` | 233B | 5 | 統合候補 | `md_comment_lang.md` の `{language}` 変数に統合可能 | 
| `formatter/mediawiki_style.md` | 798B | 10 | 現代化候補 | 型ヒント・Mermaid・テスト方針・現行フレームワーク前提へ順次更新 | 
| `formatter/py_comment.md` | 388B | 1 | 現代化済み | 今回リライト済み（下記詳細参照） | 
| `interpretspec/hirokichi.md` | 4,799B | 72 | 整理候補（実験） | 難読化・実験用プロンプト。`examples/` またはアーカイブへ移動推奨 | 

## 6. PR テンプレート（コピペ用）

**タイトル**: `chore: resume maintenance, add file-handoff LLM proxy mode, and modernize core grimoires`

**本文**:

```
## 変更概要
- `pkg_resources` を `importlib.metadata` に置換
- `litellm` / `deepeval` を遅延 import 化し、外部依存なしでの単体確認・プロキシ実行に対応
- `ZOLTRAAK_PROXY_DIR` によるファイル経由レジューム型 LLM プロキシモードを追加
- `API_MODELS` / `GEMINI_API_KEYS` 未設定時の `None` クラッシュを修正
- `ci.yml` の非推奨 v2 Actions と Poetry インストール手順、`Dockerfile` の二重インストールを修正
- コア `grimoires/` 7ファイルを現行設計（`pathlib`, Ruff, Mermaid, モデル名非ハードコード）へ刷新

## フォローアップ候補
- `formatter/md_comment_*.md`（28ファイル）の `md_comment_lang.md` への統合
- `compiler/dev_obj_modify.md`（完全重複）と `compiler/biz_consult_copy.md` の整理
- `architect/architect_daiagrams.md` の typo 修正と実験用 grimoires のアーカイブ
- `pyproject.toml` の Python 上限・主要パッケージ（`deepeval`, `langfuse`, `litellm` 等）の段階更新
- 放置ブランチ（`add_md_converter.py`, `ci_test`, `litellm_latest`）と `InstantPromptBox` の確認

```