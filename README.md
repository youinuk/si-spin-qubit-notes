# 실리콘 양자점과 스핀 큐비트 강의 노트

실리콘 양자점의 스핀 큐비트, 밸리와 스핀–밸리 결합, 셔틀링을 공부하는 교재다. 현재 확정한 7장과 8장을 관리한다.

| 장 | 최신 원고 | 가져온 판 |
|---|---|---|
| 7 | [두 밸리와 계면 결합](chapters/07/chapter07.ko.md) | v9 |
| 8 | [무질서를 지나는 양자점](chapters/08/chapter08.ko.md) | v6 |

## 원고 수정과 PDF 만들기

평소에는 main 브랜치의 장별 Markdown을 열면 된다. 개정할 때 같은 파일에 수정하고, 커밋 메시지에 장 번호와 변경 이유를 적는다. 이전 판은 GitHub의 파일 History에서 볼 수 있다. PDF를 배포할 때에는 해당 커밋에 Git 태그를 붙이고, 필요하면 GitHub Release에 PDF를 첨부한다.

Pandoc, XeLaTeX, Noto Sans CJK KR, Latin Modern Math가 설치된 환경에서 실행한다.

~~~sh
./scripts/build-pdf.sh 07
./scripts/build-pdf.sh
~~~

인수를 생략하면 현재 장을 전부 빌드한다. PDF와 임시 파일은 build/에 생긴다. 장별 draw_figures.py와 그림 파일을 함께 관리한다. 그림을 새로 그릴 때는 NumPy, SciPy, Matplotlib를 사용한다.

영어판은 각 장에 chapterNN.en.md를 추가해 그림·기호·절 식별자를 공유할 수 있다.
