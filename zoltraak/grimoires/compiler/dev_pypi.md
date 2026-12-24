# Python パッケージ開発 要件定義書

## ゴール: {prompt}

PyPI 配布を前提としたモダンな Python パッケージ（`pyproject.toml` / `src/` レイアウト）の要件定義書を作成してください。

## 1. 目的と公開 API
- 解決する課題と想定ユーザー
- 公開関数 / クラス / CLI コマンドの一覧と型シグネチャ

## 2. ディレクトリ構成
- `src/<pkg>/`、`tests/`、`pyproject.toml`、`README.md`、`LICENSE`、`.github/workflows/` を省略なしで記述

## 3. ビルド・依存関係・品質管理
- ビルドバックエンド（`hatchling` / `poetry-core` 等）、対応 Python バージョン（3.10+）
- リンタ/フォーマッタ（Ruff）、型チェック（mypy / pyright）、テスト（pytest）

## 4. リリース・CI/CD
- GitHub Actions でのテスト自動化
- Trusted Publishing（OIDC）による PyPI 公開手順とセマンティックバージョニング

## 5. セキュリティ・ドキュメント
- 依存更新・機密情報管理・最小インストール手順と使用例
