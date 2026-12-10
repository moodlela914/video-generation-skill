# Muse 60 秒範例影片：整體製作提示詞

> 這份文件本身就可以整份複製、貼給 AI 重建這支影片。內容全部對照實際成品 `workspace/video-example-60s/output/muse-example-60s-final.mp4` 與歷次製作紀錄彙整，不是憑印象寫的。

## 1. 專案定位與成品

- 目的：向老師介紹 Muse 是什麼、能幫什麼忙，60 秒就能看懂。
- 成品：60.00 秒、1280×720、24fps、H.264 + AAC，約 20 MB。
- 檔案：`workspace/video-example-60s/output/muse-example-60s-final.mp4`
- 附檔：字幕 `workspace/video-example-60s/subtitles.srt`、腳本 `workspace/video-example-60s/script.md`
- 語言：畫面不加文字，旁白與字幕用繁體中文（zh-TW）。
- 旁白聲音：ElevenLabs 複製聲音「紅焰」，台灣腔男聲。

## 2. 總長度與分段規則

- 總長 60 秒，拆成 6 段，每段正好 10 秒。
- 一則訊息最多生 6 支影片，每支約 10 秒，這是上限，不可一次生 60 秒。
- 每段旁白約 5.4–6.3 秒，短於 10 秒影片，段尾留白由背景音樂墊底，不可把旁白拉長或把影片剪短去遷就旁白。
- 6 段順序固定，不可調換。

## 3. 視覺風格（全片統一）

- 暖色扁平插畫風，橘色 AI 機器人為主角，奶油底、橘紅與金黃為主色。
- 場景：台灣國小教室與校園，老師與學生，氣氛明亮、溫暖、活潑。
- 全片統一風格描述詞，每段提示詞都要重複：「Warm flat illustration style」「soft orange and cream colors」「no text on screen」
- 畫面不加任何文字、標題、浮水印、商標。
- 機器人造型要一致：橘色、圓頭、藍色螢幕臉、笑臉。

## 4. 六段分鏡總表

| 段 | 時間 | 畫面 | 旁白 |
|---|---|---|---|
| 1 | 0–10 秒 | 明亮教室，橘色機器人揮手打招呼，老師微笑，陽光灑進來 | 大家好，我是 Muse，你的個人 AI 助理，隨時陪你工作，也陪你教學。 |
| 2 | 10–20 秒 | 老師對著平板跟機器人說話，說出備課需求，出現對話泡泡 | 只要用說的告訴我需求，我就能幫你備課、整理資料、想出新點子。 |
| 3 | 20–30 秒 | 機器人快速生成教案、學習單和分層練習，文件輕輕飛到老師手上 | 從教案、學習單，到分層練習，都能一次完成，省下好多時間。 |
| 4 | 30–40 秒 | 老師和學生一起用平板觀察植物，機器人在旁邊協助，課堂氣氛活潑 | 課堂上，我也能幫你設計活動、引導討論，讓每個孩子都參與其中。 |
| 5 | 40–50 秒 | 機器人幫忙排行程、訂房、提醒事項，日曆和地圖浮現 | 生活大小事，排行程、訂房、查資訊，也都可以交給我來處理。 |
| 6 | 50–60 秒 | 夕陽下老師、學生和橘色機器人一起揮手道別，畫面溫暖收尾 | 現在就開始，讓 Muse 成為你的專屬數位分身，一起把教學變得更輕鬆。 |

## 5. 影片生成提示詞（原文照用，不可改寫）

用 `media.generate_video` 生成，每段一次呼叫，共 6 次，`output_dir` 為 `workspace/video-example-60s/clips`。

### 第 1 段 clip01-opening
```
Warm flat illustration style, a friendly orange AI robot waving hello in a bright Taiwanese elementary school classroom, a smiling teacher beside it, morning sunlight through windows, students smiling in the background, gentle camera push-in, cheerful light piano music, no text on screen
```

### 第 2 段 clip02-ask
```
Warm flat illustration style, a Taiwanese elementary school teacher talking to a friendly orange AI robot on a tablet, asking for help preparing a lesson, speech bubbles appearing, bright classroom, soft orange and cream colors, gentle camera movement, light cheerful music, no text on screen
```

### 第 3 段 clip03-generate
```
Warm flat illustration style, a friendly orange AI robot quickly generating lesson plans and worksheets, papers floating gently into a teacher's hands, bright classroom, soft orange and cream colors, smooth camera movement, light cheerful music, no text on screen
```

### 第 4 段 clip04-classroom
```
Warm flat illustration style, a teacher and elementary students observing a green plant together with a tablet, a friendly orange AI robot assisting beside them, lively and joyful classroom, soft orange and cream colors, gentle camera movement, light cheerful music, no text on screen
```

### 第 5 段 clip05-life
```
Warm flat illustration style, a friendly orange AI robot helping plan a schedule, showing a calendar and a map with travel icons floating in the air, a teacher smiling and checking the plan, soft orange and cream colors, smooth camera movement, light cheerful music, no text on screen
```

