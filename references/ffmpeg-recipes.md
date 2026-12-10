# FFmpeg 合成指令（FFmpeg 8.1.2 已驗證）

## 1. 串接 6 支影片

`concat.txt` 依序寫入 6 支影片的絕對路徑：

```
file '/home/hatch/workspace/<project>/clips/clip01.mp4'
file '/home/hatch/workspace/<project>/clips/clip02.mp4'
...
```

```bash
ffmpeg -y -v error -f concat -safe 0 -i concat.txt -c copy output/combined_raw.mp4
ffprobe -v error -show_entries format=duration,size -of default=noprint_wrappers=1 output/combined_raw.mp4
```

驗證：60 秒影片應為約 60.04 秒（容器誤差）。

## 2. 旁白混成總長

每段旁白用 `adelay` 錯開 0、10000、20000、30000、40000、50000 毫秒：

```bash
ffmpeg -y -v error -i audio/narration01.mp3 -i audio/narration02.mp3 -i audio/narration03.mp3 -i audio/narration04.mp3 -i audio/narration05.mp3 -i audio/narration06.mp3 -filter_complex "[0:a]adelay=0|0[a0];[1:a]adelay=10000|10000[a1];[2:a]adelay=20000|20000[a2];[3:a]adelay=30000|30000[a3];[4:a]adelay=40000|40000[a4];[5:a]adelay=50000|50000[a5];[a0][a1][a2][a3][a4][a5]amix=inputs=6:normalize=0,apad,atrim=0:60[aout]" -map "[aout]" -c:a libmp3lame -q:a 3 audio/narration_mix.mp3
```

驗證：`narration_mix.mp3` 必須是 60.000000 秒。

## 3. 最終合成：燒 KTV 字幕 + 混音

ASS 版（預設）：

```bash
ffmpeg -y -v error -i output/combined_raw.mp4 -i audio/narration_mix.mp3 -filter_complex "[0:v]subtitles='/home/hatch/workspace/<project>/subtitles-ktv.ass'[v];[0:a]volume=0.15[bgm];[1:a]volume=1.0[nar];[bgm][nar]amix=inputs=2:normalize=0[aout]" -map "[v]" -map "[aout]" -c:v libx264 -preset medium -crf 20 -c:a aac -b:a 192k -t 60 output/<slug>-final.mp4
```

SRT 版（備份，僅在使用者明確不要 KTV 時用）：

```bash
ffmpeg -y -v error -i output/combined_raw.mp4 -i audio/narration_mix.mp3 -filter_complex "[0:v]subtitles='/home/hatch/workspace/<project>/subtitles.srt':force_style='FontName=Noto Sans CJK TC,FontSize=28,PrimaryColour=&HFFFFFF&,OutlineColour=&H80000000&,BorderStyle=1,Outline=2,Shadow=0,Alignment=2,MarginV=36'[v];[0:a]volume=0.15[bgm];[1:a]volume=1.0[nar];[bgm][nar]amix=inputs=2:normalize=0[aout]" -map "[v]" -map "[aout]" -c:v libx264 -preset medium -crf 20 -c:a aac -b:a 192k -t 60 output/<slug>-final.mp4
```

驗證：最終檔必須是 60.000000 秒、1280×720、H.264 + AAC。

## 4. 抽格檢查

```bash
mkdir -p output/frames
for t in 3 13 23 33 43 53; do ffmpeg -y -v error -ss $t -i output/<slug>-final.mp4 -frames:v 1 output/frames/frame_${t}s.jpg; done
```

用 `muse.read` 看圖：字幕清楚、KTV 黃色只亮到唱到的字、無方框亂碼。
