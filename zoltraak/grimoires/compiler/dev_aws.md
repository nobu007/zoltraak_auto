# [システム名] の AWS アーキテクチャ設計書

## ゴール: {prompt}

コスト最適化・セキュリティ・運用自動化（IaC）を重視した AWS 構成の設計書を作成してください。

## 1. 要件整理
- 想定トラフィック・SLA/SLO・RTO/RPO・データ保持期間

## 2. アーキテクチャ構成（Mermaid）
- Mermaid `flowchart` で VPC / サブネット / コンピューティング / DB / ストレージ / 監視の接続関係を図示する

## 3. 主要サービス選定と代替案
- 用途・採用サービス・選定理由・代替案・概算コスト要因を表形式で整理する

## 4. セキュリティ設計（最小権限）
- IAM ロール分離（OIDC 連携推奨）、暗号化（KMS / TLS）、Secrets Manager、ネットワーク制限（Security Group / WAF）

## 5. IaC・CI/CD・可観測性
- CDK / Terraform 等によるコード管理
- CloudWatch（ログ・メトリクス・アラーム）とコスト通知（Budgets）
