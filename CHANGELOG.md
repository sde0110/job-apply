# Changelog

## 0.1.7

- 지원서 입력 요령을 둘로 나눴다. 어느 사이트에나 통하는 요령(긴 한글 입력, 페이지 안 확인창, 달력 칸, headless UI 드롭다운, 검색 레이어, 주소 팝업, 단계 이동, 짧은 로그인 유지, 불러온 값 대조)과 잡코리아 이력서는 `references/form-adapters.md`에, 지원한 회사 사이트별 메모는 사용자 데이터 폴더의 `form-adapters.md`에 둔다. 스킬은 둘 다 읽는다

## 0.1.6

- `rules.yaml`의 `hide_links: [github]`: 이력서, 자기소개서, 포트폴리오 PDF 연락처에서 그 링크를 빼고, 지원서 입력 때도 선택 링크 칸은 비워 둔다(필수 칸이면 묻는다). 포트폴리오 연락처 줄은 GitHub 가 빠지면 이메일만 남는다
- 의존성 하한: pyyaml 6.0.3, python-docx 1.2.0, lxml 6.1.3, websocket-client 1.9.2

## 0.1.5 — 비개발 직군

비개발 직군 가상 인물 3명(마케터 경력, 인사·총무 신입, 공기업 블라인드 채용)으로 초기 설정, 자기소개서, 이력서 PDF를 돌려 보고 막힌 곳을 고쳤다.

- 프로필에 `activities`(대외활동, 동아리, 학생회, 봉사, 아르바이트)와 `scholarships`를 더했다. 이력서에 '활동' 섹션과 '수상, 장학' 섹션으로 나온다. verified 가 원본·사용자·부분인 것만, `project_sections`에 이미 쓴 활동은 빼고, `exclude_activities`로 이번만 뺄 수 있다. `profile_check.py`가 날짜와 확인 수준을 검사한다
- 수상에 `project`가 없으면 이력서 줄이 "장려상 공모전 / , 카피", "장학금 /"처럼 깨지던 문제
- 블라인드 채용: resume.yaml·letter.yaml 에 `blind: true`면 이력서 학력 줄에서 학교명을 빼고, 학교명(정식 이름, 'OO대' 줄임)이나 `blind_forbid` 단어가 남으면 PDF 를 만들지 않고 멈춘다. `build_pdfs.py`는 같은 단어를 PDF 금지어에 더한다 (`scripts/blind.py`)
- 경력 `note`는 이력서에 그대로 찍힌다고 문서에 적고, 내부 메모용 `memo`를 따로 두었다. `profile_check.py`는 note 가 메모처럼 보이면("→", "확인", "?") 경고한다
- 초기 설정: GitHub 와 선호 코딩 언어는 개발 직군에만 묻는다. 질문은 두세 번(8~12개) 안에 끝내고 나머지는 미확인으로 남겨 첫 지원 때 묻는다. 템플릿에 없는 키를 새로 만들지 않는다
- `evals/personas/`: 비개발 직군 인물 평가 케이스 6개(`--tag persona`). 결과와 한계는 `docs/grading.md`

## 0.1.4 — 채점

스킬을 고쳤을 때 실제로 나아졌는지 숫자로 보려고 채점 도구를 더했다.