### 第 6 段 clip06-closing
```
Warm flat illustration style, at warm sunset a teacher, elementary students and a friendly orange AI robot waving goodbye together in a schoolyard, warm golden light, soft orange and cream colors, slow gentle camera pull-back, warm cheerful music, no text on screen
```

生成後用 `ffprobe` 核對：每段必須是 10.000000 秒、1280×720、24fps、H.264 + AAC，缺一不可。

## 6. 旁白：ElevenLabs「紅焰」

- 帳號：moodlela@go.edu.tw（ElevenLabs 已連接）
- 聲音：紅焰，cloned，台灣腔男聲，`voice_id` 為 `esfjuUggkbzXmgj4zKT2`
- 模型：`eleven_v4`
- 每次生成 `generations_count` 為 1，不可重試生成（重試會再扣一次點數）。
- 6 段分開生成，全部放在同一個 Flow，Flow 名稱：Muse 60秒範例旁白，`flow_id` 為 `Zh3i5iI5EI53Irjqa4zp`。
- 生成後用 `creative_get_flow_run_status` 輪詢到 `all_completed: true`，再從 `content_url` 用 `curl -L` 下載 MP3，存到 `workspace/video-example-60s/audio/narration01.mp3` 至 `narration06.mp3`。
- 實際結果（ffprobe 驗證）：

| 段 | 旁白文字 | 時長 | 點數 |
|---|---|---|---|
| 1 | 大家好，我是 Muse，你的個人 AI 助理，隨時陪你工作，也陪你教學。 | 5.84 秒 | 18.0 |
| 2 | 只要用說的告訴我需求，我就能幫你備課、整理資料、想出新點子。 | 5.60 秒 | 15.0 |
| 3 | 從教案、學習單，到分層練習，都能一次完成，省下好多時間。 | 5.92 秒 | 14.0 |
| 4 | 課堂上，我也能幫你設計活動、引導討論，讓每個孩子都參與其中。 | 5.84 秒 | 15.0 |
| 5 | 生活大小事，排行程、訂房、查資訊，也都可以交給我來處理。 | 5.44 秒 | 14.0 |
| 6 | 現在就開始，讓 Muse 成為你的專屬數位分身，一起把教學變得更輕鬆。 | 6.24 秒 | 17.5 |
| 合計 | — | 34.88 秒 | 93.5 點 |

- 旁白文字不可更動，標點也要照原文。
- ElevenLabs 會回傳逐字時間軸（每個字 start / end），要保留，供第 8 節 KTV 字幕選用。

## 7. 字幕：SRT（已燒入版）

- 格式：SRT，時間軸以旁白實際秒數為準，不是估算。每段開始時間為該段影片開始時間（0、10、20、30、40、50 秒），結束時間為開始時間加旁白時長。
- 實際 SRT：

```
1
00:00:00,000 --> 00:00:05,840
大家好，我是 Muse，你的個人 AI 助理，隨時陪你工作，也陪你教學。

2
00:00:10,000 --> 00:00:15,600
只要用說的告訴我需求，我就能幫你備課、整理資料、想出新點子。

3
00:00:20,000 --> 00:00:25,920
從教案、學習單，到分層練習，都能一次完成，省下好多時間。

4
00:00:30,000 --> 00:00:35,840
課堂上，我也能幫你設計活動、引導討論，讓每個孩子都參與其中。

5
00:00:40,000 --> 00:00:45,440
生活大小事，排行程、訂房、查資訊，也都可以交給我來處理。

6
00:00:50,000 --> 00:00:56,240
現在就開始，讓 Muse 成為你的專屬數位分身，一起把教學變得更輕鬆。
```

- 燒入樣式：字體 `Noto Sans CJK TC`，字級 28，白色字、黑色描邊，置底置中，`MarginV=36`，`Outline=2`，`BorderStyle=1`，`Shadow=0`。
- 同時保留一份未燒入的 SRT 檔，方便使用者自行修改文字或時間。

## 8. KTV 字幕（選用，SRT 做不到，要改用 ASS）

- 可以做，做法不是 SRT，而是 ASS（Advanced Substation Alpha）+ FFmpeg `libass` 燒入。
- 原理：用第 6 節 ElevenLabs 回傳的逐字時間軸，每個字算出 `\k` 持續時間（單位：10 毫秒，例如 0.32 秒寫成 `\k32`），整段寫成一行 Dialogue。
- 樣式：未唱的字白色（SecondaryColour 白色），唱到的字變黃色（PrimaryColour 黃色），描邊黑色，字體與字級同第 7 節。
- 範例（第 1 段開頭）：`{\k24}大{\k8}家{\k40}好，{\k12}我{\k12}是{\k68}Muse，...`
- 注意：旁白重生時，逐字時間會變，ASS 要跟著重算；SRT 版與 KTV 版只能二選一燒入，不可同時燒兩種。

## 9. 背景音樂

- 沒有獨立的背景音樂檔，也不用現成的歌（不能抓 Spotify 的歌當配樂，也不能辨識歌曲）。
- 做法：用 6 支影片自帶的合成音樂當背景音樂，混音時壓低到音量 0.15，旁白音量 1.0，旁白優先，不可蓋過旁白。
- 混音用 FFmpeg `amix=inputs=2:normalize=0`，不可用 `normalize=1`（會把旁白音量拉亂）。

