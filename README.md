# dummy-data-pack

강의용 실습·스몰 프로젝트 아이디어와 그에 어울리는 현실적인 더미데이터를 한 묶음으로 기획·제작하는 [Claude Code](https://claude.com/claude-code) 스킬입니다.

## 무엇을 하는 스킬인가

자판기처럼 더미만 즉시 뽑지 않고, **인터뷰 → 기획안 보고 → 사용자 승인 → 제작**의 단계를 거칩니다. 강사가 직무 도메인을 검토할 여지를 보장하는 것이 핵심입니다.

- 기업·교육생 직무·교육 시간·실습 톤을 먼저 인터뷰
- 실습 카드 + 더미 사양 표로 기획안 보고 후 승인 대기
- 4축(분석 xlsx / 양식 hwpx·docx / RAG pdf / 운영 데이터 xlsx) 포맷으로 더미 생성
- 한글 파일명 NFC 정규화 + 노션 첨부 매핑 표까지 산출

## 설치

이 저장소를 내려받아 `dummy-data-pack` 폴더를 Claude Code 스킬 폴더에 통째로 복사합니다.

```bash
git clone https://github.com/jinbaekchae/dummy-data-pack.git
cp -R dummy-data-pack ~/.claude/skills/
```

- 전역 사용: `~/.claude/skills/dummy-data-pack/`
- 특정 프로젝트 전용: 해당 프로젝트의 `.claude/skills/dummy-data-pack/`

`git`이 없으면 GitHub 우측 상단 **Code → Download ZIP**으로 내려받아 압축을 풀고 같은 위치에 넣어도 됩니다.

설치 후 폴더 구조는 다음과 같아야 합니다.

```
.claude/skills/dummy-data-pack/
├── SKILL.md
├── evals.json
└── references/
    └── format_xlsx.py
```

## 사용법

Claude Code에서 아래 같은 표현으로 호출합니다.

> "더미데이터 만들어줘", "실습 더미", "스몰 프로젝트 기획", "dummy data pack"

호출하면 스킬이 인터뷰부터 시작합니다.

## 필요 환경

더미 파일을 실제로 생성할 때 아래 Python 라이브러리가 쓰입니다(필요한 포맷을 만들 때만 설치하면 됩니다).

| 용도 | 패키지 | 비고 |
|---|---|---|
| xlsx 서식 | `openpyxl` | `references/format_xlsx.py`가 사용 |
| hwpx 생성 | `python-hwpx==2.9.1` | PyPI의 `hwpx`(1.1.1)는 빈 패키지라 설치하면 안 됩니다 |
| pdf 생성 | `reportlab` + 한글 `.ttf` 폰트 | `.otf`는 reportlab이 거부하므로 `NanumGothic.ttf` 등 `.ttf` 사용 |

```bash
pip install openpyxl python-hwpx==2.9.1 reportlab
```

## 참고

- `evals.json`은 스킬 품질을 점검하는 자체 테스트 정의입니다. 없어도 스킬 동작에는 영향이 없습니다.
- 본문에 등장하는 기업명·직무는 모두 사용법 설명을 위한 가상의 예시입니다.

---

© Woka. All Rights Reserved.
