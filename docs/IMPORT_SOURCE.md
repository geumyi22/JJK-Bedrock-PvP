# 0.3.2 TEST 소스 안전하게 가져오기

[2026-11-29 전체 점검 결과](AUDIT_2026-11-29.md)에서 검증한 기존 전체 ZIP 원본만 사용하는 절차입니다. 원격 저장소는 실제 소스가 등록되기 전까지 문서/도구 단계입니다.

## 준비
Python 3.11 이상, Node.js 22, GitHub 인증된 Git 또는 GitHub Desktop. 이전 대화에서 받은 JJK_Support_Skills_0.3.2_Full.zip을 안전하게 보관합니다. 실행 중인 Minecraft 월드와 저장소를 분리합니다.

```bash
git clone https://github.com/geumyi22/JJK-Bedrock-PvP.git
cd JJK-Bedrock-PvP
git switch -c import/v0.3.2-test
python tools/import_snapshot.py "/path/to/JJK_Support_Skills_0.3.2_Full.zip"
python tools/import_snapshot.py "/path/to/JJK_Support_Skills_0.3.2_Full.zip" --apply
python tools/check_repo.py
npm test
python tools/package_addon.py
git status
```

첫 실행은 DRY RUN이며, SHA-256/CRC/경로/충돌을 점검하고 쓰지 않습니다. 두 번째 실행은 정확히 104개의 선별 파일만 가져옵니다. 동일 파일은 건너뛰며 다른 내용이나 심볼릭 링크는 거부합니다. 기존 파일을 덮어쓰는 옵션은 없습니다. 이후 git diff/status를 확인하고 브랜치에 커밋·푸시하여 PR에서 검토합니다. GitHub Desktop으로 같은 브랜치에서 커밋/Publish해도 됩니다.

## 정리된 구조
- behavior_pack/ 및 resource_pack/: 각 35개, 모든 실행 소스·아이콘·텍스처·오디오·게임 geometry 보존.
- models/: 세 편집용 bbmodel, PNG, construction.json. 실행 geometry는 RP에 있으므로 중복 export는 원본 ZIP에 보존.
- tests/: 원본 Node 자동 테스트 4개. npm test에 외부 npm 의존성 설치 필요 없음.
- package.json 및 요구사항 파일 2개.
- docs/archive/v0.3.2/: 원본 README, QA/출처/로그/해시/제작 도구(역사 보존).
- tools/package_addon.py: 현재 BP/RP를 dist에 TEST mcaddon으로 묶음. 기존 파일 덮어쓰기 및 월드 변경 없음.

## 제외와 안전
월드 세이브·DB, 원래 배포파일, 백업, 중복 resource_patch, GLB/OBJ/viewer_mesh/중복 geo export, 브라우저 뷰어/미리보기 PNG는 Git 원본 소스 등록 대상에서 제외됩니다. 원본 ZIP 자체는 삭제하지 않습니다.

원본 전체 재생성 도구와 tests/assets_check.py는 원본 ZIP을 별도 작업 폴더에 풀어서만 사용하세요. 특히 이전 package_release.py는 해당 폴더의 world 등을 삭제하고 새로 만드는 스크립트입니다. 실제 설치 월드나 저장소 루트에서 실행하지 마세요. 새 CI는 소스가 없으면 source-tests를 SKIP하고 부분 등록이면 구조 검사 실패를 표시합니다. 124개 전체 원본 검사 및 게임 런타임은 새 CI와 별개입니다.

소스 등록 PR과 실제 CI 성공이 확인된 이후에만 README 및 P0 #2 상태를 갱신합니다. TEST를 Stable로 배포하지 않습니다.
