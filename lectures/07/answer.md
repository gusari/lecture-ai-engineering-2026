# 第7回 解答

# 第7回 解答

## 演習

- STEP 3 の plan の最後の行：
  `Plan: 36 to add, 0 to change, 0 to destroy.`

- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：
```text
  # aws_lambda_function.chat will be created
  + resource "aws_lambda_function" "chat" {
      + architectures                  = (known after apply)
      + arn                            = (known after apply)
      + code_sha256                    = (known after apply)
      + filename                       = "./.build/chat_lambda.zip"
      + function_name                  = "simplechat-chat"
      + handler                        = "index.lambda_handler"
      + id                             = (known after apply)
      + invoke_arn                     = (known after apply)
      + last_modified                  = (known after apply)
      + memory_size                    = 128
      + package_type                   = "Zip"
      + publish                        = false
      + qualified_arn                  = (known after apply)
      + qualified_invoke_arn           = (known after apply)
      + region                         = "us-east-1"
      + reserved_concurrent_executions = -1
      + response_streaming_invoke_arn  = (known after apply)
      + role                           = (known after apply)
      + runtime                        = "python3.14"
      + signing_job_arn                = (known after apply)
      + signing_profile_version_arn    = (known after apply)
      + skip_destroy                   = false
      + source_code_hash               = "97za2F2JQ5p2DkQFhVZZKgsRebHPG5rElraaqnXIPoM="
      + source_code_size               = (known after apply)
      + tags_all                       = {
          + "Environment" = "Dev"
          + "ManagedBy"   = "Terraform"
          + "Project"     = "simplechat"
        }
      + timeout                        = 30
      + version                        = (known after apply)

      + environment {
          + variables = {
              + "MODEL_ID"                = "us.amazon.nova-lite-v1:0"
              + "SHARED_BEDROCK_ROLE_ARN" = "arn:aws:iam::<ACCOUNT_ID>:role/simplechat-shared-bedrock"
            }
        }

      + ephemeral_storage (known after apply)

      + logging_config (known after apply)

      + tracing_config (known after apply)
    }
```

