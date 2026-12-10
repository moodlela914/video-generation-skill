# ElevenLabs 旁白

## 帳號與聲音

- 帳號：moodlela@go.edu.tw，ElevenLabs 已連接，狀態用 `/opt/hatch/bin/elevenlabs-connector-cli status` 確認。
- 聲音：紅焰，cloned，台灣腔男聲，`voice_id esfjuUggkbzXmgj4zKT2`
- 模型：`eleven_v4`
- 每次生成 `generations_count` 為 1。

## 流程

1. 先開一個 Flow：
```bash
/opt/hatch/bin/elevenlabs-connector-cli creative_create_flow --arguments-json '{"context":"<影片名稱>旁白，6段紅焰聲音","name":"<影片名稱>旁白"}'
```
記下回傳的 `flow_id`，6 段都要傳同一個 `flow_id`。

2. 每段生成一次（6 段平行分派給 subagent 亦可，每段一個 subagent）：
```bash
/opt/hatch/bin/elevenlabs-connector-cli creative_generate_speech --arguments-json '{"context":"<影片名稱>旁白第N段，用紅焰聲音","prompt":"<旁白原文，不可更動>","model_id":"eleven_v4","voice_id":"esfjuUggkbzXmgj4zKT2","generations_count":1,"flow_id":"<flow_id>"}'
```

3. 輪詢到完成：
```bash
/opt/hatch/bin/elevenlabs-connector-cli creative_get_flow_run_status --arguments-json '{"context":"檢查旁白第N段是否完成","flow_id":"<flow_id>","session_ids":["<session_id>"]}'
```
等到 `all_completed: true`，`has_failures: false`。

4. 下載：
從回傳的 `content_url`（或 `media` 的 `master_url`）用 `curl -L` 下載 MP3，存到 `audio/narration0N.mp3`，再用 `ffprobe` 量時長。

## 費用與禁止事項

- 實際費用參考：Muse 範例 6 段共 93.5 點，布農族範例 6 段共 85 點，每段約 12.5–18 點。
- 絕對不可重試生成，重試會再扣一次點數。失敗時先看錯誤訊息，不要直接再跑一次。
- 逐字時間軸在 `creative_get_flow_run_status` 回傳的 `media[].words`，每個字有 `start` / `end`，要完整保存成 JSON，供 KTV 字幕用。

## 備援

若 ElevenLabs 連不上，退回內建 `/opt/hatch/bin/tts speak --language zh --text-stdin`，並明確告訴使用者這次不是紅焰的聲音。內建 TTS 沒有逐字時間軸，KTV 字幕就做不到，要改回 SRT 版，並如實告知。
