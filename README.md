# lab07 — SAST и зависимости

![macOS](https://img.shields.io/badge/macOS-ARM64-111111?logo=apple&logoColor=white)
![Semgrep](https://img.shields.io/badge/Semgrep-1.187.0-6C2BD9)
![Trivy](https://img.shields.io/badge/Trivy-0.76.2-1904DA)
![gitleaks](https://img.shields.io/badge/gitleaks-8.30.1-black)

Правила Semgrep прогнаны по исходному `vulnerable-app/app.py` и по `app_fixed.py`. Процесс с `eval`, `pickle` и `os.system` не запускался: для отчёта хватает исходника, запросы к этим маршрутам не отправлялись.

`sast/custom-rules.yml` ищет присваивание строки переменной, в имени которой есть password, secret, api_key или token. Регулярка должна покрывать всё имя: у Semgrep совпадение с именем целиком, поэтому `DB_PASSWORD` без `.*` не находится.

## Состав

```text
lab07
├── vulnerable-app
│   ├── app.py
│   ├── app_fixed.py
│   ├── config.yaml
│   ├── Dockerfile
│   └── requirements.txt
├── sast
└── sca/pom.xml
```

## Обвязка

В корне: `LICENSE` (MIT, 2026, Крутов Алексей), `NOTICE`, `SECURITY.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`.

## Проверка

```bash
test -f vulnerable-app/app_fixed.py && test -f sast/custom-rules.yml
```