- 세션 채점 `score_session.py`: Claude Code 대화 기록에서 job-apply 실행을 찾아 작업·대기 시간, 초안 전 질문과 대기, 사람 개입, 지적으로 보이는 메시지, 검사 실행 여부(윤문, 글자 수, 문체, PDF, 알림창 가드, 입력 대조)를 채점한다. 알림창 직접 덮어쓰기와 `allowRiskyOnce` 호출은 따로 표시
- 결과물 채점 `score_app.py`: 지원 폴더 하나의 필수 파일, 글자 수, 문체, PDF 검사 결과(검사 뒤 바뀐 PDF 포함), 다른 회사명, 어학 금지, 남은 작업 표시, 근거 표, 윤문 기록. SKILL.md 9장에서 보고 전에 돌리고 점수를 보고에 넣는다
- `evals/`: `claude plugin eval` 케이스 4개(예제 웹 답변, 함정 공고, 모르는 필수 칸, 채점기 점검). 가상 인물 데이터를 평가 실행의 임시 HOME 에 깔아 실제 데이터에 닿지 않는다
- 채점기 점검: 정규식 채점이 좋은 예는 통과, 나쁜 예는 거르는지 테스트(`tests/test_scoring.py`)
- `build_pdfs.py`: 이번 회사명 안에 든 다른 지원 회사명('그린데이터' 지원의 '그린')을 금지어로 넣어 PDF 검사가 잘못 실패하던 문제
- 예제에 `evidence.md`, `status.md`를 더하고 `run_example.py` 끝에 결과물 채점
- SKILL.md 문체: `style` 규칙(가운뎃점, 팀 인원수, [소제목])의 뜻을 직접 적음. 평가에서 검사 스크립트를 못 돌리는 에이전트가 `bracket_heading: error`의 뜻을 몰라 [소제목]을 빠뜨렸다
- SKILL.md 작성: 배운 점이나 한계도 자료에 있는 일에서만 끌어낸다. 평가에서 "데이터가 늘면 손으로 고쳐야 했다" 같은 겪지 않은 일을 이야기 흐름을 위해 지어낸 것을 품질 판정이 잡았다
- 입력 요령: 점핏 이력서 타이틀은 쉼표 같은 특수문자를 받지 않음
- 문서: `docs/grading.md`

## 0.1.3 — 문체 규칙과 진행 순서

실제 지원 로그에서 "글 못 쓰는 사람 같다"는 지적과 질문 대기 시간이 컸던 부분을 고쳤다.

- 문체 검사 `style_check.py`: `rules.yaml`의 `style` 규칙으로 확정본과 resume·letter.yaml 을 검사한다. 가운뎃점, 팀 인원수("5인 팀", "세 명이 함께"), 웹 답변 첫 줄 [소제목], 긴 문단, 한 문장의 기술명 나열, 피할 표현. error 는 종료 코드 2, 공식 명칭은 `allow`, 목록형 칸은 `<!-- style-skip: … -->`. 지적받은 글(v1)은 오류 8개, 다시 쓴 확정본은 통과하도록 맞췄다
- `rules.yaml` `style`: 규칙과 본보기 글(`examples`), 윤문 변경률 하한(`humanize_min_change`). `profile_check.py`가 값을 검사한다
- SKILL.md: 초안 전에 본보기 글을 읽고, 윤문이 거의 안 고쳤으면(변경률 3% 미만) "완료"로 넘기지 않고 직접 다시 본 뒤 정밀 모드로 한 번 더. 검증 단계에 문체 검사. "(팀·개인, 기여도)" 문구를 "혼자 한 일인지, 팀에서 맡은 부분"으로
- 진행 순서: 시작하자마자 묻고 기다리지 않는다. 훑기 → 질문 없이 할 수 있는 일(근거, 초안, 윤문, PDF, 아는 칸) → 질문과 사람에게 맡길 일을 한 번에 → 마무리. 이미 답이 있는 것은 다시 묻지 않는다. 다시 쓰는 첨부 파일도 검사한다
- PDF: 엔진이 그리는 구분자를 가운뎃점에서 ` / `(회사 / 팀 / 기간)와 `, `(자격 나열)로. 메타 줄은 예전 ` · ` 데이터도 ` / `로 그린다. 줄 첫머리 슬래시도 경고
- 입력 요령: 나인하이어, 점핏 이력서. 문서에 남아 있던 지원 회사 예시 주소를 일반 형식으로 바꿈
- 예제(홍길동)를 새 문체 규칙에 맞게 고치고 `run_example.py`에 문체 검사를 넣음

## 0.1.2 — 실제 지원 로그에서 찾은 안전·도구 문제

실제 지원 10건의 세션 기록을 다시 보고 고쳤다.

