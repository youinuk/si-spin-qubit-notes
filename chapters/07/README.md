# 7장 편집 원본

본문은 `chapter07.ko.md`에 있다. UTF-8 텍스트로 저장하며, 문장 속 기호는 한 쌍의 달러 기호, 줄을 바꾼 수식은 두 쌍의 달러 기호로 작성한다. `chapter.tex`는 A4 PDF 조판 양식이다.

## PDF 만들기

Pandoc, XeLaTeX가 포함된 TeX Live 또는 MiKTeX, Noto Sans CJK KR, Latin Modern Math가 필요하다. 이 폴더에서 다음 명령을 실행한다.

```sh
pandoc chapter07.ko.md --standalone --template=chapter.tex --pdf-engine=xelatex -o Chapter07_Valley_KO.pdf
```

그림 PNG는 `figures/`에 있다. 원도를 수정하려면 NumPy와 Matplotlib가 설치된 환경에서 `python draw_figures.py`를 실행한다.

## 영어판 편집

한국어 본문을 복사해 `chapter07.en.md`를 만든다. 상단의 `title`, `lang`, `footer`와 본문·캡션을 번역한다. 절과 그림의 식별자, 그림 파일, 수식 기호와 DOI를 공유한다. 그림 안에는 영문 또는 기호를 사용했다.

| 한국어 | English |
|---|---|
| 밸리 준위 간격 | valley splitting |
| 밸리 간 결합 | intervalley coupling |
| 고정 bare-valley 기저 | fixed bare-valley basis |
| 순간 고유기저 | instantaneous eigenbasis |
| 포락선 함수 | envelope function |
| 주기적 Bloch 인자 | cell-periodic Bloch factor |
| 공통 에너지 | common energy offset |

## 포함된 그림 (`figures/`)

- `valley-selection.png`: 그림 7.1 (벌크 Si 6밸리 → 2밸리 선택 → 계면 결합 분열)
- `wavefunction-scales.png`: 그림 7.2 (포락선·평면파·주기적 Bloch 인자의 세 길이 척도)
- `two-terraces.png`: 그림 7.3 (원자층 계단과 위치별 $E_{\mathrm{VS}}$, 이상적 $180^\circ$ 대 실제 Si $153^\circ$)
- `two-bases-comparison.png`: 그림 7.4 (고정 bare-valley 기저 vs 순간 고유기저 비교)
- `complex-phase.png`: 그림 7.5 (복소평면 위 같은 크기, 다른 위상의 결합)
