# KODA.md — Руководство по проекту CertifiedTestApplication

## Обзор проекта

**CertifiedTestApplication** — веб-система сертификации и аттестации инженеров-администраторов баз данных PostgreSQL (DBA). Приложение предназначено для проведения тестирований (экзаменов) по курсам PostgreSQL Pro (DBA1, DBA2, DBA3), хранения банка вопросов, управления пользователями и формирования отчётов о результатах.

Сопутствующие материалы (лабораторные работы, учебные курсы, банк вопросов в формате JSON) хранятся прямо в репозитории и используются как источник данных для наполнения системы тестами.

### Основные технологии

- **Язык/платформа:** C#, .NET 10 (`net10.0`)
- **Веб-фреймворк:** ASP.NET Core MVC (паттерн Controller + Razor Views)
- **Доступ к данным:** Entity Framework Core 10 + провайдер `Npgsql.EntityFrameworkCore.PostgreSQL`
- **База данных:** PostgreSQL (схема `public`, БД `astp_db`)
- **Аутентификация:** Cookie Authentication (`CookieAuthenticationDefaults`)
- **Хеширование паролей:** `BCrypt.Net-Next`
- **Логирование:** Serilog (консоль + ротация файлов в `logs/log-.txt`)
- **Сериализация JSON:** Newtonsoft.Json
- **Целевая платформа развёртывания:** Linux Debian (x64); разработка ведётся на Windows

## Структура проекта

```
CertifiedTestApplication/
├── Program.cs                 # Точка входа: DI, Serilog, DbContext, Cookie Auth, миграции, сид админа
├── CertifiedTestApplication.csproj
├── appsettings.json           # Строка подключения к PostgreSQL, настройки логирования
├── appsettings.Development.json
├── Controllers/               # MVC-контроллеры
│   ├── AccountController.cs   # Логин/логаут/AccessDenied (Cookie Auth)
│   ├── HomeController.cs      # Главная, обзор доступных тестов
│   ├── TestingController.cs   # Ядро: прохождение теста (старт, вопрос, автосохранение, финиш)
│   ├── TestsController.cs     # CRUD тестов, импорт/экспорт JSON (роли Admin, Engineer)
│   ├── CategoriesController.cs# Управление категориями тестов
│   ├── UsersController.cs     # Управление пользователями
│   └── ReportsController.cs   # Отчёты по результатам
├── Data/
│   └── ApplicationDbContext.cs# DbContext: DbSet'ы, связи, сид ролей
├── Services/                  # Сервисный слой (интерфейс + реализация)
│   ├── ITestEvaluationService.cs / TestEvaluationService.cs  # Проверка ответов, подсчёт баллов
│   ├── IUserService.cs / UserService.cs                      # BCrypt-валидация/хеширование, проверка блокировки
│   └── ILogService.cs / LogService.cs                        # Запись событий в таблицу Logs
├── Models/
│   ├── Entities/              # Доменные сущности (см. «Модель данных»)
│   ├── DTO/TestExportDto.cs   # Формат импорта/экспорта теста в JSON
│   ├── ViewModels/            # Модели представлений результатов (QuestionResult*)
│   └── ErrorViewModel.cs
├── Views/                     # Razor-представления по контроллерам + Shared/_ViewImports/_ViewStart
├── wwwroot/                   # Статические ассеты (css/js/lib)
├── Migrations/                # EF Core миграции (применяются автоматически при старте)
├── Properties/                # Настройки запуска
│
│ # --- Учебный контент и банк вопросов (не код приложения) ---
├── labs/                      # 66 лабораторных работ по PostgreSQL DBA (junior/middle/senior/master)
├── book/                      # Материалы курсов DBA1/DBA2/DBA3 (txt + подпапки)
├── json/                      # Банк тестов в формате JSON (источник для импорта в систему)
├── zquiz/                     # Исходники тестов в текстовом формате «zquiz» (.txt)
├── _gen/                      # Python-генераторы JSON-тестов (common.py, junior/middle/senior/master.py и др.)
├── _collect.py                # Сбор всех текстов вопросов из json/ в _existing_questions.txt (дедупликация)
├── _existing_questions.txt    # Кэш существующих вопросов (для контроля дублей)
├── admin/                     # Скрипты сборки и развёртывания
│   ├── build.ps1              # Полный пайплайн: publish + упаковка bundle (Linux x64)
│   ├── convert_zquiz.ps1      # Конвертация zquiz/*.txt → json/*.json
│   ├── publish.txt            # Примеры команд dotnet publish
│   ├── bash/                  # Shell-скрипты установки/запуска на Debian
│   └── cta.zip                # Готовый деплой-бандл (игнорируется git)
├── cmd.txt                    # Заметки с командами EF миграций и scp-выгрузки
└── clean.cmd                  # Вспомогательный скрипт очистки
```

