# РОСЭЛ · Световые сувениры

**Два брелока и настольная модель на складских компонентах.** Нажмите и удерживайте кнопку, чтобы запустить подсветку. Отпустите её, и контакты разомкнут питание схемы подсветки.

[Презентация C8](ROSEL_C8/OPK/ROSEL_C8_OPK_200.pdf) · [Презентация A8 и B8](docs/opk/ROSEL_A8_B8_OPK_200.pdf) · [Размеры для печати 1:1](docs/ROSEL_1to1.pdf) · [Схемы и Gerber](#платы-и-файлы) · [Смета на 200 штук](#партия-200-штук) · [Скачать весь проект](https://github.com/v707ot/ROSEL/archive/refs/heads/main.zip)

## C8 · Батарейка и логика без прошивки

![Две фазы подсветки C8, слева направо Пульс, Орбита и Спектр](ROSEL_C8/Views/effects.gif)

**[Серия C8](ROSEL_C8/README.md)** работает от CR2032. Один SN74HC14DR переключает две группы огней. У «Пульса» поочерёдно горят две половины, у «Орбиты» огоньки смещаются на один шаг, у «Спектра» меняются местами две тройки граней. Темп и яркость на анимации условные.

[Интерактивная 3D-модель](ROSEL_C8/Models/ROSEL_C8_3D.html) · [Схема](ROSEL_C8/Pulse/Schematic.pdf) · [КД на 27 листах](ROSEL_C8/KD/ROSEL_C8_KD.pdf) · [Расчёт партии](ROSEL_C8/OPK/ROSEL_C8_Cost.html)

## A8 и B8 · Программируемые эффекты

![Шесть моделей РОСЭЛ. Сверху аккумуляторная серия A8, снизу батарейная B8. Слева направо Пульс, Орбита, Спектр](docs/images/ROSEL_A8_B8.png)

Верхний ряд — **[A8 с USB-C](ROSEL_A8/README.md)**. Нижний ряд — **[B8 на батарейке](ROSEL_B8/README.md)**. На изображениях показаны 3D-модели. Обе серии подготовлены для опытной сборки и проверки.

### Световые эффекты A8 и B8

![Моделирование световых эффектов Пульса, Орбиты и Спектра по группам выходов ATtiny13](docs/images/effects.gif)

| Модель | Что видно при нажатии | Светодиоды | Шаг на B8 |
|---|---|---:|---:|
| Пульс | Поочерёдно зажигаются четыре группы по углам брелока | 16 | [8,000 мм](ROSEL_B8/Pulse/QA/Pitch.csv) |
| Орбита | Световой сектор из пяти диодов движется по кругу | 20 | [6,583 мм](ROSEL_B8/Orbit/QA/Pitch.csv) |
| Спектр | Яркость плавно переходит от одного сектора к следующему | 24 | [5,563 мм](ROSEL_B8/Spectrum/QA/Pitch.csv) |

В анимации показана последовательность групп в замедленном темпе. У B8 и C8 расстояние между центрами соседних светодиодов одинаково по всему контуру, включая переходы через углы. У A8 сверху оставлено место под USB-C и два дополнительных индикатора заряда.

### Шелкография

![Увеличенные фрагменты обратной стороны. Импульсы, радиоволны, микросхемы](docs/images/silk.png)

На лицевой стороне увеличены знак и надпись «РОСЭЛ». На обороте вдоль крышки идёт надпись **«ХОЛДИНГ РОСЭЛ»**. У «Пульса» её обрамляют импульсы, у «Орбиты» — радиоволны, у «Спектра» — микросхемы. Рисунки выполнены в слоях шелкографии KiCad и включены в Gerber.

| [Пульс](ROSEL_B8/Views/Pulse_back.png) | [Орбита](ROSEL_B8/Views/Orbit_back.png) | [Спектр](ROSEL_B8/Views/Spectrum_back.png) |
|:---:|:---:|:---:|
| ![Оборот Пульса](ROSEL_B8/Views/Pulse_back.png) | ![Оборот Орбиты](ROSEL_B8/Views/Orbit_back.png) | ![Оборот Спектра](ROSEL_B8/Views/Spectrum_back.png) |

## Платы и файлы

Откройте проект в **KiCad 10** из распакованного каталога. Локальные библиотеки и STEP компонентов лежат рядом с проектом. Ссылки в таблице ведут на исходники, принципиальные схемы, цветные сборки и отдельные архивы для расчёта опытных плат.

| Серия и модель | Размер платы, мм | Маска | Электрическая схема | 3D | Резонит |
|---|---:|---|---|---|---|
| [C8 · Пульс](ROSEL_C8/Pulse/) | 45 × 33 | Красная | [Э3](ROSEL_C8/Pulse/Schematic.pdf) · [KiCad](ROSEL_C8/Pulse/Pulse.kicad_sch) | [GLB](ROSEL_C8/Models/GLB/Pulse_C8.glb) · [STEP](ROSEL_C8/Pulse/Assembly/Pulse.step) | [ZIP](ROSEL_C8/Pulse/Pulse_Rezonit_PILOT.zip) · [Параметры](ROSEL_C8/Pulse/Order.md) |
| [C8 · Орбита](ROSEL_C8/Orbit/) | Ø44,8 | Зелёная | [Э3](ROSEL_C8/Orbit/Schematic.pdf) · [KiCad](ROSEL_C8/Orbit/Orbit.kicad_sch) | [GLB](ROSEL_C8/Models/GLB/Orbit_C8.glb) · [STEP](ROSEL_C8/Orbit/Assembly/Orbit.step) | [ZIP](ROSEL_C8/Orbit/Orbit_Rezonit_PILOT.zip) · [Параметры](ROSEL_C8/Orbit/Order.md) |
| [C8 · Спектр](ROSEL_C8/Spectrum/) | 49 × 43,01 | Синяя | [Э3](ROSEL_C8/Spectrum/Schematic.pdf) · [KiCad](ROSEL_C8/Spectrum/Spectrum.kicad_sch) | [GLB](ROSEL_C8/Models/GLB/Spectrum_C8.glb) · [STEP](ROSEL_C8/Spectrum/Assembly/Spectrum.step) | [ZIP](ROSEL_C8/Spectrum/Spectrum_Rezonit_PILOT.zip) · [Параметры](ROSEL_C8/Spectrum/Order.md) |
| [B8 · Пульс](ROSEL_B8/Pulse/) | 45 × 33 | Красная | [Э3](ROSEL_B8/Pulse/Schematic.pdf) · [KiCad](ROSEL_B8/Pulse/Pulse.kicad_sch) | [GLB](ROSEL_B8/Models/Pulse_B8.glb) · [STEP](ROSEL_B8/Pulse/Assembly/Pulse.step) | [ZIP](ROSEL_B8/Pulse/Pulse_Rezonit_PILOT.zip) · [Параметры](ROSEL_B8/Pulse/Order.md) |
| [B8 · Орбита](ROSEL_B8/Orbit/) | Ø44,8 | Зелёная | [Э3](ROSEL_B8/Orbit/Schematic.pdf) · [KiCad](ROSEL_B8/Orbit/Orbit.kicad_sch) | [GLB](ROSEL_B8/Models/Orbit_B8.glb) · [STEP](ROSEL_B8/Orbit/Assembly/Orbit.step) | [ZIP](ROSEL_B8/Orbit/Orbit_Rezonit_PILOT.zip) · [Параметры](ROSEL_B8/Orbit/Order.md) |
| [B8 · Спектр](ROSEL_B8/Spectrum/) | 49 × 43,01 | Синяя | [Э3](ROSEL_B8/Spectrum/Schematic.pdf) · [KiCad](ROSEL_B8/Spectrum/Spectrum.kicad_sch) | [GLB](ROSEL_B8/Models/Spectrum_B8.glb) · [STEP](ROSEL_B8/Spectrum/Assembly/Spectrum.step) | [ZIP](ROSEL_B8/Spectrum/Spectrum_Rezonit_PILOT.zip) · [Параметры](ROSEL_B8/Spectrum/Order.md) |
| [A8 · Пульс](ROSEL_A8/Pulse/) | 49 × 37,6 | Синяя | [Э3](ROSEL_A8/Pulse/Schematic.pdf) · [KiCad](ROSEL_A8/Pulse/Pulse.kicad_sch) | [GLB](ROSEL_A8/Models/Pulse_A8.glb) · [STEP](ROSEL_A8/Pulse/Assembly/Pulse.step) | [ZIP](ROSEL_A8/Pulse/Pulse_Rezonit_PILOT.zip) · [Параметры](ROSEL_A8/Pulse/Order.md) |
| [A8 · Орбита](ROSEL_A8/Orbit/) | Ø46 | Красная | [Э3](ROSEL_A8/Orbit/Schematic.pdf) · [KiCad](ROSEL_A8/Orbit/Orbit.kicad_sch) | [GLB](ROSEL_A8/Models/Orbit_A8.glb) · [STEP](ROSEL_A8/Orbit/Assembly/Orbit.step) | [ZIP](ROSEL_A8/Orbit/Orbit_Rezonit_PILOT.zip) · [Параметры](ROSEL_A8/Orbit/Order.md) |
| [A8 · Спектр](ROSEL_A8/Spectrum/) | 51,88 × 45,51 | Зелёная | [Э3](ROSEL_A8/Spectrum/Schematic.pdf) · [KiCad](ROSEL_A8/Spectrum/Spectrum.kicad_sch) | [GLB](ROSEL_A8/Models/Spectrum_A8.glb) · [STEP](ROSEL_A8/Spectrum/Assembly/Spectrum.step) | [ZIP](ROSEL_A8/Spectrum/Spectrum_Rezonit_PILOT.zip) · [Параметры](ROSEL_A8/Spectrum/Order.md) |

[**Вращать модели C8**](ROSEL_C8/Models/ROSEL_C8_3D.html) · [**Вращать модели B8**](ROSEL_B8/Models/ROSEL_B8_3D.html) · [**Вращать модели A8**](ROSEL_A8/Models/ROSEL_A8_3D.html)

Скачайте HTML кнопкой **Download raw file** и откройте в современном браузере. Внутри — три модели каждой серии, вид со снятой крышкой, голая плата и демонстрация подсветки. Для сравнения с настоящей связкой ключей распечатайте [лист A4](docs/ROSEL_1to1.pdf) при масштабе 100 %. Контрольный отрезок должен быть длиной 50 мм.

## Как устроена схема

Для B8 и C8 используется первичный элемент **CR2032**. В этих версиях нет USB-C и зарядного узла. На A8 установлен аккумулятор **LIR2032** с зарядным узлом TP4056 и цепью защиты. При подключении кабеля декоративная подсветка отключается. Кнопка SW1 размыкает питание световой части, цепь зарядки остаётся доступной.

<details>
<summary><b>Открыть схему «Пульса» C8 на SN74HC14DR</b></summary>

[![Принципиальная схема Пульса C8](ROSEL_C8/Views/Pulse_E3.png)](ROSEL_C8/Pulse/Schematic.pdf)

</details>

[![Принципиальная схема брелока Пульс B8](docs/images/Pulse_B8_E3.png)](ROSEL_B8/Pulse/Schematic.pdf)

<details>
<summary><b>Открыть схему «Пульса» A8 с зарядкой от USB-C</b></summary>

[![Принципиальная схема Пульса A8](docs/images/Pulse_A8_E3.png)](ROSEL_A8/Pulse/Schematic.pdf)

</details>

- **Управление C8.** При нажатии запускается генератор на первом инверторе с триггером Шмитта. Второй формирует противоположную фазу. Четыре оставшихся управляют светодиодами через индивидуальные резисторы 3,3 кОм.
- **Управление A8 и B8.** Кнопка KLS7-TS4407-1.5-180 высотой 1,5 мм без фиксации подаёт питание на ATtiny13-20SU. Четыре выхода управляют группами жёлтых KPT-2012SYC и зелёных KP-2012SGC. Для каждого диода предусмотрен свой резистор 1,5 кОм.
- **Сборка.** Элемент с заводскими приваренными выводами размещён в окне Ø21,2 мм. Со стороны компонентов установлен изолирующий диск, сзади — [крышка](ROSEL_B8/Case/Cap.step). [Вид без крышки](ROSEL_B8/Views/Pulse_open.png) · [Посадка элемента](ROSEL_B8/Case/BT1_fit.pdf).
- **Прошивка.** В папках Firmware серий A8 и B8 находятся ASM, HEX и результат проверки последовательности выходов. [Пульс](ROSEL_B8/Pulse/Firmware/) · [Орбита](ROSEL_B8/Orbit/Firmware/) · [Спектр](ROSEL_B8/Spectrum/Firmware/).

## Партия 200 штук

Расчёт для одной серии из 100 «Пульсов», 60 «Орбит» и 40 «Спектров». Три столбца показывают альтернативные бюджеты.

| Показатель | C8 · без МК | B8 · батарейка | A8 · аккумулятор |
|---|---:|---:|---:|
| Закупки с резервом 12 % | 96 194 ₽ | 95 888 ₽ | 159 206 ₽ |
| Трудоёмкость | 103 ч | 106 ч 20 мин | 123 ч |
| Работа по 1 200 ₽/ч | 123 600 ₽ | 127 600 ₽ | 147 600 ₽ |
| **Итого за 200 изделий** | **219 794 ₽** | **223 488 ₽** | **306 806 ₽** |
| В среднем за штуку | 1 099 ₽ | 1 117 ₽ | 1 534 ₽ |
| Пересчёт в браузере | [Калькулятор C8](ROSEL_C8/OPK/ROSEL_C8_Cost.html) | [Калькулятор B8](ROSEL_B8/OPK/ROSEL_B8_Cost.html) | [Калькулятор A8](ROSEL_A8/OPK/ROSEL_A8_Cost.html) |
| Потребность в материалах | [BOM C8](ROSEL_C8/BOM_200_C8.csv) | [BOM B8](ROSEL_B8/BOM_200_B8.csv) | [BOM A8](ROSEL_A8/BOM_200_A8.csv) |
| Комплект КД для нормоконтроля | [C8 · 27 листов](ROSEL_C8/KD/ROSEL_C8_KD.pdf) | [B8 · 27 листов](ROSEL_B8/KD/ROSEL_B8_KD.pdf) | [A8 · 27 листов](ROSEL_A8/KD/ROSEL_A8_KD.pdf) |

Для B8 нужно на 306 ₽ меньше закупок, чем для C8. Если исключение прошивки сэкономит минуту на изделии, общие затраты на C8 будут ниже на **3 694 ₽** за партию. При том же времени сборки и контроля, что у B8, партия C8 обойдётся в **223 794 ₽**.

На 200 изделий любой серии потребуется 3 760 светодиодов подсветки. Для C8 берём со склада 200 SN74HC14DR, для A8 или B8 — 200 ATtiny13-20SU. В A8 дополнительно используются 400 индикаторов заряда и 600 транзисторов.

Цены и трудоёмкость предварительные. Складские компоненты приняты с нулевой закупочной стоимостью. Разработка, образцы, испытания и сбыт в смету не включены. Отдельно запросите цену на раскрой и разные цвета маски. Цвет указывается в заказе по [палитре Резонита](https://www.rezonit.ru/pcb/odnostoronnie-i-dvustoronnie/serial/). Оттенки на рендерах ориентировочные.

## Проверки перед изготовлением

На всех девяти платах в KiCad 10.0.8 получены нулевые результаты ERC, DRC, разрывов соединений и расхождений схемы с платой в рамках настроенных проверок. В папках QA сохранены отчёты, включая перечень отключённых проверок. В каждой серии есть SHA256SUMS для контроля файлов.

**Статус — опытная редакция.** До заказа тиража нужно проверить чертёж элемента с выводами, посадку кнопки и крышки, изоляцию, удержание элемента, ток выходов и яркость. Для A8 дополнительно проверить реальный ток заряда, нагрев и работу защиты на образце. Первичные элементы CR2032 не заряжать. Паять только заводские выводы. Подробные условия сборки и проверки приведены в [описании C8](ROSEL_C8/README.md), [описании B8](ROSEL_B8/README.md) и [описании A8](ROSEL_A8/README.md).
