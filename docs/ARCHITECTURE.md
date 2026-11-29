# 시스템 구조

**대상:** Minecraft Bedrock Edition 행동 팩(`BP`) + 리소스 팩(`RP`) + Script API + 보조 명령어.

## 기존 0.3.2 자료의 주요 디렉터리
- `behavior_pack/scripts/core.js`: 주력 모델/설정.
- `behavior_pack/scripts/runtime.js`: 게임 이벤트·액션바·기본 상태.
- `behavior_pack/scripts/support_core.js`: 네 보조 스킬 로직/소모량.
- `behavior_pack/scripts/support_runtime.js`: 플레이어별 상태·아이템·입력 처리.
- `behavior_pack/scripts/domain_api.js`: **시험용** 필중 분류 인터페이스 (실제 영역 공격 시스템은 없음).
- `behavior_pack/entities/player.json`: **기본 최대 체력 40HP**, 버프 방식 아님.
- `resource_pack/models/entity/*`, `animations/*`, `particles/*`, `sounds/*`, `textures/*`: 연출/모델/사운드/아이콘.
- `models/simple`, `models/hwb`, `models/fbe`: Blockbench 편집용 자산과 파생 모델.
- `tests/*.test.mjs`: Node.js 순수/모의 API 테스트.
- `tools/import_snapshot.py`, `tools/package_addon.py`: 안전한 소스 등록과 TEST 애드온 패키징.
- `docs/archive/v0.3.2/`: 이전 전체 원본의 제작/뷰어/월드 생성 도구 및 QA 기록. 역사 보존용이며 원본 전체 ZIP을 별도 풀어 재실행.

### 책임 분리
- 게임 진실 값: 서버 측 에너지/쿨타임/능력 상태.
- 표현: RP, 엔티티, 파티클, 사운드; 실제 보호/피해 판정의 원천이 아님.
- 관찰 및 테스트: 명령어와 자동 테스트; 플레이어 데이터 보호.
- 추후 캐릭터/맵/코인 모듈은 기존 지원 스킬 코어에 무조건 결합하지 않고 별도 기능으로 분리.

## 호환/안전
- 원본 기준 `min_engine_version: 1.21.90`, `@minecraft/server: 2.0.0`. 실제 설치본 버전 검증 필요.
- `minecraft:player` 재정의는 다른 행동 팩과 충돌 가능. 월드 백업·팩 순서·스폰/사망/재접속 확인 필수.
- 최신 작업물을 `world/db`에 그대로 덮어쓰지 않음. 테스트 월드는 별도 배포.
- GitHub Actions는 Minecraft 엔진을 실행하지 않으므로 '플레이 테스트 성공'으로 간주하지 않음.
