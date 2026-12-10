# 소은이 글씨 놀이터

휴대폰 화면에서 그림을 보고 한글/영어 단어를 손가락으로 따라 쓰는 어린이용 웹게임입니다.

## 실행
- `index.html`을 브라우저에서 열면 됩니다.
- OCR은 Tesseract.js를 CDN으로 불러오며, 첫 실행 시 언어 데이터 다운로드가 필요합니다.
- 한글 OCR은 아이의 손글씨, 기기, 글씨 크기에 따라 인식률이 낮을 수 있습니다. 점수는 놀이용 참고 점수입니다.

## GitHub Pages 배포
1. 저장소의 **Settings → Pages**로 이동합니다.
2. **Deploy from a branch**를 선택합니다.
3. Branch는 `main`, 폴더는 `/(root)`로 설정하고 Save를 누릅니다.
4. 배포가 완료되면 표시되는 `https://dolmengie.github.io/soeun_study/` 주소로 접속합니다.
