# 기존 0.3.2 TEST 소스 가져오기

현재 GitHub에는 프로젝트 문서와 자동 검증 구조부터 구성되어 있습니다. **기존 0.3.2 ZIP의 게임 소스 자체는 이 작업에서 자동 업로드되지 않습니다.** 이전 대화에서 받은 `JJK_Support_Skills_0.3.2_Full.zip` 원본을 사용하면 안전하게 가져올 수 있습니다.

## 준비
- Python 3.11 이상 및 Node.js(기존 테스트 기준).
- 이 저장소를 PC에 `git clone`.
- 이전 대화에서 받은 **원본 ZIP**을 별도 안전한 폴더에 보관.
- 지금까지 실제 플레이한 월드가 있다면 **마인크래프트에서 월드 복사/백업**부터 수행.

## 가져오기
```bash
python tools/import_snapshot.py "/path/to/JJK_Support_Skills_0.3.2_Full.zip"
# 출력 목록과 충돌을 확인한 다음:
python tools/import_snapshot.py "/path/to/JJK_Support_Skills_0.3.2_Full.zip" --apply
python tools/check_repo.py
npm test
git status
```

기본 동작은 **DRY RUN**입니다. `--apply`가 없으면 어떤 파일도 쓰지 않으며, 기존 파일은 덮어쓰지 않습니다. 이미 동일한 파일이 있다면 건너뛰고, 다른 내용의 충돌이 있으면 오류를 반환합니다. **--force 같은 자동 덮어쓰기 옵션을 제공하지 않습니다.** 병합은 백업과 검토 후 수동 수행하세요.

## 가져오기 대상
- `behavior_pack/`, `resource_pack/` 게임용 파일
- `models/{simple,hwb,fbe}` 편집용 `.bbmodel`·구성·게임용 원본; 중복 파생 `.glb/.obj/viewer_mesh.json`은 제외
- `tests/` 자동 테스트
- `tools/` 기존 파생 자료 생성 도구(저장소 관리 도구를 덮지 않음)
- `package.json`, `requirements-*.txt`
- 이전 `README_KO.md` 및 QA·출처 문서는 `docs/archive/`로 옮겨 원형 보존

**제외**: `world/db` 및 게임 월드 세이브, `*.mcworld`·`*.mcaddon`·`*.mcpack` 아카이브, 자동 출력/로그, 영상·브라우저 뷰어 산출물. 배포 파일은 검증 완료 후 GitHub Releases 첨부물로 분리합니다.

## 주의
- GitHub Actions는 원본을 가져온 뒤에야 `npm test`를 실행합니다. 일부 모델/에셋 검사 스크립트는 `world/`·배포 아카이브/여러 Python 패키지에 의존하므로 **이 깃허브 CI에서 완료로 보증하지 않습니다**.
- 가져온 뒤 `docs/PROJECT_STATUS.md`의 저장소 내 소스 상태를 실제 결과에 맞춰 수정하세요.
- `git push`는 사용자가 변경 파일을 검토한 뒤 시행합니다. 무작정 빈 TEST 월드 DB를 기존 게임 월드에 덮어쓰지 않습니다.
