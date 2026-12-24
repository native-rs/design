# Как выглядят приложения native.

Здесь сверяют окно, которое проектируют, с окном, которое действительно получает пользователь. **Path задаёт визуальную систему.** Снимок приложения показывает реализованный сценарий, а не утверждает весь макет. Нажмите на миниатюру, чтобы открыть полный кадр.

**22 декабря 2026 года** обновлены кадры Flow, Pack, Clip, Shell, Peek, Find и Disk. Номер рядом с названием — версия на снимке, а не указатель на последний выпуск. Проверки этих окон проведены на Windows Server 2025 x64; это не проверка пользовательской Windows 11. Для скачивания откройте Releases приложения; у дополнений Path отдельный комплект. [Источники новых кадров и контрольные суммы](screens/releases/2026-12-22.md).

**23 декабря 2026 года:** добавлены реальные кадры Среза 0.1.27 (настройки записи), Run 0.2.4 (поиск без совпадений) и Clip 0.9.10 (контур панели и миниатюры). [Откуда взяты кадры](screens/releases/2026-12-23.md).

**24 декабря 2026 года:** подтверждены кадры из Среза 0.1.30 и Clip 0.9.12 с точными установщиками новых выпусков. [Источники и контрольные суммы](screens/releases/2026-12-24.md).

## Файлы и передача

