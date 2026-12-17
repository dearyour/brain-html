# Brain HTML

**자료를 넣으면 브라우저에서 바로 탐색할 수 있는 그래프를 HTML 한 파일로 만듭니다.** Claude Code와 Codex에서 스킬로 쓰거나, Python으로 직접 생성할 수 있습니다.

[English](README.en.md) · [다섯 가지 화면 미리보기](skills/brain-html/references/previews.md) · [체험용 HTML](skills/brain-html/assets/examples/style-gallery.html) (파일을 내려받아 브라우저에서 여세요)

| 브레인 | 닥터 | 퍼널 |
|---|---|---|
| ![브레인 동심원 지식망](skills/brain-html/assets/previews/brain.jpg) | ![닥터 진단 레이더](skills/brain-html/assets/previews/doctor.jpg) | ![퍼널의 단계별 고객 여정](skills/brain-html/assets/previews/funnel.jpg) |

| 애드파일럿 | 페르소나 |
|---|---|
| ![도시별 광고 성과를 보여주는 지구본](skills/brain-html/assets/previews/adpilot.jpg) | ![역할별 조직도와 지식망](skills/brain-html/assets/previews/personas.jpg) |

## 어떤 그래프를 쓸까요?

| 모드 | 살펴볼 내용 | 사용 예 |
|---|---|---|
| **브레인** (`brain`) | 노드를 선택해 연결된 사람과 업무를 따라갑니다. | 지식 지도, 기능 간 의존 관계 |
| **닥터** (`doctor`) | 레이더 차트에서 지표를 바꿔 가며 항목별 상태를 비교합니다. | 팀 역량, 운영 지표 점검 |
| **퍼널** (`funnel`) | 고객이 어디에서 들어와 어느 단계까지 이동했는지 살펴봅니다. | 고객 여정, 전환율 분석 |
| **애드파일럿** (`adpilot`) | 지구본을 돌려 도시별 분포와 캠페인 성과를 확인합니다. | 지역별 광고 성과, 도달 범위 |
| **페르소나** (`personas`) | 역할을 전환하며 조직도와 지식망을 비교합니다. | 팀 구성, 사용자 유형 |

브레인의 방사형·신경망 보기에서 목록을 열고 이름이나 소속을 검색하세요. 여러 단어를 띄어 쓰면 모두 포함된 항목만 남습니다. 유형을 선택해 결과를 좁히고, 검색창에서 `Enter`로 첫 결과를 열거나 `Esc`로 검색어를 지울 수 있습니다. 작은 화면에서는 그래프 아래에 목록이 표시됩니다.

스킬에 모드를 지정하지 않으면 질문에 맞춰 보기를 선택합니다. 필요한 경우에만 보조 그래프를 추가하고, 지리 정보가 없으면 도시를 임의로 만들지 않습니다.

## 설치

아래 명령으로 Claude Code와 Codex에 함께 설치한 뒤 새 세션을 시작하세요.

```sh
npx skills add dearyour/brain-html --skill brain-html --agent claude-code codex --global --copy --yes
```

[Skills CLI](https://github.com/vercel-labs/skills)가 Claude Code용 스킬을 `~/.claude/skills/brain-html`에, Codex용 스킬을 `~/.agents/skills/brain-html`에 설치합니다. 한 곳에만 설치하려면 `--agent` 뒤에 해당 이름만 남기세요.

이제 다음과 같이 요청해 보세요.

> $brain-html 우리 서비스의 기능별 담당자와 기능 간 의존 관계를 탐색할 수 있는 그래프를 만들어 줘.

<details>
<summary>수동 설치 방법</summary>

Codex에서는 아래 명령을 실행하세요. 설치 프로그램은 기존 폴더를 덮어쓰지 않으며, 복사한 파일의 SHA-256 해시를 원본과 대조합니다.

```sh
git clone https://github.com/dearyour/brain-html.git
python3 brain-html/skills/brain-html/scripts/install.py
```

Claude Code에서는 저장소의 `skills/brain-html` 폴더를 `~/.claude/skills/`에 복사하세요.

</details>

## Python으로 직접 만들기

저장소를 내려받은 뒤 최상위 폴더에서 다음 명령을 실행하면 다섯 가지 화면이 들어 있는 예제 파일이 생성됩니다. Python 3 표준 라이브러리만 사용합니다.

```sh
cd skills/brain-html
python3 scripts/render.py --showcase --output out/styles.html
```

자신의 자료를 쓰려면 [모드별 데이터 형식](skills/brain-html/references/data-contract.md)에 맞춰 `content.json`을 준비한 뒤 같은 폴더에서 실행하세요.

```sh
python3 scripts/render.py --mode brain --data content.json --output out/index.html
python3 scripts/render.py --mode brain --sections doctor --data content.json --output out/overview.html
```

- `--data`를 생략하면 화면에 **샘플 데이터**라고 표시합니다. 데이터를 지정하면 기본적으로 샘플을 섞지 않습니다.
- `--title`로 제목을 지정하고 `--theme`으로 테마를 선택합니다. 테마 값은 `mono`, `dark`, `midnight`, `ember`, `mono-light`입니다.
- 같은 이름의 파일이 있으면 덮어쓰지 않습니다. 다른 출력 경로를 지정하세요.

## 수정과 검증

React 18, d3-force, Tailwind 3 기반의 원본 코드는 [런타임 폴더](skills/brain-html/assets/runtime/)에 있습니다. 작업용 사본에서 소스를 수정한 뒤 `scripts/build.mjs`로 다시 빌드하세요. [빌드 방법](skills/brain-html/references/reuse.md)과 [트리 화면 맞춤 테스트](skills/brain-html/references/tree-framing.md)에서 자세한 절차를 확인할 수 있습니다.

`python3 scripts/verify.py`를 실행하면 다섯 모드의 HTML 생성, 입력 데이터 분리, 스크립트 이스케이프, 덮어쓰기 방지, 설치 파일 무결성을 점검합니다.

## 접근성과 오프라인 사용

- 기기의 동작 줄이기 설정(`prefers-reduced-motion`)을 따릅니다.
- 이름이 표시된 버튼과 목록에서도 그래프 노드를 탐색할 수 있습니다. 지구본 아래에는 지역별 수치가 텍스트로 제공됩니다.
- 생성한 HTML은 네트워크 연결 없이 열 수 있습니다. 에이전트 실행, 광고 집행, 문서 저장, 실시간 데이터 조회는 포함하지 않습니다.
