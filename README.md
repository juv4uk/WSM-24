<!-- vyshnia-logo -->
<h5 align="center"><samp>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;,-.&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;/&nbsp;&nbsp;,'&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;/&nbsp;&nbsp;/&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;.--'.-'&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;/&nbsp;&nbsp;.&nbsp;&nbsp;\&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|&nbsp;&nbsp;'&nbsp;.&nbsp;&nbsp;|&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;\&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;/&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`---'&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br>
&nbsp;.-~~~~~~~~~~~~~~~~~~~~~-.<br>
&nbsp;(&nbsp;&nbsp;~&nbsp;&nbsp;~&nbsp;&nbsp;~&nbsp;&nbsp;~&nbsp;&nbsp;~&nbsp;&nbsp;~&nbsp;&nbsp;~&nbsp;&nbsp;)<br>
&nbsp;`-.__.-~~-.__.-~~-.__.--'<br>
&nbsp;|&nbsp;&nbsp;*&nbsp;&nbsp;.&nbsp;&nbsp;*&nbsp;&nbsp;.&nbsp;&nbsp;*&nbsp;&nbsp;.&nbsp;&nbsp;*&nbsp;&nbsp;|<br>
&nbsp;|=======================|<br>
&nbsp;|&nbsp;&nbsp;.&nbsp;&nbsp;*&nbsp;&nbsp;.&nbsp;&nbsp;*&nbsp;&nbsp;.&nbsp;&nbsp;*&nbsp;&nbsp;.&nbsp;&nbsp;|<br>
&nbsp;|_______________________|
</samp></h5>

# WSM-24

**Watch dial as world map. Циферблат як карта світу.**

Азимутальна полярна проєкція Землі з Південним полюсом у центрі,
накладена на **24-годинну шкалу**: 24 години = 360° = довготи.
Годинник працює як модель добового обертання Землі — навігаційний
прилад, а не просто індикатор часу.

> «Ласкаво просимо на борт космічного корабля „Земля“.
> WSM — навігаційний прилад для екіпажу.»

## Концепція

- **24h, не 12h** — повний оберт Землі на циферблаті;
- **Південь у центрі, Гринвіч знизу** — свідомий вибір проти конвенції;
- карта сама є шкалою довгот: подивився на годинник — побачив,
  де зараз сонце, який часовий пояс, де найближчі материки;
- вночі шкала читається проти зоряного неба (зоряний час);
- аналема на цій проєкції утворює криву **брахманда** (brahmāṇḍa,
  «космічне яйце») — власна назва, див. [docs/kinship.md](docs/kinship.md);
- аналогові обчислення: прилад + людський мозок, жодної магії.

## Статус

**PROTOTYPE / ARCHIVAL.** Код у `src/` — це чесна витяжка робочих
ітерацій з дослідницької розмови (див. [docs/provenance.md](docs/provenance.md)),
дві генерації:

- `src/brahmanda/` — проєкція екліптики на південну полярну карту;
- `src/egg/` — порівняння форми проєкції з реальними контурами яєць
  (база EPE, 2221 контур).

Код не зібраний у робочий проєкт і містить відомі недоліки,
описані в provenance. Це архів походження, не реліз.

## Структура

```
deps.edn            # Clojure CLI deps (src + resources)
src/brahmanda/      # екліптика на південній полярній проєкції
src/egg/            # форма проєкції vs форма яйця
docs/kinship.md     # таблиця структурної спорідненості, квінта 3:2
docs/provenance.md  # звідки код, що відомо про його стан
docs/related-research.md # мапа всіх розмов проєкту (механізми, дата, дані)
```

## Ліцензія · ВОЛЬНІСТЬ

Канонічний текст у [LICENSE](LICENSE) — п'ять речень ВОЛЬНОСТІ. Він визначає етичний принцип вільного користування, вивчення, зміни й творення нового, пам'ятання про волю іншого, недопущення влади над наступниками та прагнення залишати більше можливостей і менше залежності.

**Наша оригінальна робота — під ВОЛЬНІСТЮ; чужа робота — під її власною ліцензією.** Upstream, форки, дзеркала, імпортовані дерева, бібліотеки, залежності, сторонні тексти, дані, моделі й медіа зберігають свої LICENSE, COPYING, NOTICE, SPDX, copyright та атрибуцію. Сам факт розміщення в нашому репозиторії не змінює походження.

Переваги ВОЛЬНОСТІ — людяний короткий текст, низький поріг розуміння, зрозуміла свобода досліджувати й творити, взаємність, рівність автора й отримувача перед принципом та орієнтир на свободу наступників без залежності. Це переваги задуму, а не додаткові юридичні умови. Не приписуйте п'яти реченням окремих положень про комерційність, розповсюдження, субліцензування, патенти, copyleft, гарантії, відповідальність, припинення чи сумісність з іншими ліцензіями.

Повна політика для агентів, точні межі авторського внеску, змішані репозиторії та чесні правові обмеження: [VOLNOST-POLICY.md](https://github.com/juv4uk/pravda/blob/master/VOLNOST-POLICY.md).


## Ліцензія та походження

Оригінальний авторський внесок цього репозиторію, на який автор має права, — під **ВОЛЬНІСТЮ** ([LICENSE](LICENSE)). Чужі матеріали — upstream-код, форки, vendor, submodule, SDK, бібліотеки, залежності, дані, моделі, медіа та інші запозичення — зберігають власні ліцензії, copyright, attribution і NOTICE. Кореневий LICENSE не перелицензовує автоматично все дерево.

Переваги ВОЛЬНОСТІ: свобода користування, вивчення, зміни й творення нового; взаємність волі; симетрія автора й користувача; відмова від панування над наступником; більше можливостей і менше залежності; короткий людський текст. Це етичні цінності, а не додаткові юридичні гарантії.

Не називай ВОЛЬНІСТЬ MIT/GPL/Apache, copyleft, public domain, OSI-approved або стандартним SPDX ID. Не домислюй патентні права, attribution obligations, warranties, liability, termination, sublicensing, source disclosure, share-alike чи галузеві заборони. Архівні VEPL/HFL-чернетки не є чинними. Не змінюй LICENSE/VOLNOST.md без прямого рішення власника.



Повні правила: [єдина політика ВОЛЬНОСТІ та авторства](https://github.com/juv4uk/ecosystem/blob/master/docs/policy/VOLNOST-AND-AUTHORSHIP.md).
