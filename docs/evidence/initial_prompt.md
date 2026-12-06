# Exact initial prompt sent to Bolt.new (2026-12-06)

The text between the lines is the exact prompt pasted into Bolt.new (free plan). It carries the requirements, design constraints, file map, marker rules and the full three-language content, so Bolt does not have to invent any facts about the student.

---
Build a personal portfolio website for a university student as a STATIC site: plain HTML, CSS and vanilla JavaScript only. Do NOT use React, Vite, npm packages, Tailwind, Bootstrap, CDN scripts, web fonts, analytics or any third-party request. Use system fonts. The files must work when uploaded as-is to a web host root (htdocs) with relative paths, so index.html must be in the project root. Everything must be HTTPS-safe (no http:// URLs anywhere).

FILE MAP (create exactly these):
- index.html
- css/styles.css
- js/app.js
- js/i18n/kk.js, js/i18n/ru.js, js/i18n/en.js (each file: `window.I18N = window.I18N || {}; window.I18N.kk = { ... };` with the keys below)
Keep content in the i18n files, markup in index.html, styling in styles.css. No inline scripts, no inline event handlers.

PAGE STRUCTURE: one page with a sticky header and these sections in this order, each with the exact attribute:
<section data-section="intro">, education, subjects, activities, projects, plans, contact, privacy (data-section values: intro, education, subjects, activities, projects, plans, contact, privacy). Add a short <footer>.
Header: site name, nav links (anchor links to each section), and three language buttons EXACTLY:
<button data-testid="lang-kk">KK</button> <button data-testid="lang-ru">RU</button> <button data-testid="lang-en">EN</button>
Below 768 px the nav collapses behind a menu button: <button data-testid="menu" aria-expanded="false" aria-controls="nav"> that toggles it. The language buttons stay visible on every screen size. The active language button has aria-pressed="true".

LANGUAGE SWITCHING: every visible text node has a data-i18n="key" attribute (and data-i18n-attr="aria-label:key;placeholder:key" where needed). app.js reads window.I18N[lang] and sets textContent only (NEVER innerHTML). Switching language must also: set <html lang="kk|ru|en">, set document.title and the meta description from keys meta.title / meta.description, keep the scroll position, and save the choice in localStorage (wrapped in try/catch). First visit default: the browser language if it is kk, ru or en, otherwise en. Also support ?lang=kk|ru|en in the URL.

CONTACT FORM (inside data-section="contact"): fields name, email, message with visible <label>s. Validate on submit: name 2-60 chars, email matches a simple pattern, message 10-1000 chars. Show per-field error messages in the current language in an element with role="alert"; set aria-invalid. Never use innerHTML. If valid, build a mailto: link with encodeURIComponent for subject and body and open it (window.location.href = mailto), then show the translated success text. The form must not send or store anything anywhere else. Mailto address: use one constant CONTACT_EMAIL = "contact@example.com" in js/app.js (a placeholder; the site owner replaces it later). Put it only there.

ACCESSIBILITY AND QUALITY: semantic landmarks (header, nav, main, footer), a "skip to content" link, one h1, headings in order, visible :focus-visible styles, text contrast of at least 4.5:1, keyboard-operable menu, respect prefers-reduced-motion. <meta charset="utf-8">, viewport meta tag, meaningful <title>. No images are needed; if you add any decorative SVG it must have aria-hidden="true", and any <img> must have alt text. No horizontal scrolling at 375 px width. Keep each file small and readable, with no unused code and no placeholder or lorem ipsum text.

DESIGN (original, calm editorial look): paper-like background #F6F1E7, ink colour #12343B, copper accent #B5532A, teal secondary #2E6F73. Headings in Georgia/serif, body in the system sans-serif stack. Generous spacing, a narrow reading column (max 70ch for text), a simple vertical timeline for the education section, card layout for subjects and projects, a subtle geometric border pattern made only with CSS. Add gentle fade-in on scroll with IntersectionObserver (disabled when prefers-reduced-motion is set). Do not copy any existing portfolio layout.

CONTENT (use exactly this; keys shown for en, provide the same keys for kk and ru):
meta.title / meta.description, nav.intro, nav.education, nav.subjects, nav.activities, nav.projects, nav.plans, nav.contact, nav.privacy, menu.label, skip.label, ... (create sensible keys for everything below.)

[EN]
Site name: Talgat Kozhakhmetov
meta.title: Talgat Kozhakhmetov - Software Engineering student, KBTU
meta.description: Personal website of Talgat Kozhakhmetov, a Software Engineering student at KBTU in Almaty.
Nav: Home, Education, Subjects, Interests, Projects, Plans, Contact, Privacy
Intro: heading "Talgat Kozhakhmetov". Lead: "Software Engineering student at KBTU in Almaty. I build small, well-tested projects and I am learning data science and machine learning from the fundamentals." Button: "See projects".
Education: heading "Education". Item 1: "Kazakh-British Technical University (KBTU), Almaty - bachelor's programme in Software Engineering." Item 2: "Gymnasium No. 13, Almaty - finished school with honours (red certificate)."
Subjects: heading "Subjects". Intro line: "Courses I studied or am studying at KBTU." Cards: "Databases" - "Relational modelling, SQL and PostgreSQL. Lab work is public on GitHub."; "Object-Oriented Programming and Design" - "Java, class design and a final project."; "Web Development" - "HTML, CSS and JavaScript/TypeScript coursework."; "Programming in Python" - "Course exercises in Python."; "Software Engineering (in progress)" - "Requirements, design, testing, review and deployment. This website is part of it."
Interests and achievements: heading "Interests and achievements". Interests: "Playing the dombra, a traditional Kazakh two-string instrument."; "Working out in the gym."; "Watching films." Achievement: "Finished school with honours (red certificate)."
Projects: heading "Projects". Project 1 title "Halyk Bank AI agent" - "An AI agent that reads messy financial PDFs and decides, for each covenant, whether a corporate loan was breached. It parses covenant wording into arithmetic expressions instead of matching a fixed list. Score: 0.9722 on the public set and 0.80 on the private set." link text "View on GitHub" -> https://github.com/deadcell111/halykbank-ai-agent-v2 . Project 2 title "Support triage engine" - "A three-stage pipeline over 1.5 million support tickets that asks whether an AI should answer each one. Key finding: a failed AI attempt costs 13.9 extra hours, more than a correct automation saves, so the goal became automating only what the model is sure about." link text "View on GitHub" -> https://github.com/deadcell111/support-triage-engine . Links open with rel="noopener noreferrer".
Plans: heading "Plans". Text: "After my bachelor's degree I plan to continue to a master's degree focused on data science and machine learning, and to keep building data projects that come with a cost model."
Contact: heading "Contact". Text: "Choose how to reach me." Links: GitHub https://github.com/deadcell111 and LinkedIn https://www.linkedin.com/in/talgat-kozhakhmetov-712a81364/ . Form labels: "Your name", "Your email", "Message", button "Send". Errors: "Please enter your name (2-60 characters).", "Please enter a valid email address.", "Please write a message (10-1000 characters)." Success: "Your mail app will open with the message ready to send. Nothing is stored on this website."
Privacy: heading "Privacy". Text: "This site shows only what I chose to publish: my name, university, major, school name and city, hobbies, public GitHub projects and links. I do not publish a phone number, home address, grades, documents, private photos or other people's data. The contact form stores nothing; it only opens your mail app. This site sets no cookies and uses no analytics. Your language choice is saved only in your browser."
Footer: "(c) 2026 Talgat Kozhakhmetov. Built with Bolt.new for a Software Engineering course."

[RU]
Site name: Талгат Кожахметов
meta.title: Талгат Кожахметов - студент КБТУ, Программная инженерия
meta.description: Личный сайт Талгата Кожахметова, студента направления «Программная инженерия» в КБТУ, Алматы.
Nav: Главная, Образование, Предметы, Интересы, Проекты, Планы, Контакты, Приватность
Intro: heading "Талгат Кожахметов". Lead: "Студент направления «Программная инженерия» в КБТУ, Алматы. Делаю небольшие, хорошо протестированные проекты и изучаю науку о данных и машинное обучение с основ." Button: "Смотреть проекты".
Education: heading "Образование". Item 1: "Казахстанско-Британский технический университет (КБТУ), Алматы - бакалавриат, Программная инженерия." Item 2: "Гимназия № 13, Алматы - окончил школу с отличием (аттестат с отличием, «красный аттестат»)."
Subjects: heading "Предметы". Intro line: "Курсы, которые я изучал или изучаю в КБТУ." Cards: "Базы данных" - "Реляционное моделирование, SQL и PostgreSQL. Лабораторные работы открыты на GitHub."; "Объектно-ориентированное программирование и проектирование" - "Java, проектирование классов и итоговый проект."; "Веб-разработка" - "Задания по HTML, CSS и JavaScript/TypeScript."; "Программирование на Python" - "Учебные задания на Python."; "Программная инженерия (изучаю сейчас)" - "Требования, проектирование, тестирование, ревью и развёртывание. Этот сайт - часть курса."
Interests and achievements: heading "Интересы и достижения". Interests: "Игра на домбре - традиционном казахском двухструнном инструменте."; "Занятия в тренажёрном зале."; "Просмотр фильмов." Achievement: "Окончил школу с аттестатом с отличием."
Projects: heading "Проекты". Project 1 title "ИИ-агент для Halyk Bank" - "ИИ-агент, который читает «грязные» финансовые PDF и по каждому ковенанту решает, нарушен ли корпоративный кредит. Он превращает формулировки ковенантов в арифметические выражения, а не сопоставляет их с фиксированным списком. Результат: 0,9722 на публичном наборе и 0,80 на закрытом." link text "Открыть на GitHub" (same URL). Project 2 title "Движок сортировки обращений" - "Трёхэтапный конвейер на 1,5 млн обращений в поддержку, который решает, должен ли отвечать ИИ. Главный вывод: неудачная попытка ИИ стоит 13,9 лишних часа, больше, чем экономит удачная автоматизация, поэтому цель - автоматизировать только то, в чём модель уверена." link text "Открыть на GitHub" (same URL).
Plans: heading "Планы". Text: "После бакалавриата планирую продолжить обучение в магистратуре по науке о данных и машинному обучению и дальше создавать проекты с данными, к которым прилагается модель затрат."
Contact: heading "Контакты". Text: "Выберите, как со мной связаться." Form labels: "Ваше имя", "Ваш email", "Сообщение", button "Отправить". Errors: "Введите имя (2-60 символов).", "Введите корректный адрес email.", "Напишите сообщение (10-1000 символов)." Success: "Откроется почтовая программа с готовым сообщением. На этом сайте ничего не сохраняется."
Privacy: heading "Приватность". Text: "На сайте только то, что я решил опубликовать: имя, университет, специальность, название и город школы, увлечения, публичные проекты и ссылки на GitHub. Я не публикую номер телефона, домашний адрес, оценки, документы, личные фотографии и данные других людей. Форма обратной связи ничего не сохраняет, а только открывает вашу почтовую программу. Сайт не использует cookies и аналитику. Выбор языка хранится только в вашем браузере."
Footer: "(c) 2026 Талгат Кожахметов. Сделано с помощью Bolt.new для курса по программной инженерии."

[KK]
Site name: Талғат Қожахметов
meta.title: Талғат Қожахметов - ҚБТУ студенті, Бағдарламалық инженерия
meta.description: Алматыдағы ҚБТУ-дың «Бағдарламалық инженерия» бағытының студенті Талғат Қожахметовтың жеке сайты.
Nav: Басты бет, Білім, Пәндер, Қызығушылықтар, Жобалар, Жоспарлар, Байланыс, Құпиялылық
Intro: heading "Талғат Қожахметов". Lead: "Алматыдағы ҚБТУ-дың «Бағдарламалық инженерия» бағытының студентімін. Шағын, жақсы тестіленген жобалар жасаймын және деректер ғылымы мен машиналық оқытуды негізінен бастап үйреніп жүрмін." Button: "Жобаларды көру".
Education: heading "Білім". Item 1: "Қазақстан-Британ техникалық университеті (ҚБТУ), Алматы - бакалавриат, Бағдарламалық инженерия." Item 2: "№13 гимназия, Алматы - мектепті үздік бітірдім (үздік аттестат, «қызыл аттестат»)."
Subjects: heading "Пәндер". Intro line: "ҚБТУ-да оқыған немесе оқып жүрген курстарым." Cards: "Деректер қорлары" - "Реляциялық модельдеу, SQL және PostgreSQL. Зертханалық жұмыстар GitHub-та ашық."; "Объектіге бағытталған бағдарламалау және жобалау" - "Java, кластарды жобалау және қорытынды жоба."; "Веб-әзірлеу" - "HTML, CSS және JavaScript/TypeScript бойынша тапсырмалар."; "Python бағдарламалауы" - "Python бойынша оқу тапсырмалары."; "Бағдарламалық инженерия (қазір оқып жатырмын)" - "Талаптар, жобалау, тестілеу, шолу және орналастыру. Бұл сайт сол курстың бір бөлігі."
Interests and achievements: heading "Қызығушылықтар мен жетістіктер". Interests: "Домбыра тарту - қазақтың дәстүрлі екі ішекті аспабы."; "Спортзалда жаттығу."; "Фильм көру." Achievement: "Мектепті үздік аттестатпен бітірдім."
Projects: heading "Жобалар". Project 1 title "Halyk Bank ЖИ-агенті" - "Тәртіпсіз қаржылық PDF құжаттарын оқып, әр ковенант бойынша корпоративтік несие бұзылды ма, соны анықтайтын жасанды интеллект агенті. Ол ковенант мәтінін тіркелген тізіммен салыстырмай, арифметикалық өрнектерге айналдырады. Нәтиже: ашық жинақта 0,9722, жабық жинақта 0,80." link text "GitHub-та ашу". Project 2 title "Өтінімдерді сұрыптау жүйесі" - "Қолдау қызметінің 1,5 млн өтінімі бойынша үш кезеңді конвейер: әр өтінімге жасанды интеллект жауап беруі керек пе, соны анықтайды. Басты қорытынды: жасанды интеллекттің сәтсіз әрекеті 13,9 артық сағатқа түседі, бұл сәтті автоматтандыру үнемдейтін уақыттан көп, сондықтан мақсат - модель сенімді нәрсені ғана автоматтандыру." link text "GitHub-та ашу".
Plans: heading "Жоспарлар". Text: "Бакалавриаттан кейін деректер ғылымы мен машиналық оқыту бағытындағы магистратурада оқуды жалғастыруды және шығын моделі қоса берілетін деректер жобаларын жасауды жоспарлаймын."
Contact: heading "Байланыс". Text: "Менімен байланысу жолын таңдаңыз." Form labels: "Атыңыз", "Email-іңіз", "Хабарлама", button "Жіберу". Errors: "Атыңызды енгізіңіз (2-60 таңба).", "Дұрыс email мекенжайын енгізіңіз.", "Хабарлама жазыңыз (10-1000 таңба)." Success: "Дайын хабарламасымен пошта бағдарламасы ашылады. Бұл сайтта ештеңе сақталмайды."
Privacy: heading "Құпиялылық". Text: "Сайтта тек мен жариялауды өзім таңдаған ақпарат бар: атым, университет, мамандық, мектептің атауы мен қаласы, хоббилерім, ашық GitHub жобалары мен сілтемелер. Телефон нөмірін, үй мекенжайын, бағаларды, құжаттарды, жеке фотосуреттерді және басқа адамдардың деректерін жарияламаймын. Байланыс формасы ештеңе сақтамайды, тек пошта бағдарламаңызды ашады. Сайт cookie мен аналитиканы қолданбайды. Тіл таңдауыңыз тек браузеріңізде сақталады."
Footer: "(c) 2026 Талғат Қожахметов. Бағдарламалық инженерия курсы үшін Bolt.new арқылы жасалды."

When finished, reply with the list of files created. Do not add extra pages, packages, features or text beyond this.
---