## Модель данных (EF Core)

Все сущности в `Models/Entities/`. Ключи — `Guid` (кроме `Role.Id` — `int`).

- **Role** (`Id:int`, `Name`) — сидируется: `1=Admin`, `2=Engineer`, `3=User`.
- **User** (`Id:Guid`, `Login` [уникальный индекс], `PasswordHash` [BCrypt], `FullName`, `RoleId`, `IsBlocked`, `CreatedAt`).
- **Category** — категория/предметная область теста.
- **Test** (`Id`, `CategoryId`, `AuthorId`, `Title`, `Description`, `TimeLimit` [сек], `IsActive`, `CanReturnToQuestion`).
- **Question** (`Id`, `TestId`, `Type`, `Text`, `ImagePath`, `Order`) — тип `QuestionType`: `Single=1`, `Multiple=2`, `Numeric=3`.
- **Answer** (`Id`, `QuestionId`, `Text`, `IsCorrect`, `NumericValue`) — варианты ответа; для числовых используется `NumericValue`.
- **TestAttempt** (`Id`, `UserId`, `TestId`, `StartedAt`, `FinishedAt`, `Score` [%], `Status` [`AttemptStatus`: InProgress/Completed]).
- **UserAnswer** (`Id`, `AttemptId`, `QuestionId`, `SelectedAnswerId?`, `RawValue?`, `IsCorrect`, `AnsweredAt`) — для выбора используется `SelectedAnswerId`, для числового/текстового — `RawValue`.
- **Log** — журнал действий (Action, EntityName, EntityId, UserId, Timestamp).

Связи настроены в `ApplicationDbContext.OnModelCreating` с каскадным удалением (Test→Questions→Answers, Test→Attempts). Уникальность логина обеспечена индексом.

## Логика оценивания

`TestEvaluationService.EvaluateTestAsync` (Services/TestEvaluationService.cs):
- **Choice (Single/Multiple):** правильный ответ — точное совпадение множества выбранных ID с множеством `IsCorrect`-ответов (`SetEquals`).
- **Numeric:** поддержка явного `NumericValue`, диапазонов (`15-25%`), степеней (`2^32`), разделителей `,`/`.`, допуск `±0.01`; при отсутствии чисел — сравнение нормализованных строк.
- Итоговый `Score` = `correctCount / totalCount * 100`, округление до 2 знаков.

## Сборка и запуск

### Локальная разработка (Windows)

```powershell
dotnet restore
dotnet run
```

Приложение стартует с `app.UseHttpsRedirection()`; база — PostgreSQL (`appsettings.json` → `ConnectionStrings:DefaultConnection`, по умолчанию `Host=localhost;Database=astp_db;Username=postgres;Password=12345678`).

При запуске автоматически:
1. Применяются все EF-миграции (`db.Database.Migrate()`).
2. Если таблица `Users` пуста — создаётся администратор `sa`/`sa` (RoleId=1).

### Миграции EF Core (см. cmd.txt)

```powershell
dotnet ef migrations add InitMigration
dotnet ef migrations add InitialCreate
```

### Публикация (Linux x64, self-contained single-file)

```powershell
dotnet publish "CertifiedTestApplication.csproj" -c Release -r linux-x64 --self-contained true -p:PublishSingleFile=true -p:EnableCompressionInSingleFile=true -o "release\linux-x64\"
```

Аналогично для `win-x64`. Полные примеры — `admin/publish.txt`.

### Полный пайплайн сборки и деплой-бандл

```powershell
.\admin\build.ps1            # все шаги: Clean → Build → Bundle
.\admin\build.ps1 -Build     # только сборка и упаковка приложения в zip
.\admin\build.ps1 -Bundle    # только сборка деплой-бандла admin\cta.zip
```

