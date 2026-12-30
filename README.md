# GPT Limit Monitor

A small floating window for Windows that shows what is left of the GPT 5-hour and weekly limits. Made for GPT Edu. In English or Korean, following the Windows display language.

It shows only the 5-hour and weekly limits. Monthly credits, and credits spent separately from these limits (such as Chat reasoning), are not shown.

![Expanded and collapsed windows](docs/screenshot.png)

## Requirements

- Windows 10 or 11 (tested on 11)
- Python 3 (tested on 3.12), no extra packages
- Codex desktop app for Windows, signed in

## Run

```powershell
git clone https://github.com/cyansky99/gpt-limit-monitor
cd gpt-limit-monitor
pythonw limit-monitor.pyw
```

## Use

| Action | Result |
|---|---|
| Click | Expand or collapse |
| Double-click | Move back to the bottom right |
| Drag | Move |
| Right-click | Refresh, refresh interval, theme, language, always on top, quit |

## Read

- Filled bar: amount left. Vertical line: time left until the reset.
- Red: too little left for the remaining time.
- Blue: a lot left and the reset is close.
- `Credits in use`: the limit is used up, and further use spends credits.
- Only the `5h` bar is dimmed: the weekly limit (`7d`) is used up.
- Only the `7d` bar is shown: the account has no 5-hour limit (Pro, for example).
- Everything is dimmed: no new value could be read. Right-click to see why.

Values are read from the Codex app every 3 minutes. No model is called, so checking does not use the limits.

## License

[MIT](LICENSE). If you publish a modified version, please link to this repo.

---

# 한국어

GPT의 5시간 한도와 주간 한도가 얼마나 남았는지 보여 주는 윈도우용 플로팅 창. GPT Edu 기준으로 만들었다. 윈도우 표시 언어에 따라 한국어나 영어로 나온다.

5시간·주간 한도만 보여 준다. 월간 크레딧과, Chat 추론처럼 한도와 따로 나가는 크레딧은 보이지 않는다.

![펼친 창과 접은 창](docs/screenshot-ko.png)

## 필요한 것

- 윈도우 10 또는 11 (11에서 시험)
- 파이썬 3 (3.12에서 시험), 추가 패키지 없음
- 윈도우용 Codex 데스크톱 앱, 로그인된 상태

## 실행

```powershell
git clone https://github.com/cyansky99/gpt-limit-monitor
cd gpt-limit-monitor
pythonw limit-monitor.pyw
```

## 조작

| 동작 | 결과 |
|---|---|
| 클릭 | 접기, 펼치기 |
| 더블클릭 | 오른쪽 아래 처음 자리로 돌아가기 |
| 끌기 | 옮기기 |
| 오른쪽 클릭 | 새로 읽기, 읽는 간격, 창 색, 언어, 항상 위에 두기, 끝내기 |

## 읽는 법

- 막대의 찬 길이: 남은 양. 세로선: 초기화까지 남은 시간.
- 빨강: 남은 시간에 비해 양이 모자람.
- 파랑: 많이 남았는데 곧 초기화됨.
- `크레딧 사용 중`: 한도를 다 써서, 더 쓰면 크레딧이 나감.
- 5시간 막대만 흐림: 주간 한도를 다 씀.
- 주간 막대만 보임: 5시간 한도가 없는 계정(예: Pro).
- 전체가 흐림: 새 값을 읽지 못함. 이유는 오른쪽 클릭 메뉴에 나옴.

값은 3분마다 Codex 앱에서 읽는다. 모델을 부르지 않으므로 한도를 쓰지 않는다.

## 라이선스

[MIT](LICENSE). 고친 버전을 공개할 때는 이 repo의 링크를 적어 주세요.
