# Грамота · Hramota

Приватний офлайн-офіс для Android: документи, таблиці, презентації, PDF і книги. Українська та англійська. Безкоштовно, без реклами й акаунтів. Потрібен Android 12 або новіший.

> **Статус: розробка.** Ще немає версії для людей. Відгуки й помилки: [Issues](../../issues).

## Особливості

- 🔒 **Приватність.** Дозволу на інтернет немає, Грамота бачить лише файли, які ви відкрили самі, хмарну копію вимкнено. За бажанням сховище під замком: усе, що Грамота памʼятає, шифрується ключем у захищеному модулі телефона й відкривається блокуванням екрана. Резервна копія вручну, зашифрована паролем. Можна сховати вміст від знімків екрана.
- 📄 **Word, Excel, PowerPoint, PDF.** DOCX і DOC сторінками, як у Word, з колонтитулами; таблиці XLSX, XLS і CSV; презентації PPTX і PPT; ODT, TXT, Markdown. PDF рушієм PDFium (як у Chrome) в ізольованому процесі без жодних прав; JavaScript у PDF не виконується.
- ✏️ **Редагування.** Word: текст, стилі, заголовки, списки, коментарі. Excel: значення й формули, що одразу перераховуються, рядки. PowerPoint: текст, таблиці, слайди, рамки, картинки, нотатки доповідача. Знайти й замінити, нові документи, старі DOC, XLS і PPT у нових форматах. Те, чого ви не змінювали, лишається у файлі точно як було.
- 📖 **Книги EPUB і FB2.** Папір для довгого читання, гортання сторінок, маркери й нотатки, зміст і закладки; читання продовжується з того місця, де ви зупинилися.
- 📚 **Полиця.** Документи, збережені в Грамоті, з обкладинками, свої полиці, «Читаю зараз». Закладки й нотатки памʼятаються й для файлів, які ви лише відкривали.
- 🛡️ **Інспектор документа.** Попереджає про макроси, вбудовані файли, «маячки» й завантаження з інтернету (нічого з цього не виконується), а також про автора, правки й коментарі, що лишилися у файлі.
- 🔎 **Пошук і великі документи.** Пошук у всіх форматах зі списком уривків, виділення й копіювання тексту, масштаб пальцями, огляд сторінок. PDF на сотні сторінок і документ Word на тисячу відкриваються з першою сторінкою одразу.
- 🔀 **Порівняння двох версій** будь-яких документів із текстом: додане зеленим, видалене червоним.
- 🔊 **Читання вголос без інтернету.** Український голос із правильними наголосами й англійський; швидкість, таймер сну, читає й з вимкненим екраном.
- 📕 **Словники StarDict** без інтернету: значення виділеного слова одним дотиком.
- 🖨️ **Друк і «Зберегти як PDF».** Документи з паролем відкриваються для перегляду; пароль Грамота тримає лише в памʼяті.
- 🎨 **Теми.** Пʼять денних і пʼять нічних тем або кольори телефона.

## Встановлення

