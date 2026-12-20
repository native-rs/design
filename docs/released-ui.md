# Как выглядят приложения native.

Здесь сверяют окно, которое проектируют, с окном, которое действительно получает пользователь. **Path задаёт визуальную систему.** Снимок приложения показывает реализованный сценарий, а не утверждает весь макет. Нажмите на миниатюру, чтобы открыть полный кадр.

**Проверено 20 декабря 2026 года.** Ссылки на версии закреплены за тегами. Для текущей загрузки используйте Releases соответствующего приложения; Peek, Find и Disk публикуются отдельным комплектом, не в Latest основного Path.

## Файлы и передача

| Компонент / выпуск | Как должно выглядеть | Что видно в этой версии | Что важно не перепутать |
| --- | --- | --- | --- |
| <a name="path"></a>**Path**<br>[0.3.76](https://github.com/native-rs/path/releases/tag/v0.3.76) | Файловый менеджер: дерево, адрес и рабочая область. Эталон общих контролов; его не надо переделывать под другие приложения. | <a href="screens/releases/path-0.3.76-window.png"><img src="screens/releases/path-0.3.76-window.png" width="222" alt="Главное окно Path"></a><br>[Встроенная карта](screens/releases/path-0.3.76-disk-map.png)<br>[Проверка](https://github.com/native-rs/path/actions/runs/50644451859) | [Общие элементы](../tokens/CONTROLS.md). Встроенная карта показана для случая, когда отдельный Disk не установлен. Это не снимок отдельного Disk. |
| <a name="flow"></a>**Flow**<br>[0.3.7](https://github.com/native-rs/flow/releases/tag/v0.3.7) | Тонкая полоса → график скорости на её месте → очередь под графиком. Пауза и отмена доступны в компактном окне. | <a href="https://github.com/native-rs/flow/blob/57cd74d7f3410a8f5d279cf52ce18b65c125d8d2/docs/releases/0.3.7/compact.png"><img src="https://raw.githubusercontent.com/native-rs/flow/57cd74d7f3410a8f5d279cf52ce18b65c125d8d2/docs/releases/0.3.7/compact.png" width="222" alt="Полоса передачи"></a><br><a href="https://github.com/native-rs/flow/blob/57cd74d7f3410a8f5d279cf52ce18b65c125d8d2/docs/releases/0.3.7/details.png"><img src="https://raw.githubusercontent.com/native-rs/flow/57cd74d7f3410a8f5d279cf52ce18b65c125d8d2/docs/releases/0.3.7/details.png" width="222" alt="Та же передача после раскрытия графика"></a><br>[Проверка](https://github.com/native-rs/flow/actions/runs/50473156099) | [HTML-стенд](desktop.html#flow) сразу показывает график, не начальную полосу. Последовательность выше подтверждена [кодом 0.3.7](https://github.com/native-rs/flow/blob/v0.3.7/src/presentation.rs#L770-L815) и двумя кадрами. Ctrl+Q открывает полную очередь. **Крестик не оставляет копирование в фоне:** [обработчик останавливается](https://github.com/native-rs/flow/blob/v0.3.7/src/window.rs#L151-L155), задание сохраняется. Откройте Flow и нажмите [«Продолжить»](https://github.com/native-rs/flow/blob/v0.3.7/README.md#L16). |
| <a name="pack"></a>**Pack**<br>[0.3.5](https://github.com/native-rs/pack/releases/tag/v0.3.5) | Архив как папка: команды над таблицей, размеры в одной колонке, знак без плашки. | <a href="https://github.com/native-rs/pack/blob/cef7dd8533927f1da0ff253af9652e74094104e1/docs/releases/0.3.5/archive-light.png"><img src="https://raw.githubusercontent.com/native-rs/pack/cef7dd8533927f1da0ff253af9652e74094104e1/docs/releases/0.3.5/archive-light.png" width="222" alt="Открытый архив Pack"></a><br>[Тёмная тема](https://github.com/native-rs/pack/blob/cef7dd8533927f1da0ff253af9652e74094104e1/docs/releases/0.3.5/archive-dark.png)<br>[Проверка](https://github.com/native-rs/pack/actions/runs/50634232988) | Кадры показывают открытый ZIP в обеих темах. Отдельный утверждённый макет Pack в этом репозитории не опубликован. |

## Захват и буфер обмена

| Компонент / выпуск | Как должно выглядеть | Что видно в этой версии | Что важно не перепутать |
| --- | --- | --- | --- |
| <a name="srez"></a>**Срез**<br>[0.1.26](https://github.com/native-rs/srez/releases/tag/v0.1.26) | Область захвата и инструменты рядом с выделением. [Стенд разметки](desktop.html#srez). | <a href="https://github.com/native-rs/srez/blob/564d2e0b73e8fd8181d60571d8bacd059df07e3a/docs/ui/v0.1.26/settings.png"><img src="https://raw.githubusercontent.com/native-rs/srez/564d2e0b73e8fd8181d60571d8bacd059df07e3a/docs/ui/v0.1.26/settings.png" width="222" alt="Настройки Среза с клавиатурным фокусом"></a><br>[Проверка](https://github.com/native-rs/srez/actions/runs/50635189465) | Кадр подтверждает только настройки установленной 0.1.26 после обновления. Он не показывает панель разметки и не доказывает плавность выделения на 4K. |
| <a name="clip"></a>**Clip**<br>[0.9.8](https://github.com/native-rs/clip/releases/tag/v0.9.8) | Поиск над историей, выделенная строка, слева читаемая миниатюра, справа закрепление. [Стенд](desktop.html#clip). | <a href="https://github.com/native-rs/clip/blob/01adf746ec76add753d98b2fbd888bab78d13471/docs/ui/v0.9.8/history.png"><img src="https://raw.githubusercontent.com/native-rs/clip/01adf746ec76add753d98b2fbd888bab78d13471/docs/ui/v0.9.8/history.png" width="222" alt="История Clip с тестовыми записями"></a><br>[Проверка](https://github.com/native-rs/clip/actions/runs/50475085153) | Снимок получен из exe точного тега с демонстрационной историей, не после установки и не из личного буфера. [Исторический кадр 0.9.3](https://github.com/native-rs/clip/blob/90470985795ab6794f790d7adddc99c780364c2d/docs/history.png) не показывает 0.9.8. |

## Управление и запуск

| Компонент / выпуск | Как должно выглядеть | Что видно в этой версии | Что важно не перепутать |
| --- | --- | --- | --- |
| <a name="hub"></a>**Hub**<br>[0.6.14](https://github.com/native-rs/hub/releases/tag/v0.6.14) | Каталог компонентов и действия с установленной версией. | <a href="https://github.com/native-rs/hub/blob/c94aa1c24f7e2d9b2a8c453c98652a970ceb97cd/docs/screenshots/hub-0.6.14.png"><img src="https://raw.githubusercontent.com/native-rs/hub/c94aa1c24f7e2d9b2a8c453c98652a970ceb97cd/docs/screenshots/hub-0.6.14.png" width="222" alt="Поиск Clip в каталоге Hub"></a><br>[Проверка](https://github.com/native-rs/hub/actions/runs/50644398611) | На кадре фильтр по Clip в установленном 0.6.14. Каталог выпуска не обещает автодобавление произвольного GitHub-репозитория. |
| <a name="shell"></a>**Shell**<br>[0.1.3](https://github.com/native-rs/shell/releases/tag/v0.1.3) | Своя панель и меню запуска поверх обычного рабочего стола; Shell необязателен. | <a href="https://github.com/native-rs/shell/blob/fde4efb0afef6ec50af179e86ff28bbf2badaf3a/docs/screenshots/shell-0.1.3.png"><img src="https://raw.githubusercontent.com/native-rs/shell/fde4efb0afef6ec50af179e86ff28bbf2badaf3a/docs/screenshots/shell-0.1.3.png" width="222" alt="Запуск приложений в Shell"></a><br>[Проверка](https://github.com/native-rs/shell/actions/runs/50631504228) | На кадре поиск по тестовым ярлыкам. Проверенный установщик совпал по SHA-256 с опубликованным. Системные Пуск, Explorer и вход в Windows этот выпуск не заменяет. |
| <a name="run"></a>**Run**<br>[0.2.3](https://github.com/native-rs/run/releases/tag/v0.2.3) | Компактный поиск и запуск команд с клавиатуры. | <a href="https://github.com/native-rs/run/blob/94eb9c0b37efa76c23c1a000b741460872a0a9c8/docs/screenshots/run-0.2.3.png"><img src="https://raw.githubusercontent.com/native-rs/run/94eb9c0b37efa76c23c1a000b741460872a0a9c8/docs/screenshots/run-0.2.3.png" width="222" alt="Окно запуска Run"></a><br>[Проверка](https://github.com/native-rs/run/actions/runs/50471103051) | На кадре начальное окно из CI коммита v0.2.3 (другое семейство установщика); это не кадр после запуска публичного native Setup и не глобальная замена Win+R. |

## Отдельные Peek, Find и Disk

Каждый устанавливается без Path и Shell. Три установщика [0.1.2](https://github.com/native-rs/path/releases/tag/light-v0.3.7) опубликованы в одном обычном выпуске. Кадры сняты с установленных кандидатов, чьи контрольные суммы совпали с опубликованными файлами. Отдельных утверждённых макетов для этих трёх окон в Design не опубликовано.

| Компонент / выпуск | Как должно выглядеть | Что видно в этой версии | Что важно не перепутать |
| --- | --- | --- | --- |
| <a name="peek"></a>**Peek**<br>[0.1.2](https://github.com/native-rs/path/releases/tag/light-v0.3.7) | Просмотр содержимого одного файла. | <a href="screens/releases/peek-0.1.2.png"><img src="screens/releases/peek-0.1.2.png" width="222" alt="Предпросмотр текстового файла"></a><br>[Проверка](https://github.com/native-rs/sdk/actions/runs/50471409323) | Кадр: кириллица в тестовом файле UTF-16LE. Не окно предпросмотра, встроенное в Path. |
| <a name="find"></a>**Find**<br>[0.1.2](https://github.com/native-rs/path/releases/tag/light-v0.3.7) | Поиск файлов, строка запроса и список результатов. | <a href="screens/releases/find-0.1.2.png"><img src="screens/releases/find-0.1.2.png" width="222" alt="Поиск с точным совпадением"></a><br>[Проверка](https://github.com/native-rs/sdk/actions/runs/50471409323) | Кадр: точное совпадение в начале списка при числе результатов больше 5 000. |
| <a name="disk"></a>**Disk**<br>[0.1.2](https://github.com/native-rs/path/releases/tag/light-v0.3.7) | Размеры папок появляются по мере обхода. | <a href="screens/releases/disk-0.1.2.png"><img src="screens/releases/disk-0.1.2.png" width="222" alt="Размеры папок в отдельном Disk"></a><br>[Проверка](https://github.com/native-rs/sdk/actions/runs/50471409323) | Кадр: первый готовый размер в списке. Самостоятельный Disk не следует перерисовывать по снимку карты Path. |

## <a name="setup"></a>Установщик

**Native-установщик Path 0.3.76.** Первый кадр показывает чистую установку, второй — обновление 0.3.75 без сброса настроек. Это один и тот же EXE: [кадры и сборка](https://github.com/native-rs/path/actions/runs/50641782058), [публичный файл](https://github.com/native-rs/path/releases/tag/v0.3.76), SHA-256 `d3f915944980b272aca05be34d0b5159d2db07a31aeedb356dccc80c61dcfe94`.

| Чистая установка | Обновление |
| --- | --- |
| [![Установить Path 0.3.76](screens/releases/path-0.3.76-setup.png)](screens/releases/path-0.3.76-setup.png) | [![Обновить Path с 0.3.75 до 0.3.76](screens/releases/path-0.3.76-upgrade.png)](screens/releases/path-0.3.76-upgrade.png) |

Этот кадр не распространяется автоматически на другие семейства: у Среза 0.1.26 есть MSI, обычный Setup и native Setup для Hub. [Кадры Среза от 12 декабря](audit-2026-12-12.md#срез) показывают прежний мастер. По одному кадру Path нельзя сертифицировать рамку и углы всех мастеров в Windows 11.

## Запланированные компоненты

- **Ctrl и Shift**: в [Ctrl Releases](https://github.com/native-rs/ctrl/releases) и [Shift Releases](https://github.com/native-rs/shift/releases) нет опубликованной версии. Иконка или баннер не равны существующему окну. Design, SDK, Bridge и Benchmarks не являются самостоятельными пользовательскими окнами из этой таблицы.

## Где искать макеты

В [настольном стенде](desktop.html) опубликованы **только** Flow, Clip и Срез. Скачайте HTML кнопкой **Download raw file** и откройте локально: вкладки выбирают приложение и тему. Для Flow порядок раскрытия смотрите в строке релиза выше. [Правила и состояния](desktop.md) и [общие контролы Path](../tokens/CONTROLS.md) не заменяют эталон конкретного окна. Для Pack, Hub, Shell, Run и установщика отдельно утверждённый финальный макет в этом репозитории не опубликован. Это пробел документации, а не свидетельство, что дизайна или приложения нет.

## Как обновить страницу при выпуске

1. Откройте **публичный тег продукта** и сверьте название и семейство установщика. Не подставляйте версию из main, баннера или имени Preview-файла.
2. Снимите тот же сценарий, что в макете, на демонстрационных данных. Пометьте версию, ОС, тему и способ запуска: установленный пакет, exe из CI или HTML-стенд. Кадр другого релиза оставьте только с его номером. Не публикуйте содержимое личного буфера, папок или рабочего стола.
3. Сохраните PNG в репозитории, дайте ссылку на файл в конкретном коммите и рядом на прогон, где снято окно. Временный архив GitHub Actions может истечь или потребовать входа. Успешная установка не доказывает внешний вид, а Windows Server не заменяет проверку на Windows 11.
4. Обновите строку и README продукта. Если утверждённой пары пока нет, укажите, чего не хватает: оригинала макета, конкретного состояния, темы или кадра из релиза. Не ставьте «соответствует 1:1» по одному кадру.
