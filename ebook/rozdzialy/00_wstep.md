# Wstęp. Jak korzystać z tej książki

Ta książka przygotowuje do egzaminu Claude Certified Developer na poziomie Foundations, czyli podstawowym. Jest napisana do słuchania: w samochodzie, na spacerze albo przy zmywaniu. Nie ma w niej tabel ani fragmentów kodu, a wszystko, co ważne, pada w pełnych zdaniach.

Egzamin jest po angielsku, a książka po polsku. Dlatego przy ważnym pojęciu usłyszysz raz jego angielską nazwę, a dalej zwykle już polską. Przykład: powód zakończenia odpowiedzi nazywa się po angielsku stop reason. Gdy zobaczysz tę nazwę w teście, ma ci się od razu przypomnieć polskie wyjaśnienie. Kilka słów, takich jak prompt, token czy hook, zostaje po angielsku na stałe, bo tak mówi się o nich także w polskich zespołach.

## Jak wygląda egzamin

Zacznijmy od samego egzaminu. Według oficjalnego przewodnika ma pięćdziesiąt trzy pytania i trwa sto dwadzieścia minut. Masz więc ponad dwie minuty na pytanie i zdążysz spokojnie przeczytać każdą historię. Do zaliczenia potrzebujesz siedmiuset dwudziestu punktów w skali od stu do tysiąca.

Większość pytań ma jedną poprawną odpowiedź. W części trzeba zaznaczyć kilka i wtedy w treści jest napisane, ile dokładnie.

Certyfikat jest ważny rok, a odnowienie jest bezpłatne. Jeśli pierwsze podejście się nie uda, drugie jest możliwe po czternastu dniach, trzecie po trzydziestu, a następne po dziewięćdziesięciu. W ciągu roku masz najwyżej cztery podejścia.

## O co pytają

Wiesz już, ile jest pytań. Zobaczmy teraz, czego dotyczą. Przewodnik dzieli materiał na osiem dziedzin, ale nie są one równe. Największa dziedzina to aplikacje i integracja, czyli jedna trzecia egzaminu. Druga dziedzina to wybór modelu i optymalizacja, a trzecia to agenci i przepływy pracy. Te trzy razem dają mniej więcej dwie trzecie punktów.

Następne trzy dziedziny to prompty z kontekstem, narzędzia oraz bezpieczeństwo. Każda z nich ma od ośmiu do jedenastu procent. Najmniejsze są Claude Code oraz testowanie, po około trzy procent. Nie pomijaj ich jednak, bo ich pojęcia wracają w pytaniach z dużych dziedzin.

Pojedyncze pytanie to zwykle krótka historia. Jest firma, problem i ograniczenie, na przykład koszt jest najważniejszy, a wyniki są potrzebne dopiero rano. Potem pada pytanie, które podejście pasuje najlepiej. Błędne odpowiedzi też brzmią rozsądnie, ale najczęściej pomijają właśnie to ograniczenie.

## Trzy myśli, które pomagają wybrać

Skoro wszystkie odpowiedzi brzmią rozsądnie, przyda się coś, co pomoże wybierać. Wystarczą do tego trzy myśli.

Pierwsza myśl brzmi: mechanizm wygrywa z prośbą. Załóżmy, że agentowi nigdy nie wolno usuwać plików. Możesz napisać to w prompcie, ale wtedy tylko prosisz model, żeby się zastosował. Możesz też odebrać mu uprawnienie do usuwania, i wtedy zakaz działa zawsze. Gdy coś ma być pewne, szukaj odpowiedzi, która pilnuje tego w kodzie, w konfiguracji albo w uprawnieniach.

Druga myśl brzmi: wybierz najprostsze rozwiązanie, które działa. Jeśli wystarczy jedno pytanie do modelu, nie buduj programu, który zadaje ich dziesięć.

Trzecia myśl brzmi: decyduje pomiar, a nie przeczucie. Model, prompt i ustawienia wybierasz na podstawie wyników na własnym zadaniu.

Będę się do tych trzech myśli odwoływać bez ponownego tłumaczenia.

## Plan książki

Zostało powiedzieć, co cię czeka w kolejnych rozdziałach. Zaczynamy od modelu i od rozmowy z nim przez API. Potem uczymy się pisać prompty, budować agentów i pracować z Claude Code. Dalej łączymy Claude z systemami firmy, mierzymy jakość i zabezpieczamy aplikację. Na końcu prowadzimy cały projekt od wymagań do wdrożenia i powtarzamy podstawy programowania. Książkę zamyka krótka metoda odpowiadania na pytania.

Rozdziały warto słuchać po kolei, bo każde pojęcie tłumaczę tylko raz, tam, gdzie jest najbardziej potrzebne.

W środku rozdziałów usłyszysz przypadki. To krótkie historie, w większości oparte na pytaniach z banku w aplikacji do nauki. Każdy przypadek kończy się pytaniem. Zatrzymaj wtedy nagranie i spróbuj odpowiedzieć. Potem usłyszysz słowo „rozwiązanie”, a po nim odpowiedź z uzasadnieniem.

Po każdym rozdziale zrób w aplikacji kilka pytań na ten sam temat. Słuchanie buduje zrozumienie, a dopiero pytania pokazują, czy umiesz go użyć.

Modele, ceny i nazwy funkcji zmieniają się szybko. Książka opisuje stan z grudnia dwa tysiące dwudziestego szóstego roku. Przed egzaminem sprawdź najważniejsze liczby w aktualnej dokumentacji.