- 📲 **Напряму:** завантажте файл `.apk` звідси: [github.com/marybezuhla/hramota/releases/latest](https://github.com/marybezuhla/hramota/releases/latest).
- 🔄 **З оновленнями:** скористайтеся безкоштовним застосунком Obtainium. Його можна встановити з F-Droid: [f-droid.org/packages/dev.imranr.obtainium.fdroid](https://f-droid.org/packages/dev.imranr.obtainium.fdroid) (F-Droid — це безкоштовний каталог застосунків для Android, щось на зразок Google Play. Усі застосунки там мають відкритий код, без реклами й стеження, а перед публікацією їх перевіряють і збирають самі укладачі каталогу). В Obtainium натисніть «Додати застосунок» і вставте посилання `github.com/marybezuhla/hramota`.
- 🔊 **Голоси (необовʼязково):** у плеєрі «Голос» → «Голоси Грамоти» → «Завантажити» (український 152 МБ, англійський 64 МБ), потім «Вибрати файл». Приймається лише точний файл голосу.

## Прозорість

- **Дозволи:** лише два, щоб читати вголос із вимкненим екраном (фонове відтворення). Збірка зупиняється, якщо зʼявляється дозвіл на інтернет.
- **Голоси** ви завантажуєте самі у своєму браузері: Тетяну з GitHub (випуск Писанки v1.0.0), Cori з Hugging Face. Ці сайти бачать IP-адресу телефона. Сама Грамота в інтернет не ходить.
- **Шифрування:** сховище під замком не шифрує налаштувань і файлів, що лежать на телефоні поза Грамотою. Захист — це блокування екрана телефона: хто його знає, відкриє й Грамоту. Документи, які ви зберегли чи надрукували в PDF, не шифруються.
- **Точність:** кожна збірка малює набір тестових документів і порівнює їх із LibreOffice; звіт і картинки — у гілці `ci-logs` (`render/report.md`).
- **Підпис:** справжній APK підписано сертифікатом із відбитком SHA-256 `01:AD:19:74:BE:98:AD:F3:0F:05:FB:7E:82:0E:18:5F:E2:72:E8:74:6D:77:50:64:65:F8:4F:68:12:87:7E:BD`. Перевірити без жодного застосунку: `apksigner verify --print-certs hramota-<версія>.apk` (з Android SDK Build Tools) має показати саме цей відбиток.
- **Збірка:** APK збирається з цього коду в GitHub Actions і підписується лише після схвалення авторки.
- **Як створено:** код написано за допомогою ШІ (Claude, Anthropic) під керівництвом і з тестуванням авторки.

Kotlin · Jetpack Compose · [PDFium](https://pdfium.googlesource.com/pdfium/). Ліцензія GNU GPL версії 3 або (на ваш вибір) будь-якої пізнішої (GPL-3.0-or-later). Бібліотеки й джерела — [NOTICE.md](NOTICE.md), приватність — [PRIVACY.md](PRIVACY.md), вразливості — [SECURITY.md](SECURITY.md).

---

# Hramota · English

A private offline office for Android: documents, spreadsheets, presentations, PDF and books. Ukrainian and English. Free, no ads, no accounts. Requires Android 12 or newer.

> **Status: in development.** There is no version for people yet. Feedback and bugs: [Issues](../../issues).

## Features

- 🔒 **Privacy.** No internet permission; Hramota sees only the files you open yourself; Android cloud backup is off. Optional locked storage: everything Hramota remembers is encrypted with a key in the phone's secure hardware and opens with the screen lock. Backups by hand, encrypted with a password. The content can be hidden from screenshots.
- 📄 **Word, Excel, PowerPoint, PDF.** DOCX and DOC in pages, as in Word, with headers and footers; XLSX, XLS and CSV sheets; PPTX and PPT presentations; ODT, TXT, Markdown. PDF with the PDFium engine (as in Chrome) in an isolated process with no rights at all; JavaScript in PDFs never runs.
- ✏️ **Editing.** Word: text, styles, headings, lists, comments. Excel: values and formulas that recalculate at once, rows. PowerPoint: text, tables, slides, frames, pictures, speaker notes. Find and replace, new documents, old DOC, XLS and PPT saved in the new formats. Whatever you did not change stays in the file exactly as it was.
- 📖 **EPUB and FB2 books.** Paper for long reading, page turning, highlights and notes, contents and bookmarks; reading continues where you stopped.
- 📚 **Shelf.** Documents kept in Hramota with covers, your own shelves, "Reading now". Bookmarks and notes are remembered even for files you only opened.
- 🛡️ **Document inspector.** Warns about macros, embedded files, trackers and downloads from the internet (none of them run), and about the author, revisions and comments left in the file.
- 🔎 **Search and big documents.** Search in every format with a list of snippets, selecting and copying text, pinch zoom, page overview. A PDF of hundreds of pages or a Word document of a thousand opens at the first page at once.
- 🔀 **Compare two versions** of any documents with text: added in green, removed in red.
- 🔊 **Reading aloud without internet.** A Ukrainian voice with correct stress and an English one; speed, sleep timer, keeps reading with the screen off.
- 📕 **StarDict dictionaries** without internet: the meaning of the selected word in one tap.
- 🖨️ **Print and "Save as PDF".** Password-protected documents open for viewing; Hramota keeps the password only in memory.
- 🎨 **Themes.** Five day and five night themes, or the phone's colours.

## Install

- 📲 **Directly:** download the `.apk` file from [github.com/marybezuhla/hramota/releases/latest](https://github.com/marybezuhla/hramota/releases/latest).
- 🔄 **With updates:** use the free app Obtainium. You can install it from F-Droid: [f-droid.org/packages/dev.imranr.obtainium.fdroid](https://f-droid.org/packages/dev.imranr.obtainium.fdroid) (F-Droid is a free catalogue of Android apps, a bit like Google Play. Every app there is open source, with no ads or tracking, and the catalogue's maintainers check and build each one before publishing it). In Obtainium tap "Add app" and paste `github.com/marybezuhla/hramota`.
- 🔊 **Voices (optional):** in the player, "Voice" → "Hramota's voices" → "Download" (Ukrainian 152 MB, English 64 MB), then "Pick the file". Only the exact voice file is accepted.

## Transparency

- **Permissions:** only two, to read aloud with the screen off (background playback). The build stops if an internet permission appears.
- **Voices** you download yourself in your browser: Tetiana from GitHub (the Pysanka v1.0.0 release), Cori from Hugging Face. These sites see the phone's IP address. Hramota itself never goes online.
- **Encryption:** locked storage does not encrypt the settings or files kept on the phone outside Hramota. The protection is the phone's screen lock: whoever knows it can open Hramota too. Documents you save or print to PDF are not encrypted.
- **Accuracy:** every build draws a set of test documents and compares them with LibreOffice; the report and pictures are in the `ci-logs` branch (`render/report.md`).
- **Signing:** the genuine APK is signed with a certificate whose SHA-256 fingerprint is `01:AD:19:74:BE:98:AD:F3:0F:05:FB:7E:82:0E:18:5F:E2:72:E8:74:6D:77:50:64:65:F8:4F:68:12:87:7E:BD`. To check it without any app: `apksigner verify --print-certs hramota-<version>.apk` (from the Android SDK Build Tools) must show exactly this fingerprint.
- **Build:** the APK is built from this code in GitHub Actions and signed only after the author approves it.
- **How it was made:** the code was written with AI (Claude, Anthropic), directed and tested by the author.

Kotlin · Jetpack Compose · [PDFium](https://pdfium.googlesource.com/pdfium/). Licence: GNU GPL version 3 or (at your option) any later version (GPL-3.0-or-later). Libraries and sources: [NOTICE.md](NOTICE.md); privacy: [PRIVACY.md](PRIVACY.md); vulnerabilities: [SECURITY.md](SECURITY.md).
