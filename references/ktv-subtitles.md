# KTV 字幕（ASS）

## 為什麼不能用 SRT

SRT 只能做到一句話出現、整句消失，做不到一個字一個字跟著旁白變色。KTV 字幕一定要用 ASS（Advanced Substation Alpha）+ FFmpeg `libass` 燒入。

## 資料來源：逐字時間軸

唯一依據是 ElevenLabs `creative_get_flow_run_status` 回傳的 `words`，每個字有 `start` / `end`（秒），例如：

```json
{"text": "在", "start": 0.0, "end": 0.32, "type": "word"}
{"text": "中", "start": 0.32, "end": 0.52, "type": "word"}
```

不可用估算、不可用平均每字秒數。旁白重生，逐字時間會變，ASS 要跟著重算。

## ASS 樣式

```ini
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Noto Sans CJK TC,28,&H00FFFF,&HFFFFFF,&H80000000,&H80000000,0,0,0,0,100,100,0,0,1,2,0,2,10,10,36,1
```

- `PrimaryColour &H00FFFF`：唱到的字，黃色（ASS 顏色是 BGR，黃色 = 00FFFF）
- `SecondaryColour &HFFFFFF`：還沒唱到的字，白色
- `OutlineColour &H80000000`：黑色描邊
- `Fontsize 28`，`Alignment 2`（置底置中），`MarginV 36`

## Dialogue 寫法

每段一行 Dialogue，開始時間是該段影片開始時間，結束時間是開始時間加旁白時長。每個字前面加 `\k<持續時間>`，持續時間單位是 10 毫秒，四捨五入到整數。

例如第 1 段，旁白「在中央山脈的高山上，住著布農族，台灣住得最高的原住民族。」（5.84 秒）：

```
Dialogue: 0,0:00:00.00,0:00:05.84,Default,,0,0,0,,{\k32}在{\k20}中{\k20}央{\k16}山{\k8}脈{\k16}的{\k24}高{\k32}山{\k40}上，{\k8}住{\k24}著{\k16}布{\k24}農{\k64}族，{\k20}台{\k20}灣{\k8}住{\k32}得{\k20}最{\k18}高{\k20}的{\k16}原{\k16}住{\k24}民{\k56}族。
```

注意：標點符號（，。）要跟著前一個字的 `\k` 一起算，不可單獨成一個 `\k`，否則會出現標點先變黃的怪現象。實作上用 `scripts/make_ktv_ass.py` 處理，不要手打。

## 生成方式

用 `scripts/make_ktv_ass.py`：

```bash
python3 scripts/make_ktv_ass.py \
  --words words-segment01.json \
  --start 0 \
  --output subtitles-ktv.ass
```

輸入 JSON 格式：`{"words": [{"text": "在", "start": 0.0, "end": 0.32}, ...], "start_offset": 0}`，每段一個 JSON，`start_offset` 是該段在全片的開始秒數（0、10、20、30、40、50）。

6 段的 Dialogue 全部寫進同一個 `.ass` 檔，再用 FFmpeg 燒入（見 `references/ffmpeg-recipes.md`）。

## 驗收

抽格檢查：

- 在一句話的中間抽格（例如第 1 段 2.5 秒），應該看到前半句是黃色、後半句還是白色。
- 在一句話結束後抽格（例如第 1 段 6 秒），字幕應該已經消失。
- 字不可出現方框亂碼，字體必須是 Noto Sans CJK TC。
- 若黃色一次整句亮起，代表 `\k` 時間算錯或樣式 Primary / Secondary 寫反了，要重算。
