# copilot-test-20261227

現在日時を返すFastAPIアプリです。Python 3.11以降が必要です。

```sh
python -m pip install -r requirements.txt
uvicorn src.main:app
```

`GET /datetime` はUTCの日時をISO 8601形式で返します。

```json
{"datetime": "2026-12-27T03:25:24.826000Z"}
```

`GET /tomorrow` はUTCの日付の1日後を`YYYY-MM-DD`形式で返します。

```json
{"date": "2026-12-28"}
```

テストは `python -m pytest` で実行できます。
GitHub Actionsでも、push時に自動実行されます。