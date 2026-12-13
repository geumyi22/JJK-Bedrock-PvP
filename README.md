# JJK Bedrock PvP

> **🏁 프로젝트 종결 / PROJECT CLOSED — 2026-12-14 (KST)**
>
> 소유자의 결정으로 이 프로젝트의 개발·기능 추가·유지보수·신규 배포를 종료합니다. 기존 소스·릴리스·문서·검증 기록은 역사 자료로 보존하며, 아래 로드맵과 미완료 항목은 활성 개발 계획이 아닙니다. 새로운 작업을 예정하지 않습니다.
>
> 마지막 0.3.2 TEST 기획·검증 기록을 보존합니다. 실제 게임 소스 등록·정식 Stable·Bedrock 실기기 검증은 완료되지 않았습니다. 별도 라이선스 및 원작 권리 정책은 기존 문서를 따릅니다.
>
> Development has ended. Existing source, releases, and documentation remain available as historical records. No further releases or maintenance are planned.


**Minecraft Bedrock Edition용 주술회전 테마 PvP 팬 프로젝트**  
**Unofficial, non-commercial fan-made project — not affiliated with the original rights holders or Mojang/Microsoft.**

> **현재 상태: TEST / 개발 초기** · 기준 자료 `v0.3.2` (2026-11-14) · 정식 Stable 미출시  
> 2026-11-29: **기존 v0.3.2 원본 ZIP 확보·재검증 및 소스 등록 준비 완료. GitHub의 실제 게임 소스 등록은 아직 대기 중**입니다. [소스 가져오기](docs/IMPORT_SOURCE.md)

## 🎮 프로젝트 방향

- **Minecraft Bedrock** · 목표 인원 **2–4명** · **PC / 모바일 / 콘솔** 지원 목표 (실기기 호환성은 미검증)
- 플레이 흐름: **홈 집합 → 맵 투표 → 캐릭터 선택 → 보조 스킬 약 3개 선택 → PvP 전투**
- 원작 등장인물 선택형, 만화 완결 범위·스포일러 허용
- **고죠/스쿠나 등 강력한 캐릭터는 게임 내 코인으로 이용**하는 방향. 획득량, 가격, 영구 해금 여부 미정
- 애드온(BP/RP)과 Script API·명령어의 **혼합형 구현**

## 🧪 현재 시험 범위: `0.3.2 TEST`

| 항목 | 테스트 시안 | 검증 상태 |
| --- | --- | --- |
| 주력 | 최대 10,000 / 액션바·소비·회복 | 과거 테스트·모의 검사, 최종 멀티 검증 대기 |
| 기본 체력 | **40HP (하트 20개)** / 체력 강화 버프 없음 | 정의 파일과 모의 검사, 최신 실기기 최종 확인 대기 |
| 반전 술식 | 주력 1,000 소비 → 즉시 하트 5개(10HP) 회복 | TEST 구현 |
| 간이 영역 | 바닥 원·둘레 삼각형 / 초당 100 소비 | TEST 구현 |
| 미허갈롱 | 붉은 격자 구체 / 손에 들기 / 초당 50 소비 | TEST 구현 |
| 낙화의 정 | 몸 주변 주력·방어 섬광 / 발동 200, 성공 방어마다 10 | TEST 구현 |

**미구현:** 캐릭터, 공격 술식, 실제 공격형 영역전개, 보조 스킬 선택 UI, 맵 투표, 코인 경제, PvP 매치 흐름.

2026-11-29 원본 ZIP에서 **Node 테스트 122/122, 모델·에셋·패키지 검사 124/124**를 다시 통과했습니다. 뷰어 20/20은 11-14 기록이며 이번에 재검증하지 않았습니다. [상세 점검 결과](docs/AUDIT_2026-11-29.md). 이 결과는 **실제 Minecraft 엔진·콘솔·모바일 2–4인 검증을 의미하지 않습니다.** GitHub Actions 결과 역시 별개로 표시합니다.

## 📁 저장소 구조

```text
.github/              PR·Issue 양식 / CI 검사
docs/                 결정 기록·게임 디자인·QA·배포 지침
tools/                저장소 점검·기존 TEST 소스 가져오기
behavior_pack/        (소스 가져온 후) 서버/Script API 로직
resource_pack/        (소스 가져온 후) 모델·텍스처·파티클·사운드
models/               (소스 가져온 후) 편집 가능한 모델 원본
tests/                (소스 가져온 후) 자동 테스트
```

## 📖 문서 바로가기

| 문서 | 내용 |
| --- | --- |
| [2026-11-29 전체 점검](docs/AUDIT_2026-11-29.md) | 원본·검증·정리 범위 |
| [현재 상태](docs/PROJECT_STATUS.md) | 확정·제안·실제 검증 구분 |
| [게임 설계](docs/GAME_DESIGN.md) | 로비·투표·캐릭터·코인·대전 흐름 |
| [보조 스킬 명세](docs/SKILLS.md) | 확정 수치·도움말·불확실 항목 |
| [아키텍처](docs/ARCHITECTURE.md) | BP/RP·주력·기능 구조 |
| [개발 로드맵](docs/ROADMAP.md) | P0–P5 목표·완료 기준 |
| [QA 계획](docs/QA_PLAN.md) | 실제 베드락 검증 목록 |
| [릴리스 정책](docs/RELEASE_POLICY.md) | TEST / Pre-release / Stable 구분 |
| [소스 가져오기](docs/IMPORT_SOURCE.md) | 이전 v0.3.2 ZIP → 저장소 |
| [변경 이력](CHANGELOG.md) | 버전 및 변경 기록 |

## 🛠 개발 환경 및 가져오기

- 이전 테스트 자료의 설정 기준: `min_engine_version: 1.21.90`, `@minecraft/server: 2.0.0`.
- 이는 **현행 최신 버전 지원·전 플랫폼 호환 보장이 아닙니다.**
- 기존 `JJK_Support_Skills_0.3.2_Full.zip` 원본이 있다면 [가져오기 안내](docs/IMPORT_SOURCE.md)를 따라 **원본 파일 보존** 후 소스를 등록합니다.
- 소스가 추가되기 전 GitHub CI는 문서·구조만 검사합니다. 실제 게임 테스트를 대신하지 않습니다. 소스가 없으면 source-tests job 자체를 SKIP하며 부분 등록은 실패로 처리합니다.

**기존 월드 보존 우선:** 작동 중인 월드를 백업하고, 전체 행동 팩을 중복 활성화하지 마세요. TEST 버전은 정식 릴리스로 취급하지 않습니다.

## 🤝 기여 및 저작권

[CONTRIBUTING.md](CONTRIBUTING.md) · [SECURITY.md](SECURITY.md) · [자료·권리 정책](docs/ASSET_POLICY.md)

현재 별도 오픈소스 라이선스를 부여하지 않았습니다. 원작 IP, 공식 이미지·영상·음악은 이 프로젝트에 포함하지 않으며, **자체 제작 자료라도 재사용·재배포 권한을 자동으로 부여하지 않습니다.**
