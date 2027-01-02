# 소은이 놀이터

[놀이터 열기](https://dolmengie.github.io/soeun_study/)

취학 전 아이가 직접 고르는 15가지 놀이입니다. 토끼와 병아리 옆의 추천 버튼으로 시작하거나 원하는 그림을 누르면 됩니다. 놀이 설명에서 스피커를 누르면 기기가 읽어 줍니다. 놀이 중에는 물음표로 다시 확인합니다.

[이야기 우체국](https://dolmengie.github.io/soeun_study/story.html)에서 선물을 주고받는 친구를 찾아요. 5·6단계는 첫 그림을 고르면 그림 단서가 접혀요. 다시 보기를 눌러 언제든 펼칠 수 있어요. 자유 놀이에서는 두 친구와 선물을 골라 내 문장을 들어 봐요. [검증 기록](docs/story-review.md)

[숲속 소풍](https://dolmengie.github.io/soeun_study/animals.html)에서는 먹이와 동물을 차례로 누르거나 먹이를 끌어다 줘요. 주문이 여럿이면 **한 짝씩**으로 직접 시범을 넘겨 보세요. 10단계부터는 오른쪽부터 거꾸로, 14단계부터는 별이 적은 친구부터, 17단계부터는 별이 많은 친구부터 나눠 줍니다. [화면과 점검 기록](docs/picnic-review.md)

## 집에서 함께 놀기

- 처음에는 **천천히**로 시작합니다. 토끼에게 시간 제한 없이 인사하고, 숫자 놀이에서는 물건을 하나씩 눌러 세고 숫자를 고르거나 써 봅니다. 글씨는 예시와 나란히 비교하고 그림은 자유롭게 꾸밀 수 있습니다.
- **보호자 → 도전**을 고르면 토끼 잡기에 시간 제한이 생깁니다. 카드 수, 이동 속도와 기억할 양이 늘어나며 글씨 인식과 그림 따라 그리기 점수를 확인할 수 있습니다. 단계별 차이는 놀이마다 다릅니다.
- 오늘의 추천은 세 가지입니다. 순서와 종료 시점은 아이가 정합니다. 보호자 화면에서 함께 나눌 질문을 확인합니다. 같은 게임을 여러 번 해도 스티커는 한 종류만 모입니다.

| 누리과정 영역 | 놀이 예시 | 함께 해 볼 활동 |
| --- | --- | --- |
| 신체운동·건강 | 토끼 잡기, 양치, 응아 치우기, 운전 | 양치 동작을 함께 흉내 내요. |
| 의사소통 | 한글·영어 쓰기, 이야기 우체국 | 그림 이름을 듣고 짧은 이야기를 지어요. |
| 사회관계 | 요리하기, 동물 먹이 주기 | 재료를 번갈아 담고 친구의 입장에서 말해 봐요. |
| 예술경험 | 그림 그리기, 달빛 악단 | 좋아하는 색으로 꾸미고 그림에 이름을 붙여요. |
| 자연탐구 | 숫자 세기, 틀린 그림 찾기, 짝맞추기, 나무 심기, 규칙 기차 | 과일이 반복되는 순서를 손뼉과 발 구르기로 표현해요. |

[2019 개정 누리과정 해설서](https://i-nuri.go.kr/board/boardFile/download/26/374/26129.do#page=59)의 놀이 중심 취지를 참고했습니다. 단계와 점수는 이 게임의 규칙이며 발달 평가에 쓰지 않습니다.

## 기기와 데이터

단계별 진도와 달빛 악단의 악보 한 곡, 스티커의 마지막 획득일과 소리·음악·진동·난이도 설정은 브라우저의 로컬 저장소에만 남습니다. 브라우저 데이터를 지우면 초기화됩니다. 저장을 차단하면 페이지 이동 시 기록이 유지되지 않을 수 있습니다. 음소거해도 직접 누르는 설명 듣기, 낱글자와 그림 이름 듣기는 한 번 재생을 요청합니다. 읽어 주기는 기기와 브라우저의 음성 지원에 따라 다릅니다.

손글씨 판독을 요청하면 jsDelivr의 ONNX Runtime Web과 Hugging Face의 한국어 손글씨 모델 및 사전을 불러옵니다. 필기 이미지를 전송하지 않고 브라우저에서 처리합니다. 파일 로딩에 실패하면 글씨는 직접 비교하고 숫자는 보기에서 고를 수 있습니다. 모델의 실제 인식률은 글씨체와 기기에 따라 달라집니다.

## 실행과 검증

저장소 루트에서 아래 명령을 실행하고 브라우저로 [로컬 놀이터](http://127.0.0.1:8000/)를 엽니다. 별도 빌드 과정은 없습니다. GitHub Pages는 main 브랜치의 루트를 사용합니다.

```sh
python -m http.server 8000 --bind 127.0.0.1
```

Python Playwright와 Chromium이 설치된 환경에서 아래 명령으로 회귀 검사를 실행합니다. 별도 브라우저를 쓸 때는 CHROMIUM 환경 변수에 실행 파일 경로를 지정합니다. 검사는 임시 로컬 서버를 사용하고 외부 접속을 차단합니다.

```sh
python tools/check_garden.py
python tools/check_world.py
python tools/check_orchard.py
python tools/check_studios.py
python tools/check_clinic.py
python tools/check_life.py
python tools/check_echo.py
python tools/check_story.py
python tools/check_picnic.py
```

[첫 개편 검증 기록](docs/garden-review.md) · [놀이 장면과 음악 검증 기록](docs/world-review.md)

## 그래픽

Blender로 모델링한 캐릭터와 미니어처를 투명 WebP로 미리 렌더링했습니다. 동작 줄이기 환경에서는 정지 그림이 표시됩니다. 재생성 도구는 Blender 4.3과 libwebp_anim을 지원하는 FFmpeg를 사용합니다.

```sh
sh tools/render-garden.sh
sh tools/render-story.sh
sh tools/render-picnic.sh
python tools/story_music.py
sh tools/render-world.sh faces food scene story house grove hello portrait pattern
```

글꼴은 [Jua, SIL Open Font License 1.1](assets/garden/OFL.txt)입니다.


## 놀이 장면과 음악

시작하기를 누르면 고른 놀이의 MP3 한 곡만 재생합니다. 15개 트랙은 이 프로젝트를 위해 제작한 연주곡으로 각각 약 27~36초입니다. 안내 음성이 나올 때는 반주를 낮춥니다. 상단 음표는 음악만, 스피커는 전체 소리를 조절합니다. 진동은 지원하는 기기의 보호자 설정에서 켤 수 있습니다. 동작 줄이기에서는 진동도 쉬어 갑니다.

새 놀이는 `garden.js` 목록과 주소 함수에 등록합니다. 홈 카드와 추천, 듣기 안내, 스티커는 이 목록을 사용합니다. 독립 페이지의 예는 `pattern.html`과 `pattern.js`입니다. 놀이 이름과 같은 파일명으로 `assets/garden`에 정지 그림과 동작 그림, `assets/music`에 연주곡을 둡니다. 예전 `game.html?game=…` 북마크도 같은 놀이로 연결됩니다. 추가한 놀이의 첫 단계 완료 경로를 `tools/check_garden.py`에 작성합니다.