## 10. 合成：FFmpeg 8.1.2

### 10.1 串接 6 支影片
用 concat demuxer，`concat.txt` 依序寫入 6 支影片的絕對路徑：
```bash
ffmpeg -y -v error -f concat -safe 0 -i concat.txt -c copy output/combined_raw.mp4
```
驗證：`combined_raw.mp4` 必須是 60.042667 秒（6 支各 10 秒，容器誤差在可接受範圍）。

### 10.2 旁白混成 60 秒
每段旁白用 `adelay` 錯開 0、10000、20000、30000、40000、50000 毫秒，再 `amix`，最後補靜音到 60 秒：
```bash
ffmpeg -y -v error -i audio/narration01.mp3 -i audio/narration02.mp3 -i audio/narration03.mp3 -i audio/narration04.mp3 -i audio/narration05.mp3 -i audio/narration06.mp3 -filter_complex "[0:a]adelay=0|0[a0];[1:a]adelay=10000|10000[a1];[2:a]adelay=20000|20000[a2];[3:a]adelay=30000|30000[a3];[4:a]adelay=40000|40000[a4];[5:a]adelay=50000|50000[a5];[a0][a1][a2][a3][a4][a5]amix=inputs=6:normalize=0,apad,atrim=0:60[aout]" -map "[aout]" -c:a libmp3lame -q:a 3 audio/narration_mix.mp3
```
驗證：`narration_mix.mp3` 必須是 60.000000 秒。

### 10.3 最終合成（燒字幕 + 混音）
```bash
ffmpeg -y -v error -i output/combined_raw.mp4 -i audio/narration_mix.mp3 -filter_complex "[0:v]subtitles='/home/hatch/workspace/video-example-60s/subtitles.srt':force_style='FontName=Noto Sans CJK TC,FontSize=28,PrimaryColour=&HFFFFFF&,OutlineColour=&H80000000&,BorderStyle=1,Outline=2,Shadow=0,Alignment=2,MarginV=36'[v];[0:a]volume=0.15[bgm];[1:a]volume=1.0[nar];[bgm][nar]amix=inputs=2:normalize=0[aout]" -map "[v]" -map "[aout]" -c:v libx264 -preset medium -crf 20 -c:a aac -b:a 192k -t 60 output/muse-example-60s-final.mp4
```
驗證：最終檔必須是 60.000000 秒、1280×720、H.264 + AAC。

## 11. 檔案結構

```
workspace/video-example-60s/
  script.md
  subtitles.srt
  concat.txt
  clips/
    media-generation-clip01-opening-*.mp4
    media-generation-clip02-ask-*.mp4
    media-generation-clip03-generate-*.mp4
    media-generation-clip04-classroom-*.mp4
    media-generation-clip05-life-*.mp4
    media-generation-clip06-closing-*.mp4
  audio/
    narration01.mp3 … narration06.mp3
    narration_mix.mp3
  output/
    combined_raw.mp4
    muse-example-60s-final.mp4
    frames/
      frame_3s.jpg, frame_13s.jpg, frame_33s.jpg, frame_53s.jpg
```

## 12. 驗收清單

- [ ] 6 支影片各 10 秒、1280×720、24fps。
- [ ] 6 段旁白文字與上表完全一致，ffprobe 時長與上表一致。
- [ ] SRT 時間軸與旁白實際秒數一致。
- [ ] 最終檔 60.000000 秒、1280×720、H.264 + AAC。
- [ ] 抽格檢查：3 秒、13 秒、33 秒、53 秒，字幕清楚可讀、無方框亂碼，機器人造型一致。
- [ ] 旁白清楚，背景音樂沒有蓋過旁白。
- [ ] 播放全片一次，確認 6 段銜接處沒有黑畫面或跳音。

## 13. 已知限制（重建時要如實告知）

- 每支影片約 10 秒，一則訊息最多 6 支，超過要分次做。
- 不同分鏡的角色與場景不一定能 100% 連貫，要靠固定風格描述詞維持。
- 背景黑板等 AI 生成的背景文字可能出現亂碼，那是畫面本身的問題，不是字幕。
- 影片自帶音樂是 AI 合成的，不能指定用某一首現成的歌。
- 旁白短於影片是正常的，段尾由音樂墊底，不可為了填滿而放慢旁白。
- KTV 字幕要改用 ASS，不可用 SRT；旁白重生就要重算逐字時間。

## 14. 禁止事項

- 不可用無關圖片或影片冒充布農族、Muse 介面等實際內容（本片不適用此條，但套用此提示詞做其他主題時適用）。
- 不可虛構點數、秒數、檔案大小，全部以 ffprobe / ElevenLabs 回報為準。
- 不可用本機假數字冒充瀏覽人次或點閱數（本片無計數器）。
- 不可把 SRT 字幕時間用估算的，一定要用旁白實際秒數。
- 不可重試 ElevenLabs 生成來「換一個比較好的」，重試會再扣點數。
