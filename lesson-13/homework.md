# Домашнее задание #10 (Сравнение моделей конкурентности)


### 1. Обработчик очереди задач с CPU нагрузкой и имитацией I/O нагрузки

Необходимо реализовать обработчик очереди задач, каждая из которых имитирует сетевой запрос (задержка I/O) и последующую вычислительную обработку данных (многократное хеширование на CPU).
Задачу нужно решить **четырьмя способами** с идентичным результатом и замерить время выполнения каждого из них.

1. Входная задача `TaskItem` через `@dataclass(frozen=True, slots=True)`:
   * `task_id: int` — уникальный идентификатор задачи;
   * `payload: str` — строковые данные для обработки;
   * `io_delay: float` — время имитации сетевого ожидания в секундах;
   * `cpu_iterations: int` — количество итераций хеширования.

2. Результат выполнения `TaskResult` через `@dataclass(frozen=True, slots=True)`:
   * `task_id: int` — идентификатор исходной задачи;
   * `digest: str` — итоговый SHA-256 хеш в hex-формате.

3. Функция генерации тестового набора задач:
   ```python
   def generate_tasks(
       num_tasks: int = 100,
       io_delay: float = 0.01,
       cpu_iterations: int = 15_000,
       seed: int = 42,
   ) -> list[TaskItem]:
       ...
   ```

4. Общая функция CPU-вычислений на чистом Python:
```python
def compute_digest(payload: str, iterations: int) -> str:
    """Выполняет iterations последовательных итераций hashlib.sha256
    над байтовым представлением payload и возвращает финальный hexdigest()
    """
    ...
```

На ее основе нужно реализовать **4 функции**, каждая из которых возвращает `list[TaskResult]`, отсортированный по `task_id`:

  1. **`process_sync(tasks: list[TaskItem]) -> list[TaskResult]`**
     * последовательно для каждой задачи вызывает `time.sleep(task.io_delay)` и `compute_digest(...)`.
  2. **`process_threads(tasks: list[TaskItem], max_workers: int = 8) -> list[TaskResult]`**
     * выполняет задачи через `ThreadPoolExecutor` (используя `time.sleep` и `compute_digest`).
  3. **`process_processes(tasks: list[TaskItem], max_workers: int = 4) -> list[TaskResult]`**
     * выполняет задачи через `ProcessPoolExecutor` (используя `time.sleep` и `compute_digest`).
  4. **`async def process_async(tasks: list[TaskItem], concurrency_limit: int = 16) -> list[TaskResult]`**
     * ограничивает количество одновременно выполняемых задач;
     * внутри корутины использует неблокирующий `await asyncio.sleep(task.io_delay)` и вызывает `compute_digest(...)`.

5. Скрипт замеров (`benchmark.py`)

CLI-скрипт (с использованием `argparse`), поддерживающий параметры или сокращения:
* `--tasks` (по умолчанию `100`)
* `--delay` (по умолчанию `0.01`)
* `--iterations` (по умолчанию `15000`)
* `--workers` (по умолчанию `4`)

Скрипт должен:
1. Сгенерировать список задач через `generate_tasks(...)`;
2. Запустить все 4 реализации и проверить (`assert`), что возвращенные списки `TaskResult` полностью совпадают с `process_sync`;
3. Замерить время выполнения каждого способа через `time.perf_counter()`;
4. Вывести в консоль сводную таблицу (название способа, время в секундах, ускорение относительно `process_sync`).

Пример вывода:
```text
Способ            | Time (s) | Speedup
--------------------------------------
process_sync      |   1.8420 |   1.00x
process_threads   |   0.8150 |   2.26x
process_processes |   0.3120 |   5.90x
process_async     |   0.8090 |   2.28x
```

В репе должны быть несколько отчетов по прогонам с разными значениями параметров.

### 2. Тесты в отдельном модуле

### 4. Зеленый пайплайн в репе
Обязательно: тесты, покрытие, flake8, pylint.
Опционально можно добавить другие инструменты, например, mypy и black.
Покрытие тестов должно составлять не менее 90%.
