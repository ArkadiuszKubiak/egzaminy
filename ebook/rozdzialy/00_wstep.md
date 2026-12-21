# Wstęp. Jak korzystać z tej książki

Ta książka przygotowuje do egzaminu Claude Certified Developer, poziom Foundations, w skrócie CCDV-F. Została napisana tak, żeby dało się jej słuchać w samochodzie, na spacerze albo przy zmywaniu. Nie ma w niej tabel, fragmentów kodu ani list do przeglądania wzrokiem. Wszystko, co ważne, jest powiedziane pełnymi zdaniami.

Egzamin jest po angielsku, a ta książka jest po polsku. Kluczowe terminy zostawiam w oryginale i od razu je tłumaczę. Na przykład: prompt caching, czyli buforowanie promptu. Albo: stop reason, czyli powód zakończenia odpowiedzi. Dzięki temu na egzaminie rozpoznasz te słowa bez tłumaczenia w głowie.

## Jak wygląda egzamin

Według oficjalnego przewodnika w wersji jeden przecinek jeden egzamin ma pięćdziesiąt trzy pytania i trwa sto dwadzieścia minut. Daje to ponad dwie minuty na pytanie, więc czasu jest dość, żeby spokojnie przeczytać scenariusz. Próg zaliczenia to siedemset dwadzieścia punktów w skali od stu do tysiąca. Wynik to zaliczenie albo jego brak, a do tego procent poprawnych odpowiedzi w każdej domenie.

Większość pytań ma jedną poprawną odpowiedź. Część to pytania wielokrotnego wyboru. Wtedy w treści jest napisane, ile odpowiedzi zaznaczyć, i zaznaczasz dokładnie tyle.

Certyfikat jest ważny dwanaście miesięcy, a odnowienie jest bezpłatne. Jeśli się nie uda, drugie podejście jest możliwe po czternastu dniach, trzecie po trzydziestu, a kolejne po dziewięćdziesięciu. W ciągu roku można podejść najwyżej cztery razy.

Pytania mają powtarzalną budowę. Najpierw krótki scenariusz: firma, problem i konkretne ograniczenie. Na przykład koszt jest najważniejszy, a wyniki są potrzebne dopiero rano. Potem pytanie, które podejście najlepiej spełnia wymaganie. Błędne odpowiedzi brzmią wiarygodnie, ale zwykle mają jedną z czterech wad. Ignorują kluczowe ograniczenie. Opierają się na prośbie, której nie da się wyegzekwować. Zawierają słowa absolutne, takie jak zawsze, nigdy albo niezależnie od jakości. Albo mylą ze sobą dwa różne parametry.

## Co jest na egzaminie

Przewodnik wymienia osiem domen, ale nie są one równe. Największa to aplikacje i integracja. To jedna trzecia egzaminu. Druga to wybór modelu i optymalizacja, około siedemnastu procent. Trzecia to agenci i przepływy pracy, prawie piętnaście procent. Te trzy razem dają mniej więcej dwie trzecie punktów.

Dalej są: inżynieria promptu i kontekstu, jedenaście procent. Narzędzia i serwery MCP, prawie jedenaście procent. Bezpieczeństwo, osiem procent. Claude Code jako osobna domena to tylko trzy procent, a ewaluacje, testy i debugowanie niecałe trzy procent. Małe domeny też warto znać, bo ich pojęcia wracają w pytaniach z dużych domen.

## Jak zbudowana jest książka

Książka ma dziesięć rozdziałów i idzie za kolejnością modułów w aplikacji do nauki. Rozdziały pierwszy i drugi odpowiadają modułowi pierwszemu: jak działa model i jak działa API. Rozdziały trzeci i czwarty to moduł drugi: prompty z kontekstem oraz narzędzia z agentami. Rozdziały piąty i szósty to moduł trzeci: Claude Code oraz MCP z integracją. Rozdziały siódmy i ósmy to moduł czwarty: jakość, koszt i niezawodność, a potem bezpieczeństwo. Rozdział dziewiąty to moduł piąty: wymagania, wdrożenia i pakowanie rozwiązań. Rozdział dziesiąty uzupełnia podstawy inżynierii oprogramowania, które są w planie egzaminu, a w modułach pojawiają się tylko przelotnie.

Każdy rozdział ma cztery części. Najpierw wykład. Potem pułapki, czyli typowe złe odpowiedzi. Następnie scenariusze, w większości oparte na pytaniach z banku: sytuacja, decyzja i uzasadnienie. Na końcu powtórka, czyli kilka zdań do zapamiętania.

Najlepiej słuchać jednego rozdziału na raz, a potem od razu zrobić kilka pytań z odpowiedniego modułu w aplikacji. Słuchanie buduje zrozumienie, a pytania sprawdzają, czy umiesz je zastosować.

## Trzy myśli na drogę

Trzy myśli będą wracać w całej książce.

Pierwsza: mechanizm wygrywa z prośbą. Jeśli coś ma być zawsze prawdą, egzekwuje to kod, konfiguracja albo uprawnienia. Prompt kształtuje zachowanie, ale niczego nie gwarantuje.

Druga: najprostsze rozwiązanie, które działa. Jedno wywołanie modelu przed przepływem kroków, przepływ przed agentem, jeden agent przed wieloma.

Trzecia: decyduje pomiar. Model, prompt i poziom wysiłku wybierasz na podstawie ewaluacji na swoim zadaniu, a nie przeczucia.

Modele, ceny i nazwy funkcji zmieniają się szybko. Ta książka opisuje stan z grudnia dwa tysiące dwudziestego szóstego roku. Przed egzaminem zajrzyj do aktualnej dokumentacji, zwłaszcza po konkretne liczby.

Zaczynamy.
