# Project Skill Architect

소프트웨어·게임·웹·CLI·자동화 코드 저장소에 맞춘 **이식 가능하고 검증 가능한 프로젝트 전용 에이전트 스킬**을 설계·스캐폴딩·유지보수하기 위한 메타 스킬입니다.

[Agent Skills 오픈 스탠다드](https://agentskills.io/specification)를 따르며, 컨텍스트 압축 방어(슬림 부트 + 온디맨드 라우팅), Tier 1~3 단계적 확장, Hard Stop Gate, 테스트 비대화 방지, 실패 아카이브(`lessons-learned.md`) 규칙을 기본 내장하고 있습니다.

## 설치 방법

### 1. 글로벌 설치 (권장 — `npx skills`)

```bash
npx skills add <YOUR_GITHUB_USERNAME>/project-skill-architect -g
```

### 2. 수동 설치

저장소를 에이전트 공통 글로벌 스킬 폴더에 클론하면 Antigravity, Cursor, Codex, Gemini CLI 등에서 바로 인식됩니다.

```bash
git clone https://github.com/<YOUR_GITHUB_USERNAME>/project-skill-architect.git ~/.agents/skills/project-skill-architect
```

## 빠른 명령어 (Quick Commands)

스킬을 호출한 뒤 아래 명령어나 자연어로 바로 요청할 수 있습니다. (인자 없이 스킬만 호출하거나 `"도움말"`을 입력하면 사용 가능한 명령어 목록이 표시됩니다.)

| 명령어 | 설명 |
| :--- | :--- |
| **스킬 스캐폴딩 (`Scaffold Skill`)** | 현재 코드베이스를 분석해 Tier 1~3 프로젝트 스킬 생성 |
| **스킬 감사 (`Audit Skill`)** | 4대 검증 감사 실행 (크기 상한, 이식성, 티어 비례성, 검증 가능성) |
| **지침 추가 / 레슨 저장 (`Add Dev Rule` / `Log Lesson`)** | 합의된 개발 규칙이나 반복 실패 원인을 레퍼런스에 기록 |
| **티어 업그레이드 (`Upgrade Tier`)** | `8KB`를 초과한 Tier 1 `SKILL.md`를 모듈형 `references/` 구조로 분리 |
| **템플릿 동기화 (`Sync Template`)** | 하위 프로젝트 스킬의 `template_version`을 `CHANGELOG.md`와 비교해 최신 변경분만 안전 병합 |

## 트리거 범위

- **호출 대상:** 실행 가능한 빌드·테스트 명령어가 있는 소프트웨어·게임·웹·CLI 코드 저장소 전용 스킬을 세팅하거나 리팩토링할 때
- **제외 대상:** 브레인스토밍 아이디어 스킬 저장, 범용 개인 스킬, 비코드베이스 업무 자동화에서는 호출되지 않도록 부정 트리거가 설정되어 있습니다.

## 디렉토리 구조

```text
project-skill-architect/
├── SKILL.md                           # 핵심 부트·게이트·라우팅·Quick Commands (<= 10KB)
├── references/
│   ├── tier-templates.md              # Tier 1 / 2 / 3 레이아웃 및 스켈레톤
│   ├── gate-and-qa-patterns.md        # 도메인별 승인 게이트, 테스트 사전 승인, 경로 검증, SSOT
│   └── skill-maintenance.md           # 2단계 부트, TODO 큐, 계약 동기화, 스레드 교체, 실패 아카이브
├── CHANGELOG.md                       # 버전별 템플릿 변경 이력 (Sync Template 기준)
├── README.md                          # 사용자 가이드 (한국어)
├── LICENSE                            # MIT License
├── .gitignore
└── .gitattributes
```

## 핵심 설계 원칙

- **슬림 부트 & 크기 제한:** `SKILL.md <= 10KB`(500줄 미만), 개별 `references/*.md <= 15KB`
- **표준 1단계 참조 구조:** `SKILL.md` 기준 1단계 깊이의 `scripts/`, `references/`, `assets/` 유지
- **자동 영문 스킬 작성:** 토큰 효율과 컨텍스트 압축 방어를 위해 생성되는 `SKILL.md` 및 `references/*.md`는 간결한 영문으로 작성(채팅 소통은 사용자 언어 유지)
- **제3자 친화적 발견성:** 생성되는 모든 프로젝트 스킬에 `Quick Commands`와 맥락형 1줄 액션 제안(`레슨 저장`, `지침 추가`) 기본 포함
- **이식성 100%:** 개인 절대 경로 및 시크릿 하드코딩 금지

## 하위 프로젝트 스킬 업데이트 방법

이 템플릿으로 생성된 모든 프로젝트 스킬의 `SKILL.md` 프론트매터에는 `metadata.template_version`이 기록됩니다.

1. 글로벌 폴더에서 `git pull` 또는 `npx skills update`로 최신 템플릿을 받습니다.
2. 대상 프로젝트에서 `@project-skill-architect`를 호출해 **"최신 템플릿으로 동기화해 줘 (`Sync Template`)"**라고 요청하면, `CHANGELOG.md`의 변경분만 최소 diff로 병합하고 프로젝트 고유 규칙과 `lessons-learned.md`는 그대로 보존합니다.

## 라이선스

[MIT License](LICENSE)