- 알림창 가드 `browser/dialogs.js`: confirm 은 기본 취소, alert·prompt 는 띄우지 않고 기록, 같은 출처 팝업·iframe 에도 적용, 이동해도 같은 탭이면 기록 유지. 예상한 확인은 `allowOnce`로 한 번만, 제출·삭제·등록 문구는 `allowRiskyOnce`(사용자가 맡긴 경우)로만 통과. 넘기기 전 `restore()`(이미 덮어쓴 함수도 진짜 함수로 되돌림). 지금까지는 세션마다 `window.confirm`을 직접 true/false 로 덮어써서, 되돌릴 수 없는 확인이 자동으로 통과되거나 사용자가 누른 임시저장 확인이 소리 없이 취소됐다.
- `inspect.js`: [role=group] 밖의 양식도 읽는다(label[for]·aria·표 th·머리줄·fieldset legend·앞 제목). 네이티브 select, 날짜 칸, 이름별 라디오·체크박스 묶음, 같은 출처 iframe. 값 속 `|`는 `¦`로 바꾸고, 비밀번호·숨은 칸은 내보내지 않으며, "[object Object]"가 나오던 라디오 값을 고침
- `form_check.py`: 값에 `|`가 든 칸을 불일치로 잘못 판정하던 문제(예전 출력도 읽음), 확정본의 `<!-- … -->` 주석 제외
- `count.py`: SKILL.md 가 정한 `final_coverletter.md`의 `## [웹 답변]` 문항을 바로 센다(전에는 형식을 못 읽어 세션마다 따로 세는 스크립트를 만들었다). `--limit "문항=2000byte"`, `<!-- limit: … -->`, 줄바꿈 수
- 이력서: 사용자가 확인한 수상(`verified: 사용자`)이 빠지던 문제
- 입력 요령: incruit(등록 후 수정 불가, 세션 4시간, 졸업구분 alert, 코드 select, datepicker, 검색·첨부 팝업, `CheckApply()`로 저장 없이 빈 칸 찾기), Lever, Google Forms. 사람에게 넘길 일은 한 번에 모아서
- 테스트: 일반 양식·알림창 가드 회귀(`tests/test_browser_snippets.py`), 글자 수·수상

## 0.1.1 — 보안 점검

- 의존성: Pillow 를 빼고 미리보기·픽셀 비교를 PyMuPDF 로 대체(Pillow 12.x 의 알려진 취약점 42건 제거, 수정본은 Python 3.11 이상만 지원), 하한을 취약점이 고쳐진 버전으로 올림(pymupdf 1.26.7, lxml 6.1.0)
- PDF: 인쇄용 HTML 에 Content-Security-Policy(스크립트·외부 요청 차단, 글꼴·그림은 로컬 파일만), 포트폴리오 링크·그림 속성값 이스케이프, Chrome 을 매번 새 임시 프로필로 실행
- 테스트 양식: 팝업에 넣는 입력값 이스케이프
- CI: 토큰 읽기 전용, 액션을 커밋 SHA 로 고정(checkout v7.0.1, setup-python v7.1.0), `pip-audit` 단계, Dependabot(pip·GitHub Actions 주간)
- SECURITY.md(비공개 취약점 신고, 위험과 대응), README 개편(예시 그림, 흐름도, 검사 항목)

## 0.1.0 — 첫 공개 버전 (미출시)

- 개인정보 분리: 이름·경로·규칙을 엔진에서 빼고 사용자 데이터 폴더(`~/.job-apply`, `JOB_APPLY_HOME`)의 profile·rules·sources·theme·portfolio YAML 로 옮김
- 초기 설정: `/job-apply:job-apply setup` 흐름, `doctor.py`(환경 점검·가능한 모드), `profile_check.py`(형식 오류·미확인 사실), `setup_init.py`, 가상 인물 예제와 `run_example.py`
- PDF: Pretendard + HTML/CSS → Chrome 헤드리스 인쇄. 이력서·자기소개서·경력기술서·포트폴리오 렌더러, 1쪽 이력서(`layout: compact`), 영문 이력서(`lang: en`)
- PDF 자동 판정 `build_pdfs.py`·`pdf_check.py`: 쪽수, 빈 쪽, 폰트 미포함·한글 대체 폰트, 원문·HTML 누락, 여백 넘침, 글자 겹침, 고아 제목, 금지어(다른 지원 회사명 자동), 영문 문서의 한글, 이전 PDF 와 픽셀 비교
- 테마 프리셋 5종(neutral·teal·forest·burgundy·mono)과 `theme_preview.py`
- 지원서 입력: 입력 계획(`form_plan.yaml`) → 입력 → 화면 점검(`browser/inspect.js`·`hashes.js`) → 대조(`form_check.py`). Greeting·recruiter.co.kr 입력 요령
- 로컬 테스트 양식(`testbed/`)과 헤드리스 Chrome 회귀 테스트: 입력 이벤트 없는 값, 열린 목록에 먹힌 클릭, 고르지 않은 회사명, 제출하기 클릭을 잡아냄
- 라이선스: MIT, Pretendard 는 SIL OFL 1.1
