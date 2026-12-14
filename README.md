# 🎨 Pastel Drift

> 슬라이더를 움직이면 파스텔 도형들이 겹치고 흩어지며 매번 새로운 포스터가 만들어지는 웹앱

**Arts and Advanced Big Data · Week 5 · From Colab to the Web**

---

## What is this?

4주차에 Colab에서 만든 인터랙티브 포스터 *Pastel Drift*를 Streamlit 웹앱으로 옮긴 프로젝트입니다.
Colab에서는 코드를 직접 실행해야 포스터를 볼 수 있었지만, 이제는 링크만 열면 누구나 브라우저에서 바로 포스터를 만들고 저장할 수 있습니다.

## Features

| 기능 | 설명 |
|---|---|
| 🎨 Palette | Lilac, Mint, Dawn, Fog 네 가지 파스텔 색 조합 |
| 🧩 Layers | 겹쳐 그릴 도형 수 (3–20) |
| 🌊 Wobble | 도형 가장자리가 물결치는 정도 (0.00–0.60) |
| 🔢 Seed | 같은 숫자를 넣으면 언제나 같은 포스터가 나옴 (0–9999) |
| 🎲 Random seed | 버튼 한 번으로 새로운 구성 |
| ✏️ Poster title | 포스터 위쪽 제목을 직접 입력 |
| ⬇️ Download PNG | 지금 보이는 포스터를 이미지로 저장 |

## How it works

- **도형은 seed마다 한 번만 정해집니다.** 위치, 크기, 투명도, 가장자리 모양을 미리 정해 두고, 슬라이더로는 몇 개를 보여줄지와 얼마나 출렁일지만 바꿉니다. 그래서 Wobble을 바꿔도 도형이 엉뚱한 곳으로 이동하지 않습니다.
- **가장자리는 사인파로 만듭니다.** 점마다 무작위 값을 주면 톱니처럼 뾰족해지기 때문에, 주파수 2–5의 사인파를 겹쳐 부드러운 곡선을 만들었습니다.
- **제목 공간을 따로 둡니다.** 도형은 화면 아래쪽 86%에만 그려져 글자와 겹치지 않습니다.

## Files

```
app.py            Streamlit 앱 (포스터 생성 + 화면 구성)
requirements.txt  배포에 필요한 라이브러리 (streamlit, numpy, matplotlib)
README.md         이 문서
```

## Try it yourself

웹에서 바로 실행: Streamlit Community Cloud에 `main` 브랜치의 `app.py`로 배포

내 컴퓨터에서 실행:

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Credits

- 수업: Prof. Jahwan Koo, *Arts and Advanced Big Data*, Week 5 – From Colab to the Web Guide (pp. 4–5)
- 수업의 Streamlit 예제 구조를 참고했고, 도형 생성 방식과 팔레트, 부가 기능은 4주차 작업을 이어 새로 구성했습니다.
- AI 활용: 프롬프트로 코드를 생성하고 수정하는 과정에서 Claude(Anthropic)를 사용했습니다.
