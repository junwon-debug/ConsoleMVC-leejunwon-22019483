# ConsoleMVC POC

S-Semi "반도체 시료 생산주문관리 시스템" — [미션1] PoC 개발 중 **MVC 스켈레톤 코드** 항목의 PoC입니다.

이 POC의 목적은 완전한 기능 구현이 아니라, **콘솔 애플리케이션의 Model / View / Controller 패키지
구조와 역할 분리, 그리고 메뉴 선택 시 그 구조를 따라 실제로 흐르는 제어 흐름**을 검증하는 것입니다.

## 무엇을 보여주는가

- 6개의 메인 메뉴 각각이 독립된 Controller + View 쌍으로 분리되어 있고, `MainController`가
  사용자의 메뉴 선택을 해당 서브 컨트롤러로 위임(dispatch)하는 구조를 실제로 동작시킵니다.
- Model(`Sample`, `Order`)은 View/Controller를 전혀 알지 못하며, 순수 데이터 구조 + JSON 파일
  영속성만 담당합니다.
- View는 콘솔 입출력만 담당하고 비즈니스 로직을 갖지 않습니다.
- Controller는 View로부터 입력을 받아 Model을 조작하고, 다시 View를 통해 결과를 보여주는
  흐름 제어만 담당합니다.
- Controller는 View를 구체 클래스가 아니라 (테스트에서는) 스텁으로 교체할 수 있는 형태로
  의존성이 주입(constructor injection)되어 있어, 콘솔 I/O 없이 흐름을 테스트할 수 있습니다.

### 패키지 구조

```
consolemvc-poc/
├── main.py                     # 진입점: 의존성 조립(wiring) + 메인 루프 시작
├── data/
│   ├── samples.json            # Sample 저장소 (실행 시 생성, git에는 미포함)
│   └── orders.json              # Order 저장소 (실행 시 생성, git에는 미포함)
├── src/consolemvc/
│   ├── models/
│   │   ├── sample.py            # Sample dataclass + SampleRepository (JSON 영속성)
│   │   └── order.py             # Order dataclass + OrderRepository + OrderStatus
│   ├── views/
│   │   ├── main_view.py         # 메인 메뉴 출력/입력
│   │   ├── sample_view.py       # [1] 시료 관리 UI
│   │   ├── order_view.py        # [2] 시료 주문 UI
│   │   ├── approval_view.py     # [3] 주문 승인/거절 UI
│   │   ├── monitoring_view.py   # [4] 모니터링 UI
│   │   ├── production_view.py   # [5] 생산라인 조회 UI
│   │   └── release_view.py      # [6] 출고 처리 UI
│   ├── controllers/
│   │   ├── main_controller.py       # 메인 메뉴 dispatch
│   │   ├── sample_controller.py     # [1] 등록/목록/검색
│   │   ├── order_controller.py      # [2] 주문 예약 접수
│   │   ├── approval_controller.py   # [3] 승인(→PRODUCING)/거절(→REJECTED)
│   │   ├── monitoring_controller.py # [4] 재고/주문 현황 집계
│   │   ├── production_controller.py # [5] 생산중(PRODUCING) 주문 조회
│   │   └── release_controller.py    # [6] 출고(→RELEASE) + 재고 차감
│   └── storage/
│       └── json_store.py        # 범용 JSON load/save 헬퍼
└── tests/                       # 각 계층별 pytest 테스트
```

### 메인 메뉴

```
[1] 시료 관리 (등록/목록/검색)
[2] 시료 주문 (예약 접수)
[3] 주문 승인/거절
[4] 모니터링 (주문량/재고량 확인)
[5] 생산라인 조회
[6] 출고 처리
[0] 종료
```

### 데이터 스키마 (다른 POC 팀과 공유)

`Sample` (`data/samples.json`):
```json
{"id": "S001", "name": "Wafer-A", "avg_production_time_min": 30, "yield": 95.5, "stock": 10}
```

`Order` (`data/orders.json`):
```json
{"order_id": "O001", "sample_id": "S001", "customer_name": "Acme", "quantity": 5, "status": "RESERVED", "created_at": "2026-07-15T09:00:00"}
```

`status` 값: `RESERVED` → `PRODUCING`(승인) / `REJECTED`(거절) → `CONFIRMED`(생산 완료, 이 POC에서는
전이 로직이 없는 더미 상태) → `RELEASE`(출고).

## 실행 방법

```bash
cd consolemvc-poc
uv run python main.py
# uv가 없다면: python -m uv run python main.py
```

Windows 콘솔에서 한글이 깨질 경우 UTF-8 코드페이지로 전환 후 실행하세요.
```powershell
chcp 65001
$env:PYTHONUTF8 = "1"
uv run python main.py
```

실행하면 `data/samples.json`, `data/orders.json` 파일이 자동 생성/갱신됩니다(최초 실행 시 빈 배열로 시작).

## 테스트 실행

```bash
cd consolemvc-poc
uv run pytest -q
```

테스트는 콘솔 입출력을 전혀 사용하지 않고, View를 스텁(Fake)으로 교체하여 각 Controller가
Model을 올바르게 조작하고 View 호출을 올바르게 위임하는지 검증합니다. 현재 26개 테스트가
모두 통과합니다:

- `tests/test_sample_model.py`, `tests/test_order_model.py` — Model/Repository의 CRUD, JSON
  영속성, ID 채번, 상태 전이 검증
- `tests/test_sample_controller.py`, `tests/test_order_controller.py`,
  `tests/test_approval_controller.py`, `tests/test_monitoring_controller.py`,
  `tests/test_production_controller.py`, `tests/test_release_controller.py` — 각 서브 메뉴의
  Controller-Model-View 연동 흐름 검증
- `tests/test_main_controller.py` — 메인 메뉴 선택이 올바른 서브 컨트롤러로 dispatch 되는지 검증

## 알려진 한계 (POC 범위)

- 비즈니스 로직은 최소화되어 있습니다. 예: 생산라인 진행률 계산, 생산 완료(`PRODUCING` →
  `CONFIRMED`) 자동 전이, 수율 기반 재고 예측 등은 구현되어 있지 않습니다. 이 POC은 구조/흐름
  검증이 목적이므로, `CONFIRMED` 상태는 현재 수동으로 데이터를 편집하지 않는 한 도달할 수 없는
  더미 상태입니다.
- 입력값 검증(숫자 파싱 실패, 존재하지 않는 sample_id로 주문 생성 등)은 최소한으로만
  처리됩니다.
- 동시성/락 처리가 없는 단순 JSON 파일 읽기/쓰기이므로 다중 프로세스 동시 실행 시 데이터 유실
  가능성이 있습니다(단일 사용자 콘솔 앱 가정).
- 인증/권한 분리가 없어 누구나 승인/거절/출고를 수행할 수 있습니다.
