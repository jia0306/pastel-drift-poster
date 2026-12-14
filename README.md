# Week 5 — Interactive Generative Poster

Arts and Advanced Big Data / From Colab to the Web

## About

수업 안내 PDF의 Streamlit 예제 코드를 바탕으로 만든 실습용 앱 **Pastel Drift**입니다. Colab에서 만든 인터랙티브 포스터를 웹으로 옮겨, 코드를 실행하지 않아도 브라우저에서 바로 포스터를 조절할 수 있습니다.

seed 하나가 최대 20개 도형의 위치, 크기, 투명도, 윤곽 노이즈를 미리 정합니다. 슬라이더는 보이는 도형 개수와 윤곽이 출렁이는 정도만 바꾸기 때문에, 값을 조절해도 도형이 다른 자리로 튀지 않습니다. 윤곽은 낮은 주파수의 사인파 몇 개를 더해 만들어 톱니 없이 부드럽게 휘어집니다.

## Controls

- Poster title: 포스터 상단에 표시되는 제목
- Palette: Lilac / Mint / Dawn / Fog
- Layers: 도형 개수 (3–20)
- Wobble: 도형 윤곽이 출렁이는 정도 (0.00–0.60)
- Seed: 난수 번호 (0–9999). 같은 설정과 번호는 같은 결과를 만듭니다.
- Random seed: 새로운 seed를 무작위로 고릅니다.
- Download PNG: 현재 포스터를 이미지로 저장합니다.

## Run locally (optional)

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Deploy

Streamlit Community Cloud에서 이 저장소의 main 브랜치와 app.py를 선택합니다.

## Source

Prof. Jahwan Koo, Week 5 - From-Colab-to-the-Web-Guide, pp. 4–5. 수업 예제 코드를 바탕으로 seed 고정 도형, 사인파 기반의 부드러운 윤곽, 파스텔 팔레트, PNG 다운로드 기능을 추가했습니다. 코드 작성과 실행 확인에 Claude(Anthropic)의 지원을 받았습니다.