| Компонент / выпуск | Как должно выглядеть | Что видно в этой версии | Что важно не перепутать |
| --- | --- | --- | --- |
| <a name="path"></a>**Path**<br>[0.3.76](https://github.com/native-rs/path/releases/tag/v0.3.76) | Файловый менеджер: дерево, адрес и рабочая область. Эталон общих контролов; его не надо переделывать под другие приложения. | <a href="screens/releases/path-0.3.76-window.png"><img src="screens/releases/path-0.3.76-window.png" width="222" alt="Главное окно Path"></a><br>[Встроенная карта](screens/releases/path-0.3.76-disk-map.png)<br>[Проверка](https://github.com/native-rs/path/actions/runs/50644451859) | [Общие элементы](../tokens/CONTROLS.md). Встроенная карта показана для случая, когда отдельный Disk не установлен. Это не снимок отдельного Disk. |
| <a name="flow"></a>**Flow**<br>[0.3.8](https://github.com/native-rs/flow/releases/tag/v0.3.8) | Тонкая полоса превращается в график скорости на том же месте. Пауза и отмена доступны и в компактном виде. | <a href="https://github.com/native-rs/flow/blob/98c53eb51c16e33ed59ea6b6f86c18249f913855/docs/releases/0.3.8/compact.png"><img src="https://raw.githubusercontent.com/native-rs/flow/98c53eb51c16e33ed59ea6b6f86c18249f913855/docs/releases/0.3.8/compact.png" width="222" alt="Активная передача в компактном Flow"></a><br><a href="https://github.com/native-rs/flow/blob/98c53eb51c16e33ed59ea6b6f86c18249f913855/docs/releases/0.3.8/details.png"><img src="https://raw.githubusercontent.com/native-rs/flow/98c53eb51c16e33ed59ea6b6f86c18249f913855/docs/releases/0.3.8/details.png" width="222" alt="Та же передача с раскрытым графиком скорости"></a><br>[Кадры и проверка окна](https://github.com/native-rs/flow/actions/runs/51001423006/job/157455206024) | [HTML-стенд](desktop.html#flow) начинает с графика, установленное окно — с полосы. **Закрытие окна не останавливает копирование**: при повторном открытии видна та же передача. Ctrl+Q открывает очередь. [Проверка обновления](https://github.com/native-rs/flow/actions/runs/51005378275). |
| <a name="pack"></a>**Pack**<br>[0.3.6](https://github.com/native-rs/pack/releases/tag/v0.3.6) | Архив как папка: команды над таблицей, размеры в одной колонке, знак без плашки. | <a href="screens/releases/pack-0.3.6-light.png"><img src="screens/releases/pack-0.3.6-light.png" width="222" alt="Открытый ZIP в светлом Pack"></a><br>[Тот же ZIP в тёмной теме](screens/releases/pack-0.3.6-dark.png) · [Проверка установленного окна](https://github.com/native-rs/pack/actions/runs/50987038912) | В меню «…» выбирается собственный акцент. ZIP и 7z создаются параллельно; это не обещание более быстрой распаковки, см. [сравнение](https://github.com/native-rs/pack/actions/runs/50986926640). Отдельный утверждённый макет Pack в Design не опубликован. |

## Захват и буфер обмена

| Компонент / выпуск | Как должно выглядеть | Что видно в этой версии | Что важно не перепутать |
| --- | --- | --- | --- |
| <a name="srez"></a>**Срез**<br>[0.1.30](https://github.com/native-rs/srez/releases/tag/v0.1.30) | Область захвата и инструменты рядом с выделением. [Стенд разметки](desktop.html#srez). | <a href="screens/releases/srez-0.1.30-settings.png"><img src="screens/releases/srez-0.1.30-settings.png" width="222" alt="Вкладка «Запись» в Срезе 0.1.30, фокус на 30 FPS"></a><br>[Проверка установленного окна](https://github.com/native-rs/srez/actions/runs/51536642594/job/159277878769) | Настройки сняты после обновления с 0.1.21 через native Setup. [Новый подписанный манифест](screens/releases/2026-12-24.md#srez-0130) относится к совместимости установщика, а не к редизайну. Кадр не показывает панель разметки и не доказывает плавность выделения на 4K. |
| <a name="clip"></a>**Clip**<br>[0.9.12](https://github.com/native-rs/clip/releases/tag/v0.9.12) | Поиск над историей, выделенная строка и читаемая миниатюра изображения. [Стенд](desktop.html#clip). | <a href="screens/releases/clip-0.9.12-history.png"><img src="screens/releases/clip-0.9.12-history.png" width="222" alt="История Clip с крупной миниатюрой"></a><br><a href="screens/releases/clip-0.9.12-images.png"><img src="screens/releases/clip-0.9.12-images.png" width="222" alt="Фильтр «Изображения»: вертикальный снимок и панорама видны целиком"></a><br>Контур окна, повторно снятый в 0.9.12: [светлая тема](screens/releases/clip-0.9.10-light-fringe.png) · [тёмная тема](screens/releases/clip-0.9.10-dark-fringe.png) (кадры побайтово совпадают с 0.9.10). | Исправления 0.9.10 повторно проверены: [пропорции, углы миниатюр и возврат исходного PNG](https://github.com/native-rs/clip/actions/runs/51547972636/job/159319837037). В 0.9.12 появился подписанный манифест, это не редизайн. [Сочетания и границы панели](screens/releases/2026-12-24.md#clip-0912) проверены на Windows Server 2025 x64. На ARM64 Windows 11 при 100% и 150% — установка и запуск, но системное окно перекрыло тест ещё до старта Clip: интерактивный Win+V и контур не проверены. |

## Управление и запуск

| Компонент / выпуск | Как должно выглядеть | Что видно в этой версии | Что важно не перепутать |
| --- | --- | --- | --- |
| <a name="hub"></a>**Hub**<br>[0.6.14](https://github.com/native-rs/hub/releases/tag/v0.6.14) | Каталог компонентов и действия с установленной версией. | <a href="https://github.com/native-rs/hub/blob/c94aa1c24f7e2d9b2a8c453c98652a970ceb97cd/docs/screenshots/hub-0.6.14.png"><img src="https://raw.githubusercontent.com/native-rs/hub/c94aa1c24f7e2d9b2a8c453c98652a970ceb97cd/docs/screenshots/hub-0.6.14.png" width="222" alt="Поиск Clip в каталоге Hub"></a><br>[Проверка](https://github.com/native-rs/hub/actions/runs/50644398611) | На кадре фильтр по Clip в установленном 0.6.14. Каталог выпуска не обещает автодобавление произвольного GitHub-репозитория. |
| <a name="shell"></a>**Shell**<br>[0.1.4](https://github.com/native-rs/shell/releases/tag/v0.1.4) | Необязательная панель и меню запуска рядом с обычным рабочим столом. | <a href="https://github.com/native-rs/shell/blob/974484da0a4c3868701185ed299d8a3d3cafb8aa/docs/screenshots/shell-0.1.4.png"><img src="https://raw.githubusercontent.com/native-rs/shell/974484da0a4c3868701185ed299d8a3d3cafb8aa/docs/screenshots/shell-0.1.4.png" width="222" alt="Поиск тестового ярлыка в установленном Shell с розовым выделением"></a><br>[Проверка обновления и окна](https://github.com/native-rs/shell/actions/runs/50987784523/job/157414793635) | Розовый — выбранный акцент Shell, не обязательный цвет. При повторном открытии список виден из памяти, после обновления сохраняется выбор. Эта версия не заменяет штатные Пуск, панель задач Explorer или оболочку входа в Windows. |
| <a name="run"></a>**Run**<br>[0.2.4](https://github.com/native-rs/run/releases/tag/v0.2.4) | Компактный поиск и запуск команд с клавиатуры. | <a href="screens/releases/run-0.2.4-search.png"><img src="screens/releases/run-0.2.4-search.png" width="222" alt="Выделенный поисковый запрос и сообщение «Ничего не найдено» в Run"></a><br>[Проверка установленного окна](https://github.com/native-rs/run/actions/runs/51353490220/job/158654896589) | Это фрагмент окна после установки через native Setup. Тестовый запрос не находит команд; бирюзовый цвет выделения задан в настройках. Кадр не показывает весь список действий и не подтверждает замену Win+R. |

## Отдельные Peek, Find и Disk

Каждый устанавливается без Path и Shell. [Комплект 0.1.3](https://github.com/native-rs/path/releases/tag/light-v0.3.8) читает общие настройки темы, плотности и материала, а для цвета — свой акцент. Кадры сняты после обновления с 0.1.2; SHA-256 трёх проверенных установщиков совпадают с [публичными файлами](https://github.com/native-rs/path/actions/runs/51001771250/job/157456341510). [Проверка окон и прямых обновлений с 0.1.0 и 0.1.2](https://github.com/native-rs/path/actions/runs/50999093302). Отдельных утверждённых макетов этих окон в Design нет.

| Компонент / выпуск | Как должно выглядеть | Что видно в этой версии | Что важно не перепутать |
| --- | --- | --- | --- |
| <a name="peek"></a>**Peek**<br>[0.1.3](https://github.com/native-rs/path/releases/tag/light-v0.3.8) | Просмотр содержимого одного файла. | <a href="screens/releases/peek-0.1.3.png"><img src="screens/releases/peek-0.1.3.png" width="222" alt="Кириллица из файла UTF-16LE в установленном Peek"></a> | Снят самостоятельный Peek, не встроенная панель Path. Проверены UTF-8 и оба порядка байтов UTF-16 с BOM; двоичный файл не выдаётся за текст. |
| <a name="find"></a>**Find**<br>[0.1.3](https://github.com/native-rs/path/releases/tag/light-v0.3.8) | Строка запроса и список найденных файлов. | <a href="screens/releases/find-0.1.3.png"><img src="screens/releases/find-0.1.3.png" width="222" alt="Точное совпадение в первой строке Find"></a> | Точное имя найдено при более чем 5 000 совпадений; проверена смена запроса. Это не сравнение скорости индексации с Проводником. |
| <a name="disk"></a>**Disk**<br>[0.1.3](https://github.com/native-rs/path/releases/tag/light-v0.3.8) | Размеры папок появляются по мере обхода. | <a href="screens/releases/disk-0.1.3.png"><img src="screens/releases/disk-0.1.3.png" width="222" alt="Первая папка с готовым размером в отдельном Disk"></a> | Снят первый готовый размер, когда общий обход ещё не завершён. Остановка и повторное сканирование проверены отдельно. Это список Disk, не карта пространства встроенного Path. |

## <a name="setup"></a>Установщик

**Native-установщик Path 0.3.76.** Первый кадр показывает чистую установку, второй — обновление 0.3.75 без сброса настроек. Это один и тот же EXE: [кадры и сборка](https://github.com/native-rs/path/actions/runs/50641782058), [публичный файл](https://github.com/native-rs/path/releases/tag/v0.3.76), SHA-256 `d3f915944980b272aca05be34d0b5159d2db07a31aeedb356dccc80c61dcfe94`.

| Чистая установка | Обновление |
| --- | --- |
| [![Установить Path 0.3.76](screens/releases/path-0.3.76-setup.png)](screens/releases/path-0.3.76-setup.png) | [![Обновить Path с 0.3.75 до 0.3.76](screens/releases/path-0.3.76-upgrade.png)](screens/releases/path-0.3.76-upgrade.png) |

Этот кадр не распространяется автоматически на другие семейства: у [Среза 0.1.30](https://github.com/native-rs/srez/releases/tag/v0.1.30) есть MSI, обычный Setup и native Setup для Hub. [Кадры Среза от 12 декабря](audit-2026-12-12.md#срез) показывают прежний мастер. По одному кадру Path нельзя сертифицировать рамку и углы всех мастеров в Windows 11.

## Запланированные компоненты

- **Ctrl и Shift**: в [Ctrl Releases](https://github.com/native-rs/ctrl/releases) и [Shift Releases](https://github.com/native-rs/shift/releases) нет опубликованной версии. Иконка или баннер не равны существующему окну. Design, SDK, Bridge и Benchmarks не являются самостоятельными пользовательскими окнами из этой таблицы.

## Где искать макеты

В [настольном стенде](desktop.html) опубликованы **только** Flow, Clip и Срез. Скачайте HTML кнопкой **Download raw file** и откройте локально: вкладки выбирают приложение и тему. Для Flow порядок раскрытия смотрите в строке релиза выше. [Правила и состояния](desktop.md) и [общие контролы Path](../tokens/CONTROLS.md) не заменяют эталон конкретного окна. Для Pack, Hub, Shell, Run и установщика отдельно утверждённый финальный макет в этом репозитории не опубликован. Это пробел документации, а не свидетельство, что дизайна или приложения нет.

## Как обновить страницу при выпуске

1. Откройте **публичный тег продукта** и сверьте название и семейство установщика. Не подставляйте версию из main, баннера или имени Preview-файла.
2. Снимите тот же сценарий, что в макете, на демонстрационных данных. Пометьте версию, ОС, тему и способ запуска: установленный пакет, exe из CI или HTML-стенд. Кадр другого релиза оставьте только с его номером. Не публикуйте содержимое личного буфера, папок или рабочего стола.
3. Сохраните PNG в репозитории, дайте ссылку на файл в конкретном коммите и рядом на прогон, где снято окно. Временный архив GitHub Actions может истечь или потребовать входа. Успешная установка не доказывает внешний вид, а Windows Server не заменяет проверку на Windows 11.
4. Обновите строку и README продукта. Если утверждённой пары пока нет, укажите, чего не хватает: оригинала макета, конкретного состояния, темы или кадра из релиза. Не ставьте «соответствует 1:1» по одному кадру.
