# L1mind — L1 사고·실행 체계

[简体中文（主）](README.md) · [English](README.en.md) · [日本語](README.ja.md) · **한국어** · [Español](README.es.md)

**오프라인 단일 파일 웹 앱 + AI 에이전트 Skill. "생각을 정리하는 일"을 검증 가능한 10단계 프로세스로 쪼개고, 1547개의 사고 도구를 내장했습니다.**

> 먼저 티어 결정 → 정의 → 흐름 선택 → 도구 배치(주 1 · 예비 1 · 검증 1) → 발산 → 수렴 게이트 → 실행 → 오류 게이트 → 3층 출력.  
> 분석을 최대한 하고 도구를 다 쓰는 것이 아니라, **경계가 있는 사고 보조**를 지향합니다.

[![GitHub Pages](https://img.shields.io/badge/%E5%9C%A8%E7%BA%BF%E4%BD%93%E9%AA%8C-GitHub%20Pages-1f5fa8)](https://gooooddayy.github.io/L1mind/)
[![Release](https://img.shields.io/badge/release-v1.0.0-b0432c)](https://github.com/gooooddayy/L1mind/releases)

**AI Skill 다운로드**: [`dist/l1mind-skill-v1.0.0.zip`](dist/l1mind-skill-v1.0.0.zip)

---

## 목차

- [무엇을 해결하나](#무엇을-해결하나)
- [빠른 시작](#빠른-시작)
- [10단계 프로세스](#10단계-프로세스)
- [9개 티어 V1–V9](#9개-티어-v1v9)
- [1547개 도구 매트릭스](#1547개-도구-매트릭스)
- [도구 배치 — 주 1 · 예비 1 · 검증 1](#도구-배치--주-1--예비-1--검증-1)
- [직무 경험 지도](#직무-경험-지도)
- [AI Skill](#ai-skill)
- [14페이지 컨트롤 센터](#14페이지-컨트롤-센터)
- [버전 기록](#버전-기록)
- [키워드](#키워드)
- [저장소 구조](#저장소-구조)
- [라이선스](#라이선스)
- [English](#english)

---

## 무엇을 해결하나

| 흔한 실패 | L1mind의 방식 |
|---|---|
| 문제 정의 전에 해법부터 튀어나온다 | **0단계 티어 결정 + 01 정의 7칸**(사실 / 가정 / 확인 필요 분리). 먼저 판돈·가역성·전멸 노출을 본다 |
| 도구는 많은데 늘 잘못 쓰거나 하나에만 의존한다 | 매트릭스를 "용도 열 × 층"으로 가로질러 조회하고 **주 1 · 예비 1 · 검증 1 보완 제형**. 예비는 전제가 깨졌을 때의 대체, 비동원 검증은 자기확신을 막는다 |
| 충분히 생각하기 전에 결론을 낸다 | **04A 발산은 상한 없음·채점 금지 → 수렴 게이트 C → 04B 수렴 실행** |
| 일찍 멈추거나 강등하면서 이유를 쓰지 않는다 | **중단 증명문** 필수: "이제 X를 해도 Y는 바뀌지 않는다. 왜냐하면 Z" |
| 보고서만 길어지고 아무도 안 읽는다 | 06에서 **L1 결정문 / L2 근거와 반대 의견 / L3 기록**의 3층 출력 강제. 용량 초과는 하위 층으로 |
| AI가 "맞는 말만 하는" 답을 준다 | Skill에 규칙을 고정: 먼저 티어, 전체를 훑은 뒤 배치, 모든 단계에 문서 산출물, 도구는 중간물만, 결정문은 사람이 쓴다 |

## 빠른 시작

**AI Skill 설치(WorkBuddy / Agent Skills 호환 도구)**

```bash
# 1) 다운로드 후 압축 해제
 #    dist/l1mind-skill-v1.0.0.zip  → l1mind/ 폴더가 풀립니다
# 2) 스킬 디렉터리에 배치(Windows)
#    C:\Users\<사용자명>\.workbuddy\skills\l1mind\
#    구성: SKILL.md, scripts\lookup.py, assets\思考执行体系·单文件总控.html (LICENSE·LICENSE-CONTENT 포함)
# 3) WorkBuddy 재시작 → 스킬 목록에 "L1思考执行体系（l1mind）" 표시
# 4) 검증(선택)
python scripts/lookup.py stats
```

설치 후에는 「帮我按 L1 的流程分析一下该不该换工作」(L1 프로세스로 이직해야 할지 분석해 줘)처럼 물으면 됩니다.

## 10단계 프로세스

```
0 티어 결정 → 01 정의 → 01.5 위임 확인 → 02 흐름 선택 → 03 도구 배치
        → 04A 발산 → 수렴 게이트 C → 04B 수렴 실행 → 05 오류 게이트(3상태) → 06 출력
```

| 단계 | 내용 | 산출물 / 통과 조건 |
|---|---|---|
| **0 티어 결정** | 판돈·가역성·전멸 노출·주 최적화를 판단해 V1–V9 중 하나 선택 | 티어. 결정에 제한 시간 없음(V4만 가역적 지혈 선행 가능) |
| **01 정의** | 7칸 문제 카드: 상황 / 목표 격차 / 문제 유형 / 제약 / 가역성과 비용 / 산출물 / 수용과 정보 공백 | 문제 카드 |
| **01.5 위임 확인** | F01–F12: 누구를 위한 일인가, 반목표, 우선순위, 하드 경계, 출력 계약, 판정 참조 | F07 / F03 / F04 확정 |
| **02 흐름 선택** | 3개 인터페이스 물: 주 최적화 목표 / 타임박스 / 도구 예산, 단계 연결표 | 흐름 카드 |
| **03 도구 배치** | 후보 풀 전체 훑기 → 주 용도 열 고정 → 행을 가로질러 주 1·예비 1·검증 1 → 배치 카드 3칸 → 인터페이스·예산 검증 | 도구 표(단계당 최대 3개, 04B만) |
| **04A 발산** | 선택지 풀과 평가 기준을 펼친다. 도구 수 상한 없음, 채점 금지 | 선택지 풀 |
| **수렴 게이트 C** | 발산이 충분한지 판정. 부족하면 계속 발산 | 통과해야 04B 진입 |
| **04B 수렴 실행** | 도구 표를 한 줄씩 실행하고 매 단계 중간물을 남긴다 | 중간물 |
| **05 오류 게이트** | 3상태 분류: 진짜 오류 → 최소 재작업 / 미완료 → 보충 / 수용 가능 → 주석 후 통과 | 통과 주석 |
| **06 출력** | L1 결론 / L2 근거 / L3 기록, 경로 재생, 수용 4체크 | 3층 출력 |

**세 가지 하드 룰**: 도구 예산은 04B만 제약한다(주 1·예비 1·검증 1, 최대 3개). 충돌 중재 순서는 "하드 하한 ＞ 주 최적화 ＞ 속도". 전멸 리스크는 거부권을 가진다(베팅 동작만 멈추고, 이미 한 분석은 무효화하지 않는다).

## 9개 티어 V1–V9

| 티어 | 이름 | 주 최적화 | 쓰는 상황 |
|---|---|---|---|
| V1 | 경량 셀프 진단 | 속도와 저비용 | 일상의 가역적 소결정, 3–10분 |
| V2 | 완전판 · 6단 폐쇄 루프 | 정확성과 납품 가능성 | 산출물이 있는 프로젝트 / 제안 / 연구(기본) |
| V3 | 성능판 · 레드팀 전 경로 | 견고함과 하방 보호 | 비가역·큰돈·전멸 가능 |
| V4 | 긴급 지혈판 | 생존과 손절 속도 | 위기가 진행 중. 먼저 가역적 지혈 |
| V5 | 탐색판 · 더블 다이아몬드 | 학습 속도와 선택권 | 방향 불명, 새로운 것이 필요 |
| V6 | 합의 협업판 | 합의와 실행 가능성 | 다자·이견·착지 필요 |
| V7 | 컴플라이언스 감사판 | 설명 가능·추적 가능·입증 가능 | 강한 규제, 책임 추궁 가능 |
| V8 | 표준 작업판 | 처리량·비용·일관성 | 고빈도 반복, 일관성 필요 |
| V9 | 회고 보정판 | 학습과 보정 | 사후 회고, 판단 보정 |

## 1547개 도구 매트릭스

**행은 추상도와 비용의 눈금, 열이 기능(용도), 영역은 출신 인덱스일 뿐입니다.**

| 층 | 이름 | 답하는 질문 | 항목 수 |
|---|---|---|---|
| L1 | 메타층 · 패러다임 | 무엇을 근거로 믿는가 | 123 |
| L2 | 판단층 · 멘탈 모델 | 어떻게 생각하는가 | 323 |
| L3 | 구조층 · 프레임워크 | 어떻게 펼치는가 | 320 |
| L4 | 절차층 · 방법론 | 어떤 순서로 하는가 | 316 |
| L5 | 산식층 · 모델 | 무엇을 계산하는가 | 311 |
| L6 | 조작층 · 체크리스트와 행동 | 지금 무엇을 하는가 | 154 |

- 가로축 6개 용도 열: `설명 / 분해 / 생성 / 선택 / 오류방지 / 경고`. 한 도구가 여러 열에 걸칠 수 있고, **264개**는 다른 층에도 겸속(`x`).
- **1547개** = 범용 도구·모델 1326개 + 직무 경험 221개.
- **244장의 23칸 해부 카드**(직무 사고·구조 카드 12장 + 범용 골격 카드 4장 포함): 전제, 경계, 실효 조건, 의미 / 추론 / 암묵적 가정 / 가치 함의, 사용 비용, 검증 기준 — 층·용도 열·영역·겸층이 매트릭스와 완전히 일치(차이 0).
- 카드 종류는 **8개 규범값**만 사용: 개념 은유 / 멘탈 모델 / 분석 프레임워크 / 방법론 / 의사결정 프레임워크 / 체크리스트 / 형식화 모델 / 메타층 패러다임(우산 용어).

## 도구 배치 — 주 1 · 예비 1 · 검증 1

- **전체 훑기**: 용도 열 + 층으로 후보 풀을 전부 훑는다(상한 없음, 취사선택 없음). 훑기는 고르기 위한 것이지 다 쓰기 위한 것이 아니다.
- **배치(04B만)**: **주**(이 단계 산출물을 담당) / **예비**(주의 전제가 깨지거나 자원이 부족할 때 대체, 같은 패러다임 반복 금지) / **검증**(비동원 검증, 주와 데이터·편향·평가 사슬을 공유하면 안 됨). **예비는 검증이 아니다** — 셋은 서로 다른 출처.
- **현장에서는 세 칸만 기입**: 전제와 트리거 / 사용법 / 검증 기준. 인터페이스가 안 맞으면 가교 도구를 보태되 **4번째는 넣지 않는다**.
- 안티패턴: 고른 도구에 용도를 끼워 맞추기 / 영역별로 뒤지기 / 주·예비·검증이 동원(同源) / 3개 예산을 04A로 앞당기기 / 취하기만 하고 검증 안 하기 / 이유 없이 주를 계속 바꾸기.

## 직무 경험 지도

**57개 직무 · 7대 가족 · 221개 직무 경험**. 모두 일반 도구 항목(이름 / 층 / 용도 열 / 영역 / 한 줄 요약)으로 매트릭스에 들어가며 영역은 `岗位·`로 시작합니다. 직무 지도 페이지가 별도 뷰를 제공합니다.

| 가족 | 항목 | 대표 직무 |
|---|---|---|
| 그로스·운영 | 54 | 광고 최적화, 이커머스 운영, 라이브커머스, 콘텐츠 운영, 프라이빗 도메인 운영, 커뮤니티 운영, 이벤트 운영, 채널 유통, 브랜드 마케팅 |
| 영업·서비스 | 31 | 키어카운트 영업, 전화·온라인 영업, 매장 안내, 점장, 고객 성공(CSM), CS 리드, 자산관리사, 부동산 중개, 자동차 영업 |
| 제품·개발 | 27 | C/B2B PM, 사용자 리서치, 인터랙션·비주얼 디자인, 데이터 분석가, PM(프로젝트), 엔지니어, QA·DevOps·보안 |
| 납품·제조 | 24 | 공급망 계획, 구매, 창고 물류, 생산 관리, 품질 관리, 설비·EHS, 엔지니어링 프로젝트 |
| 기능·리스크 | 33 | 회계, FP&A, 자금·세무, 내부 감사, 법무, HRBP·채용, 육성·OD, 보상·총무 |
| 리서치·의사결정 | 23 | 산업 분석가, 컨설턴트, 전략기획, PE·VC 투자, 신용 리스크, 보험 인수·손해사정, 프라이싱·수익 관리, 트레이딩·퀀트 |
| 산업 전문 | 29 | 외식 체인, 유통·소매, 호텔·관광, 의료·간호, 교육, 법률·부동산·자동차, 게임, 농업·에너지·공공 |

> 핵심 관점: **많은 직무는 사실 같은 기술을 하고, 어떤 쪽은 전환에, 어떤 쪽은 유지에, 어떤 쪽은 효율에, 어떤 쪽은 리스크 관리에 치우쳐 있을 뿐.**  
> 예: 운영의 전환 퍼널＝영업의 파이프라인＝채용 퍼널. 프라이빗 도메인 라이프사이클 마케팅＝고객 성공의 갱신 관리＝매장의 재구매 리콜.
> 이 직무 경험의 핵심은 사고와 구조(체인상 위치, 핵심 변수, 절충의 순서)이며 직무 전용 화법이 아닙니다. 그중 12건은 23칸 해부 카드(퍼널 진단 / 라이프사이클 마케팅 / 사용자 세분화 운영 / 잔존 곡선 / 손익분기 ROI / SPIN 영업법 / 고객 건강 점수 / 요구 우선순위 정렬 / S&OP 판매·운영 계획 / 실사 / 동적 가격 / 단일 매장 모델 UE)로 승격했고, 범용 골격 카드 4장(전환 퍼널 / 사용자 라이프사이클 / RFM 모델 / NPS 순추천지수)을 함께 넣었습니다.

## AI Skill

`l1mind` Skill = `SKILL.md`(규칙과 사용법) + `scripts/lookup.py`(의존성 제로 읽기 전용 조회) + `assets/`(컨트롤 센터 스냅샷, 폴백 데이터 소스).

```bash
python scripts/lookup.py stats                                  # 1547 / 264 / 132 / 244 + 6×6 + kind 분포
python scripts/lookup.py search 漏斗 --d 岗位 --limit 20         # 매트릭스 + 카드 검색(★ = 해부 카드 있음)
python scripts/lookup.py pool --f 2 --l 4                        # 주 용도 열 고정 후 층 횡단 후보 풀
python scripts/lookup.py card "MVP 最小化可执行"                  # 23칸 전문. 카드 없으면 매트릭스 항목 + 6단계 점검 프롬프트
python scripts/lookup.py versions                                # 9개 티어 기본 설정
python scripts/lookup.py sync                                    # 마스터 수정 후 assets 스냅샷 동기화
```

- 데이터 소스 우선순위: `--html 경로` → 환경 변수 `SZXT_HTML` → `assets/` 스냅샷(동봉, 다른 PC에서도 동작).
- 필터: `--l 층`, `--f 용도 열`, `--d 영역`(예: `--d 岗位`로 직무 항목 전체), `--limit`.

## 14페이지 컨트롤 센터

| # | 페이지 | 역할 |
|---|---|---|
| ⓪ | 한 페이지 전체 경로 | 10단계 + 9개 티어 + 하드 룰 + 6×6 좌표 + 전체 페이지 바로가기(기본 첫 화면) |
| ① | 0단계 · 9개 티어 편람 | V1–V9의 적용, 소요 시간, 주 최적화, 출구와 함정 |
| ② | 정의 · 흐름 선택 — 프론트 2게이트 | 01 정의 7칸 → 01.5 → 02 흐름 선택 |
| ③ | 01.5 위임 확인서 | F01–F12 경계, 목표, 출력 정렬 |
| ④ | 도구 배치 — 현장 배치 카드 | 용도 열 고정 → 주 1·예비 1·검증 1 → 3칸 → 인터페이스·예산 검증 |
| ⑤ | 사고 도구 전경 매트릭스 | 1547개, 6층 × 6용도, 검색·필터·층 횡단 이동 |
| ⑥ | 도구 해부 카드 라이브러리 | 244장 × 23칸 |
| ⑦ | 해부 · 표준 동작과 템플릿 | 23칸 입고 품질 점검표 |
| ⑧ | 실행 최적화 · 충돌과 보완 지도 | 충돌 시 어느 도구가 우선인지, 어떻게 보완하는지 |
| ⑨ | 실행 · 오류 게이트와 오중단 방지 | 04A → 수렴 게이트 C → 04B → 05 3상태 |
| ⑩ | 출력 · 경로 재생과 적응 구조 | L1 / L2 / L3 3층 출력 + 수용 4체크 |
| ⑪ | 규칙 설정 센터 | 규칙 편집, 내보내기·가져오기, 로컬 적용 |
| ⑫ | 직무 경험 지도 | 57개 직무 × 7대 가족: 체인 위치, 전환·유지·효율·리스크 성향, 동원 직무 |
| ⑬ | 시스템 매뉴얼 | 소개·원리·기능·흐름·구조·사용법·경계·버전·함정·노드 선택 |

![개요 페이지 미리보기](docs/preview-overview.png)

> L1mind는 단일 파일 오프라인 사고 실행 시스템입니다. **도구 재고 × 보완 제형의 선기 메커니즘 × 게이트가 있는 실행 흐름 × 직무 경험 × 시스템 매뉴얼**을 하나의 HTML에 담고, 읽기 전용 조회 AI Skill을 함께 제공합니다.

## 버전 기록

- **v1.0.0**(2026-12-29) 정식 버전: 매트릭스 1547개(범용 도구·모델 1326개 + 직무 경험 221개), 카드 라이브러리 244장(직무 사고·구조 카드 12장 + 범용 골격 카드 4장 포함), 컨트롤 센터 14페이지(⓪–⑬), 단일 `l1mind` Skill(`skill/`: `SKILL.md`·`scripts/lookup.py`·`assets/` 스냅샷), 다국어 README(중국어 마스터 + EN / JA / KO / ES), 이중 라이선스(코드 MIT + 콘텐츠 CC BY-NC-SA 4.0).

## 키워드

멘탈 모델 · 사고 모델 · 사고 도구 · 의사결정 프레임워크 · 의사결정 프로세스 · 인지 편향 · 찰리 멍거 100개 멘탈 모델 · 다원적 사고 모델 · 문제 분석 · 회고 · 오류 방지 · 체크리스트 · 직무 경험 · 전환 퍼널 · 사용자 라이프사이클 · 리텐션 곡선 · 단일 파일 · 오프라인 웹 · 네트워크 불필요 · 지식 베이스 · 세컨드 브레인 · AI Skill · WorkBuddy Skill · Claude Code Skill · Agent Skill

mental models · thinking models · thinking toolkit · decision-making framework · decision journal · cognitive bias checklist · problem-solving framework · second brain · personal knowledge base · AI agent skill · WorkBuddy skill · Claude Code skill · single-file HTML · offline · no dependencies · Chinese · Munger 100 mental models · role playbooks · operations funnel · retention curve · anatomy cards

## 저장소 구조

```
L1mind/
├─ index.html                              ← 컨트롤 센터(14페이지 내장, GitHub Pages 홈, 1.4 MB 단일 파일)
├─ skill/
│  ├─ SKILL.md                             ← 규칙 + 사용법 + 명령
│  ├─ scripts/lookup.py                    ← 의존성 제로 읽기 전용 조회(stats/search/pool/card/versions/sync)
│  └─ assets/思考执行体系·单文件总控.html      ← 컨트롤 센터 스냅샷(index.html과 동일 소스)
├─ dist/
│  └─ l1mind-skill-v1.0.0.zip              ← Skill 패키지(압축 해제 시 l1mind/ 폴더), Releases에 게시
├─ docs/
│  ├─ preview-*.png                        ← 페이지 미리보기
│  └─ social-preview-1280x640.png          ← 소셜 미리보기
├─ LICENSE                                 ← 코드: MIT
├─ LICENSE-CONTENT                         ← 콘텐츠: CC BY-NC-SA 4.0
├─ README.md                               ← 중국어 마스터
├─ README.en.md · README.ja.md · README.ko.md · README.es.md
└─ 思考执行体系·单文件总控.html              ← index.html과 동일 MD5 복사본
```


## 라이선스

| 대상 | 범위 | 라이선스 |
|---|---|---|
| **코드** | `skill/scripts/lookup.py`, `index.html`의 스크립트와 스타일 | [MIT](LICENSE) |
| **콘텐츠** | 매트릭스 1547개 데이터, 244장 해부 카드, 57개 직무 경험, 시스템 매뉴얼, 페이지 문구, `skill/SKILL.md`, `docs/` 미리보기 이미지 | [CC BY-NC-SA 4.0](LICENSE-CONTENT) |

- **무료(비상업)**: 개인 학습, 연구, 비상업적 공유와 수정 — 출처 표시, 변경 여부 명시, 파생물은 같은 라이선스로 공유.
- **상업 라이선스 필요**: 사내 교육, 유료 강의 / 커뮤니티, 대외 서비스, SaaS 또는 상업 제품 통합 — [Issues](https://github.com/gooooddayy/L1mind/issues)에 남기거나 [@gooooddayy](https://github.com/gooooddayy)로 연락. CC 라이선스는 비독점이며 저작권자는 별도 허락할 수 있습니다.
- **출처 표기 형식**: `L1mind · L1 思考执行体系 — https://github.com/gooooddayy/L1mind (CC BY-NC-SA 4.0)`
- 본 프로젝트는 개인 방법론 문서와 도구 모음이며 투자·법률·의료·심리 등 전문적 조언을 구성하지 않습니다. 중요한 결정은 해당 전문가와 상의하세요.
- 단일 파일 웹 앱은 전적으로 로컬에서 실행되며 네트워크나 데이터 업로드가 없습니다. 규칙은 사용자의 브라우저에만 저장됩니다.

---

## English

**L1mind — an offline, single-file "Thinking-Execution System" + an AI agent skill that turns "thinking it through" into a 10-step, gate-checked process.**

It ships in two forms:

- **`index.html`** — a 14-page, zero-dependency, single-file web app (~1.4 MB, opens straight in a browser, no network needed; rules are stored in your own browser).
- **`l1mind` skill** — a folder with `SKILL.md`, a zero-dependency lookup CLI (`scripts/lookup.py`) and a snapshot of the web app. Unzip [`dist/l1mind-skill-v1.0.0.zip`](dist/l1mind-skill-v1.0.0.zip) into your agent's skills directory (e.g. `~/.workbuddy/skills/l1mind/`) and restart.

**The 10-step process**

`0 tier → 01 define → 01.5 mandate → 02 choose flow → 03 arm tools (1 primary + 1 backup + 1 independent verifier) → 04A diverge → Gate C → 04B converge → 05 error gate → 06 three-layer output`

**What's inside**

- **1547 entries in a 6-layer × 6-use matrix** (explain · decompose · generate · choose · prevent-error · warn): 1326 general tools / models (incl. 35 Munger-100 models added to complete the set) + **221 role playbooks across 57 roles in 7 families**.
- **244 anatomy cards** (incl. 12 role thinking-and-architecture cards + 4 general backbone cards) with 23 fields each: premises, boundaries, failure conditions, costs, verification criteria.
- **9 decision tiers (V1–V9)** and **1 primary + 1 backup + 1 independent verifier** — three different sources, so a backup can't double as the verifier (guards against tool misuse, single-tool bias and self-confirmation).
- **Gates that stop sloppy shortcuts**: a convergence gate that blocks premature convergence, a tri-state error gate, and a mandatory "stop-proof sentence" if you stop early: *"doing X next would not change Y, because Z"*.
- **57-role experience map** (7 families): different roles share the same craft — some lean toward conversion, some toward retention, some toward efficiency, some toward risk control.
- **Zero-dependency lookup CLI** for agents: `stats / search / pool / card / versions / sync`.


**License**: code [MIT](LICENSE) · content [CC BY-NC-SA 4.0](LICENSE-CONTENT). Personal / non-commercial use is free with attribution; commercial use (corporate training, paid courses, client work, SaaS or product integration) needs a separate commercial license — open an issue.

**Keywords**: mental models, thinking models, decision-making framework, cognitive bias checklist, second brain, AI agent skill, WorkBuddy skill, Claude Code skill, single-file HTML, offline, Chinese, Munger 100 mental models, role playbooks, decision journal, problem-solving framework.