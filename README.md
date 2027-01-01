# Project Skill Architect

소프트웨어·게임·웹·CLI·데이터 저장소에 맞춘 **컴팩트하고 검증 가능한 프로젝트 전용 에이전트 스킬**을 설계·스캐폴딩·유지보수하기 위한 메타 스킬입니다.

범용 코딩 상식의 중복 서술이나 불필요한 관료적 절차(테스트 생성 금지, 줄 수 상한 감시, `.skill-dev.json` 편집 잠금 등)를 배제하고, **도메인 고유 불변식·실제 위험 게이트·실행 가능한 CLI 검증 계약**만 남기도록 설계되어 있습니다.

## 설치 방법

### 1. 글로벌 설치 (`npx skills`)

```bash
npx skills add SeongYil/project-skill-architect -g
```

### 2. 수동 설치

```bash
git clone https://github.com/SeongYil/project-skill-architect.git ~/.agents/skills/project-skill-architect
```

## 빠른 명령어 (Quick Commands)

| 명령어 | 설명 |
| :--- | :--- |
| **스킬 스캐폴딩 (`Scaffold Skill`)** | `python scripts/init_skill.py --name <이름> --tier <1\|2> --out <경로>`로 뼈대 즉시 생성 후 내용 채우기 |
| **스킬 감사 (`Audit Skill`)** | `python scripts/audit_skill.py <skill-dir>` 실행 및 4대 검증 감사 확인 |
| **지침 추가 / 레슨 저장 (`Add Rule` / `Log Lesson`)** | 도메인 불변식이나 비직관적 회귀 원인을 레퍼런스에 기록 |
| **모듈 분리 (`Split to Tier 2`)** | `8KB`(350줄)를 초과한 `SKILL.md`를 `references/playbook-*.md` 구조로 분리 |

## 디렉토리 구조

```text
project-skill-architect/
├── SKILL.md                           # 핵심 원칙·게이트·라우팅·4단계 실행 루프 (<= 10KB)
├── scripts/
│   ├── init_skill.py                  # 결정적 Tier 1/2 스캐폴더 (생성 후 자동 검증)
│   └── audit_skill.py                 # 결정적 CLI 검증 하네스 (표준 라이브러리 전용, exit 0/1)
├── references/
│   ├── tier-templates.md              # Tier 1 (단일) / Tier 2 (모듈형) 레이아웃 및 스켈레톤
│   └── qa-and-maintenance.md          # 도메인 게이트, 자율 회귀 테스트, CLI/SSOT 검증, 핸드오프
├── .github/workflows/ci.yml           # push/PR 자동 검증 CI
├── README.md                          # 사용자 가이드 (한국어)
├── LICENSE                            # MIT License
├── .gitignore
└── .gitattributes
```

## 핵심 설계 원칙

- **슬림 부트 & 도메인 집중:** `SKILL.md <= 10KB`(500줄 미만), 개별 `references/*.md <= 15KB`. 범용 코딩 규칙 중복을 빼고 레포 고유 아키텍처·함정·검증 명령만 기술합니다.
- **2단계 티어 비례성:** 소규모 도구는 `Tier 1`(`SKILL.md` 단독), 다중 모듈·풀스택·게임 프로젝트는 `Tier 2`(`SKILL.md` + `references/`)만 사용합니다.
- **자율적 핵심 회귀 테스트:** 기능 추가·계약 변경·버그 수정 시 필요한 영구 회귀 테스트를 자율적으로 작성·갱신하며, 인위적인 테스트 생성 금지나 줄 수 제한을 두지 않습니다.
- **토큰 효율 영문 + 도메인 고유어 보존:** 스킬 본문은 간결한 영문을 기본으로 작성하되, 도메인 고유명사와 프롬프트/언어 계약은 원어 그대로 보존합니다.
- **이식성 & Git 안전성:** 개인 절대 경로 및 시크릿 하드코딩 `0건`, 자동 커밋/푸시 금지(`No Auto-Commit`).

## 라이선스

[MIT License](LICENSE)
