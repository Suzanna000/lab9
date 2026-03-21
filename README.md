Лабораторная работа №9: Мультиязычное программирование  
Студент: Буниатян Сюзанна Смбатовна
Группа: 221131
Вариант: 3  

## Описание

- **Go (средняя сложность):** (3) консольный бинарь и вызов из Python через `subprocess` с обменом JSON по stdin/stdout; (5) TCP-сервер на Go и клиент на Python.  
- **Rust (средняя сложность):** (8) модуль на PyO3, сборка через **Maturin**, импорт в Python.  
- **Повышенная сложность:** (1) HTTP-микросервис на Go с «тяжёлым» вычислением и вызов из Python; (3) workflow CI/CD для сборки Rust-расширения и публикации на PyPI (или TestPyPI).  

Python выступает оркестратором: единая точка входа или тесты объединяют сценарии subprocess, TCP, HTTP и вызов нативного модуля.

## Структура проекта (рекомендуемая)

```
├── go_binary/           # п.3: stdin/stdout JSON, go build → бинарь
├── go_tcp/              # п.5: TCP echo-сервер
├── go_service/          # п.1 повыш.: HTTP POST /compute
├── rust_fastops/        # п.8: PyO3 + maturin (cdylib)
├── python_app/          # клиенты, CLI, общие утилиты
├── tests/               # pytest
├── .github/workflows/   # п.3 повыш.: maturin + pytest (+ publish на tag)
├── PROMPT_LOG.md
├── requirements.txt
└── README.md
```

## Сборка и запуск (кратко)

**Go-бинарь (п. 3):**

```bash
cd go_binary && go build -o sumsquares .
```

**TCP-сервер (п. 5):**

```bash
cd go_tcp && go run .   # слушает порт из переменной окружения, например TCP_PORT=9000
```

**HTTP-микросервис (п. 1):**

```bash
cd go_service && go run .   # например :8080
```

**Rust + Maturin (п. 8):**

```bash
cd rust_fastops
python -m venv .venv && .venv\Scripts\activate # Windows
pip install maturin
maturin develop
python -c "import fastops; print(fastops.sum_squares_py([1,2,3]))"
```

## Требования

- **Go** 1.21+ (в PATH) — для `go_binary`, `go_tcp`, `go_service` и pytest-фикстур.  
- **Rust** + **cargo** — для `rust_fastops`.  
- **Python** 3.10+ (рекомендуется 3.12; для 3.13 нужен актуальный PyO3 — в проекте задан 0.23).  

На Linux перед `maturin develop` обычно нужен пакет `python3-dev`.

## Запуск тестов

```bash
pip install -r requirements.txt
cd rust_fastops && maturin develop && cd ..
pytest tests/ -v
```

Если Go не установлен, интеграционные тесты с бинарями будут **пропущены** (`pytest.skip`), а не упадут.

```bash
cd go_binary && go test ./...
cd ../go_tcp && go test ./...
cd ../go_service && go test ./...
```

```bash
cd rust_fastops && cargo test
```

## CLI-оркестратор

Из корня репозитория (после `maturin develop` для режима `rust`):

```bash
python -m python_app.cli --mode subprocess --binary ./go_binary/sumsquares
python -m python_app.cli --mode tcp --tcp-port 9000
python -m python_app.cli --mode http --http-url http://127.0.0.1:8080
python -m python_app.cli --mode rust
```

## CI/CD (п. 3 повыш.)

- `.github/workflows/ci.yml` — Go-тесты, `maturin develop`, `pytest`.  
- `.github/workflows/publish-pypi.yml` — при push тега `v*` публикация в PyPI (секреты `MATURIN_USERNAME` не нужен: задаётся в workflow как `__token__`, пароль — `PYPI_API_TOKEN`). Для ручного прогона в TestPyPI: **Actions → Publish PyPI → Run workflow**, флаг TestPyPI, секрет `TEST_PYPI_API_TOKEN`.

## Полезные ссылки (из методички)

- [Go](https://go.dev/doc/)  
- [Rust](https://www.rust-lang.org/learn)  
- [PyO3](https://pyo3.rs/)  
- [Maturin](https://www.maturin.rs/)  