`build.ps1` формирует `admin\cta.zip`, включающий бинарник приложения, `appsettings.json`, `wwwroot`, скрипты `admin/bash/*.sh` и архив `json.zip` (банк вопросов). Выгрузка на сервер (cmd.txt):

```
scp admin\cta.zip devuser@<server>:/tmp
```

### Развёртывание на Debian

В `admin/bash/` последовательность скриптов: `1_install_system.sh`, `2_update_system.sh`, `3_start_services.sh`, `4_status_services.sh`, `5_stop_services.sh`, `6_create_service.sh` (systemd-сервис), `7_setup_postgresqll.sh` (установка PostgreSQL), `8_check-dependencies.sh`, а также агрегатор `install.sh`.

## Подготовка данных (банк вопросов)

Данные в систему попадают через импорт JSON-тестов (`TestsController.Import`, формат `TestExportDto`). Путь подготовки контента:

1. **zquiz → JSON:** `admin/convert_zquiz.ps1` конвертирует `zquiz/z_*.txt` (текстовый формат: заголовок, `N. Вопрос`, варианты `a) b) c) d)`, строка с правильными буквами) в `json/z_*.json`. Поддерживается пропуск блоков-замен (`ЗАМЕНА`).
2. **Генераторы:** Python-скрипты в `_gen/` (`common.py` — хелперы `A`/`Q`/`QN`/`dump_json`; `junior.py`, `middle.py`, `senior.py`, `master.py`, а также `dba2_*.py`) детерминированно генерируют JSON-тесты (перемешивание ответов с фиксированным сидом).
3. **Контроль дублей:** `_collect.py` собирает тексты всех вопросов из `json/` в `_existing_questions.txt`.

Имена JSON-файлов содержат кириллицу — при обработке в консоли учитывайте кодировку UTF-8.

## Правила разработки

### Стиль кода
- Файлы с `ImplicitUsings` и `Nullable enable`; пространства имён — file-scoped (`namespace X;`).
- Пространства имён следуют структуре папок: `CertifiedTestApplication.{Controllers|Data|Services|Models.Entities|...}`.
- DI-сервисы регистрируются в `Program.cs` как `Scoped` и имеют пару «интерфейс + реализация».
- Контроллеры используют внедрение `ApplicationDbContext` напрямую или через сервисы; POST-экшены помечены `[ValidateAntiForgeryToken]`.
- Авторизация — атрибутом `[Authorize]`; для административных контроллеров `[Authorize(Roles = "Admin,Engineer")]`.
- Комментарии в коде — на русском языке (соблюдать существующий стиль).

### Аутентификация и роли
- Вход через `AccountController.Login`; claims включают `Name`, `NameIdentifier` (UserId), `Role`, `FullName`. Время жизни cookie — 8 часов.
- Разграничение доступа: **Admin** и **Engineer** управляют тестами/категориями/пользователями; **User** проходит тестирование.
- Блокировка пользователя (`User.IsBlocked`) проверяется при входе и при каждом действии в `TestingController`.

### Особенности прохождения теста
- Ответы автосохраняются через AJAX (`TestingController.SaveAnswer`).
- Учитывается `TimeLimit` теста (автозавершение по таймауту) и флаг `CanReturnToQuestion` (запрет возврата к предыдущим вопросам).
- Прерванный тест (`Status.InProgress`) возобновляется с первого unanswered-вопроса.

### Логирование
- События бизнес-логики пишутся в таблицу `Logs` (например, старт/финиш теста).
- Технические логи — Serilog в `logs/log-.txt` (ежедневная ротация); уровень EF/AspNetCore понижен до Warning.

### Тестирование
- Выделенного тестового проекта в репозитории нет. Проверка логики оценивания выполняется вручную через прохождение тестов в UI. При добавлении автотестов — ориентироваться на `TestEvaluationService` как на основной юнит для покрытия.

## Важные замечания для ассистента

- **Целевая ОС продакшена — Linux Debian**; разработка — Windows. Учитывать различия при генерации скриптов и путей.
- **Кириллица в консоли запрещена** — команды и вывод в терминале должны быть без кириллицы (имена файлов/JSON могут её содержать).
- Строка подключения и пароли лежат в `appsettings.json` — не выносить секреты в код.
- Артефакты сборки (`release/`, `*.zip`, `logs/`, `bin/`, `obj/`) исключены через `.gitignore` и не должны коммититься.
