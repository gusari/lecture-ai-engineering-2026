# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：glossary_search_glossary
- STEP 2 の [tool call]：`[tool call]   glossary_search_glossary({'query': '3レベル'})`
- STEP 3 の [tool call]：`[tool call]   fetch_fetch({'url': 'https://modelcontextprotocol.io/'})`
- STEP 4 の [tool call]：`[tool call]   aws_aws___search_documentation({'topics': ['general'], 'search_phrase': 'Amazon S3 versioning overview'})`
- 気づき・疑問：`app/mcp_servers.json` に設定を書き足すだけで、自作サーバー（`uv`）・公開サーバー（`uvx`）・外部ホスト型サーバー（`url`）の3種類を同じエージェントから呼び出せた。ツールが1個から8個に増えると入力トークン数も大きく増える（約819→約5,547）ことが確認でき、講義で学んだ「ツール定義によるコンテキスト消費」を実感した。

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎
- やったこと：`app/mcp_server.py` に `server.tool()(tools.get_lecture_summary)` の1行のみを追加し、エージェント側（`app/mcp_servers.json` / `app/mcp_agent.py`）は変更せずに、追加前後で `git status`、`--list-tools`、`--trace "第2回では何を学びますか？"`、`uv run pytest -q` を実行して比較した。
- 結果：`git status` で変更が `app/mcp_server.py` のみであることを確認。`--list-tools` で見えるツールが1個から2個（`glossary_get_lecture_summary` 追加）に増加し、`--trace` では変更前に `glossary_search_glossary({'query': '第2回'})` が呼ばれていたのに対し、変更後は `glossary_get_lecture_summary({'lecture': 2})` が呼ばれて第2回「ファインチューニングとLoRA」の要点を網羅的に回答できた。`uv run pytest -q` は `22 passed` で全件通過した。
- 気づき・疑問：エージェントが起動時にサーバーからツール一覧を動的に取得するため、サーバー側を1行書き足すだけでエージェント側を改修せずに新ツールを利用できる点が便利だった。