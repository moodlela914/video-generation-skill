# Video Generation Skill — 影片生成 Skill

一步一步帶你做完一支影片：腳本與分鏡、生成影片、生成旁白、生成 KTV 字幕、背景音樂，最後用 FFmpeg 合成並驗收。

## 預設

- 總長預設 60 秒，6 段 × 10 秒
- 旁白預設 ElevenLabs「紅焰」（台灣腔男聲）
- 字幕預設 KTV 版：唱到的字變黃色，沒唱到的字白色，用 ASS 檔燒入
- 背景音樂預設用影片自帶音樂壓低，不另外找歌

## 檔案

```
video-generation-skill/
  SKILL.md
  README.md
  references/
    muse-example-complete-prompt.md   # Muse 60 秒範例的完整提示詞，可整份複製重建
    ktv-subtitles.md                  # KTV 字幕 ASS 規格與範例
    ffmpeg-recipes.md                 # FFmpeg 串接、混音、燒字幕指令
    elevenlabs-narration.md           # ElevenLabs 旁白流程、Flow、輪詢、費用
  scripts/
    make_ktv_ass.py                   # 用逐字時間軸生成 ASS
    combine_video.sh                  # 串接 + 旁白混音 + 最終合成
  template/
    script-template.md                # 腳本與分鏡模板
    subtitles-example.ass             # KTV 字幕範例（Muse 第 1 段）
```

## 已驗證過的成品

- Muse 60 秒範例：`workspace/video-example-60s/output/muse-example-60s-final.mp4`，60 秒、1280×720，旁白 6 段共 93.5 點
- 布農族 60 秒宣傳片：小米祭儀＋八部合音＋射耳祭，旁白 6 段共 85 點

這兩支在做成 Skill 之前是用 SRT 字幕版完成的，Skill 版起改為預設 KTV 字幕版。

## 安裝

把整個 `video-generation-skill/` 資料夾放到 `~/workspace/custom-skills/` 即可使用。

## GitHub

公開 repo：https://github.com/moodlela914/video-generation-skill
