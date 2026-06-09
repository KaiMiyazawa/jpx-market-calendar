# market-session-calendar

各市場の取引（立会）時間を iCalendar (.ics) 形式で生成するスクリプト集です。

## 対応市場

| 市場 | スクリプト | 出力ファイル | 取引時間 |
|------|-----------|-------------|---------|
| 日本株 (JPX) | `generate_jpx_calendar.py` | `jpx-market-calendar-2026.ics` | 午前 9:00–11:30 / 午後 12:30–15:30 (JST) |
| 米国株 (NYSE/NASDAQ) | `generate_us_calendar.py` | `us-market-calendar-2026.ics` | 9:30–16:00 (ET、早期終了日は 9:30–13:00) |

休場日はそれぞれの市場の祝日（`holidays` ライブラリの `Japan` / `NYSE`）に基づいて除外しています。

## 使い方

```bash
pip install -r requirements.txt
python3 generate_jpx_calendar.py   # 日本株
python3 generate_us_calendar.py    # 米国株
```

生成された `.ics` ファイルを Google カレンダー等にインポートして利用できます。
