# 브레인 서바이버 신규 개발

## 프로젝트 목표
가족 팀 대항 실시간 퀴즈 쇼. 사회자와 참여자 화면을 분리하고, 참여자는 팀당 기기 1대로 입장한다. 팀원들은 한 기기에 함께 등장하며 팀 답변은 1개만 제출한다.

## 현재 구현
- `index.html`: 신규 진입 화면
- `styles.css`: 반응형 어두운 방송형 UI
- `app.js`: 방 생성/팀 구성/팀원 선택/사회자 진행/답변/정답 공개/카메라 로컬 미리보기
- 이 버전은 브라우저 localStorage 기반 UI 프로토타입이며, 동일 브라우저에서만 데이터가 보인다.

## 확정 도메인 규칙
1. Room은 host가 생성하고 고유 코드로 식별한다.
2. Team은 room에 속하며 등록된 member 목록을 가진다.
3. Team은 대표 기기(session) 하나만 가진다.
4. 한 팀의 복수 member는 동일 기기에서 함께 참여한다.
5. Answer는 team_id + game_session_id 기준 한 건만 허용한다.
6. Host만 게임 시작/종료/정답 공개/다음 단계 전환 권한을 가진다.
7. 영상은 team device -> host 방향만 허용한다. 참여자 간 영상 공유는 금지한다.

## 실서비스 아키텍처 (다음 단계)
GitHub Pages는 정적 호스팅이므로 여러 기기 간 실시간 방 목록/상태/답변 공유와 WebRTC 중계 서버를 제공하지 않는다. 실서비스에는 다음이 필요하다.
- 실시간 DB/Auth: Supabase (rooms, teams, members, sessions, game_sessions, answers)
- 실시간 상태: Supabase Realtime 또는 WebSocket
- 영상: WebRTC + SFU (예: LiveKit Cloud 또는 자체 SFU). 브라우저 P2P mesh는 팀 수가 늘면 확장성이 떨어지므로 사용하지 않는다.
- 보안: host/team 역할 검증, 팀당 단일 활성 device lease, answer upsert unique key, 정답은 reveal 전 host 전용 정책, 영상 토큰은 host/team별 권한 분리.
- HTTPS 및 카메라 권한 필수.

## 상태 머신
`WAITING -> PLAYING -> FINISHED -> REVEALED -> (PLAYING | WAITING)`
- WAITING: 참여자 대기
- PLAYING: 팀별 답변 제출 가능
- FINISHED: 답변 잠금, 팀 카메라 활성화
- REVEALED: 정답/팀 결과 공개

## 개발 순서
1. 화면 프로토타입 및 흐름 검증 (현재)
2. Supabase 프로젝트 연결 및 DB/RLS 정책
3. 여러 휴대폰 실시간 입장/상태 동기화 테스트
4. LiveKit 기반 팀 영상 송출 및 host 수신
5. 게임 콘텐츠별 답변 UI/채점 규칙
6. 모바일 세로/가로/네트워크 이탈 회복 테스트

## 미완료 / 제한
현재 UI 미리보기는 실제 다중 기기 실시간 서비스가 아니다. 카메라 미리보기는 참여 기기 로컬에만 표시되며 사회자에게 전송되지 않는다.


## Database baseline
- `supabase/schema.sql` defines rooms, teams, team member roster, game sessions, private answer keys, and one-answer-per-team constraints.
- Team reservation is performed atomically by the `claim_team` RPC so two devices cannot claim the same team simultaneously.
- Answer keys are stored separately from participant-readable game session metadata.
- This SQL has been authored but not applied to a Supabase project or integration-tested yet.