- STEP 4 の apply の最後の行：Apply complete! Resources: 36 added, 0 changed, 0 destroyed.
- STEP 4 の `cloudfront_distribution_id`：EOHNYPQ3P6OMS
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-12-03T03:29:26.089000+00:00 2026/12/03/[$LATEST]88a545859bed4ef5af3a94d63d138b19 Using model: us.amazon.nova-lite-v1:0
2026-12-03T03:29:30.573000+00:00 2026/12/03/[$LATEST]88a545859bed4ef5af3a94d63d138b19 Bedrock response: {"output": {"message": {"content": [{"text": "クラウドとは、主にインターネットを通じて、リモートにあるサーバーやストレージ、アプリケーション、サービスなどを利用できるようにする技術やサービスの総称です。クラウドコンピューティングとも呼ばれ、以下のような特徴があります：\n\n1. **オンデマンドのセルフサービス**：リソースを必要な時に簡単に利用できる。\n2. **ブロードネットワークアクセス**：様々なデバイスから、インターネットを通じてアクセスできる。\n3. **リソースのプーリング**：リソースを複数のユーザーに提供し、効率的に利用できる。\n4. **迅速な柔軟性と拡張性**：需要に応じて自動でリソースを調整できる。\n5. **メータードサービス**：リソースの利用状況を測定し、その利用状況に基づいて課金される。\n\nクラウドは主に以下のような形態で提供されています：\n\n- **IaaS (Infrastructure as a Service)**：仮想マシン、ストレージ、ネットワークなどの基盤設備を提供。\n- **PaaS (Platform as a Service)**：開発・運用環境を提供し、アプリケーション開発を支援。\n- **SaaS (Software as a Service)**：アプリケーションソフトウェアをインターネット上で提供。\n\nクラウドコンピューティングは、企業や個人がIT資源を柔軟に利用し、コストを削減し、効率性を高めることができるようにする技術です。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 8, "outputTokens": 304, "totalTokens": 312, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-03T03:29:30.590000+00:00 2026/12/03/[$LATEST]88a545859bed4ef5af3a94d63d138b19 REPORT RequestId: 3b5cd773-0e65-45ba-bea5-8ffb3406c7fa   Duration: 6215.31 ms    Billed Duration: 6553 ms        Memory Size: 128 MB     Max Memory Used: 92 MB  Init Duration: 336.80 ms

```

- 気づき・疑問：
terraform planで作成されるリソースや権限を事前に確認しapplyできるため、意図しない変更を防げることを感じた。
ログイン前のAPI呼び出しがGateway段階で401となり、不正利用を防げる仕組みが確認できた。

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：発展1
- やったこと：発展1まで。デプロイとmodelの差分確認
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
動作：2026-12-03 03:29 UTC に「クラウドとは何ですか？」を送信。使用モデルは us.amazon.nova-lite-v1:0、トークン数は入力 8・出力 304（合計 312）、実行時間は 6215.31 ms（コールドスタートの Init Duration 336.80 ms、最大メモリ 92 MB）。

公開範囲：画面 URL（CloudFront）自体はブラウザで開けるが、Cognito の allow_admin_create_user_only = true によりサインアップ画面はなく、allowed_emails に登録したユーザーのみログイン可能。未ログイン状態では API Gateway の Cognito Authorizer が 401（Unauthorized）を返すため、チャット API・LLM 呼び出しは実行できない。

構成：

画面配信（CDN）：aws_cloudfront_distribution.website、aws_cloudfront_origin_access_control.website

画面ファイル保存：aws_s3_bucket.website、aws_s3_object.index_html、aws_s3_object.config_js、aws_s3_object.frontend

認証：aws_cognito_user_pool.chatbot、aws_cognito_user_pool_client.chatbot、aws_cognito_user.allowed[0]

API 入口：aws_api_gateway_rest_api.chatbot、aws_api_gateway_authorizer.cognito、aws_api_gateway_stage.prod 等

アプリ処理・ログ：aws_lambda_function.chat、aws_iam_role.chat_lambda、aws_iam_role_policy.chat_lambda_bedrock、aws_cloudwatch_log_group.chat_lambda

月額試算（Amazon Nova Lite、us-east-1 従量単価：入力 $0.06 / 100万トークン、出力 $0.24 / 100万トークン）：

前提：利用者 100 人 × 1 日 10 回 × 20 日 = 20,000 回/月、1 回あたり入力 8 トークン・出力 304 トークン（STEP 5 実測値）と仮定。

入力：8 × 20,000 = 160,000 tokens (0.16M) → 0.16 × $0.06 = $0.0096

出力：304 × 20,000 = 6,080,000 tokens (6.08M) → 6.08 × $0.24 = $1.4592

推論の月額合計：約 $1.47 / 月（無料利用枠控除前。会話履歴が増えると入力トークンが増加するほか、Lambda・API Gateway・CloudFront・S3・CloudWatch Logs の利用料が別途発生する）。
- AI ツールを使った箇所と、自分で確かめた範囲：上記の記録整理、lambda.tf（Secrets Manager 参照と IAM ポリシー）および index.py（urllib.request を用いた Gemini API 呼び出し）のコード作成、月額試算の検算。自分でやったことはそれ以外。
- 気づき・疑問：Secrets Manager のシークレット値自体を Terraform に書かず AWS CLI で登録し、Terraform 側は data ソースで ARN のみを参照することで、state ファイルに API キーが平文で残るリスクを避けられる点が実務的で重要だと学んだ。

### 実装 の記録

<!-- 実装まで進んだら書きます。 -->

- 変更したところと理由：simplechat/terraform/terraform.tfvars の model_id を us.amazon.nova-lite-v1:0 から us.amazon.nova-micro-v1:0 に変更した。より軽量なモデルへ切り替えた際のインフラ変更差分（環境変数のみのインプレース更新）と、同一質問に対する回答・トークン数・応答時間の違いを確かめるため。
- plan の差分（最後の行と、変わるリソース）：最後の行：Plan: 0 to add, 1 to change, 0 to destroy.
変わるリソース：aws_lambda_function.chat の環境変数 MODEL_ID のみが update in-place された。
- 変更の前後の結果（同じ質問での違い）：会話をクリアし、同一の質問「クラウドとは何ですか？」を送信した。

変更前（nova-lite）：入力 8 / 出力 304 トークン、実行時間 6215.31 ms。クラウドの5つの特徴と IaaS/PaaS/SaaS の分類を中心に簡潔に説明した。

変更後（nova-micro）：入力 8 / 出力 382 トークン、実行時間 7079.76 ms。AWS・GCP・Azure・Slack などの具体的なサービス例を挙げながら、より長文で説明した。
- 戻し方と、戻した結果：terraform.tfvars の model_id を "us.amazon.nova-lite-v1:0" に書き直し、terraform plan -out=day7.tfplan（Plan: 0 to add, 1 to change, 0 to destroy.）を確認後に terraform apply day7.tfplan を実行し、Apply complete! Resources: 0 added, 1 changed, 0 destroyed. で元の設定に戻した。

### 発展1 の記録

<!-- 発展1 まで進んだら書きます。API キーは書きません。 -->

- 接続先と、使ったモデル：Google Gemini API
- API の仕様（認証・リクエストとレスポンスの形）：認証：HTTP ヘッダー x-goog-api-key に API キーを設定する。

リクエスト：contents 配列に {"role": "user" | "model", "parts": [{"text": "..."}]} の形式で会話履歴を渡す（フロントエンド側の assistant ロールは送信時に model へ変換）。生成設定は generationConfig（maxOutputTokens: 512, temperature: 0.7, topP: 0.9）。

レスポンス：本文は candidates[0].content.parts[0].text、終了理由は candidates[0].finishReason、トークン数は usageMetadata（promptTokenCount, candidatesTokenCount, totalTokenCount）に入る。
- API キーの渡し方：state に平文で残らないよう、AWS CLI で aws secretsmanager create-secret --name simplechat/gemini-api-key --secret-string "$GEMINI_API_KEY" を実行して登録した。
- 観測した失敗と、その原因・修正の根拠：1回目・2回目とも candidatesTokenCount が 508 に達し finishReason: "MAX_TOKENS" で回答が途中終了することを観測した（maxOutputTokens: 512 の設定によるもの）。
- 動作の結果（Lambda のログなど）：1回目（「クラウドとは何ですか？」）は promptTokenCount: 6, candidatesTokenCount: 508, Duration: 4634.82 ms（コールドスタート Init Duration: 331.92 ms）。続けて2回目（IaC に関する質問）を送ると、promptTokenCount が 522 に増えて会話履歴が引き継がれていること、ウォーム状態となり Duration: 2128.54 ms と応答が高速化したことを確認した。
- 元に戻した結果（発展2 に進む場合。plan の最後の行と、ログの `Using model:`）：発展1までで完了、該当なし。

### 発展2 の記録

<!-- 発展2 まで進んだら書きます。plan やログは、必要な部分を貼り付けてかまいません（アカウント ID・メールアドレスは伏せます。plan は STEP 3 の手順 5 のコマンドの結果から貼ります）。 -->

- 2-1 判断の基準（Green を出す前に決めたもの）：
- 2-1 Green の変更：
- 2-1 各段階の plan の最後の行（エイリアス化・カナリア・切り替え・切り戻し）：
- 2-1 カナリアの結果（バージョンごとの回数、ログで見た違い）：
- 2-1 切り替えたか、切り戻したか、その理由：
- 2-1 切り戻しにかかった時間：
- 2-1 Terraform を通さずに切り戻したときの plan と、どちらにそろえたか：
- 2-2 使った AI と、指示（貼り付け）：
- 2-2 ① デプロイの報告と、自分の判断：
- 2-2 ② カナリアの状況の報告と、自分の判断：
- 2-2 ③ 切り替えの報告と、自分の判断：
- 2-2 AI の誤り・ルールに反した動き、自分で行った 2-1 との違い：

## 片付け

<!-- 宿題まで書き終え、もう AWS を使わないと決めたときに片付けて、この欄を書いて push します。
     期限を過ぎても発展を続ける場合は「後で行う」を選んで予定の時期を書き、片付けたらこの欄を書き直して push します。 -->

- 片付けの状況：済
- `terraform destroy` の最後の行：Destroy complete! Resources: 37 destroyed.
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：バケット simplechat-tfstate-<ACCOUNT_ID>-us-east-1 を削除しました。
（※あわせて、発展1で作成した Secrets Manager のシークレット simplechat/gemini-api-key も aws secretsmanager delete-secret --force-delete-without-recovery で削除済み）
