# Rozdział trzeci. Prompty i kontekst

Ten rozdział odpowiada na dwa pytania. Jak napisać prompt, który działa niezawodnie? I jak zdecydować, co model ma widzieć w danej chwili? Inżynieria promptu i kontekstu to jedenaście procent egzaminu.

## Część pierwsza. Wykład

### Jasno i bezpośrednio

Najlepsza rada na temat promptów jest prosta. Pisz tak, jakbyś wprowadzał w zadanie bystrą nową osobę w zespole, która nic nie wie o twoim projekcie. Powiedz, co trzeba zrobić, dla kogo, po czym poznasz dobry wynik i w jakim formacie go oczekujesz.

Jeśli człowiek po przeczytaniu promptu miałby pytania, model też je ma. Tylko że zwykle ich nie zada, lecz zgadnie.

### Powiedz, dlaczego

Model lepiej stosuje zasadę, gdy zna jej powód. Zdanie nie używaj wielokropków usuwa wielokropki i nic więcej. Zdanie odpowiedzi czyta na głos syntezator mowy, który nie umie wymówić symboli, usuwa też gwiazdki, emotikony i strzałki, o których nikt nie pomyślał. Powód pozwala uogólnić.

### Pozytywnie i bez krzyku

Mów, co robić, a nie tylko czego unikać. Pisz zwykłymi akapitami działa lepiej niż nie używaj list.

Starsze prompty bywają pełne wielkich liter i słów krytyczne, musisz, zawsze. Pisano je dla słabszych modeli. Nowe modele traktują instrukcje dosłownie, więc taki ton powoduje przesadę. Model wywołuje narzędzie nawet po słowie dzień dobry. Naprawa polega na spokojnym opisaniu, kiedy coś robić, a kiedy nie.

### Znaczniki XML

Znaczniki w stylu XML oddzielają części promptu. Dokument trafia do znacznika dokument, instrukcje do znacznika instrukcje, przykłady do znacznika przykład. Model rzadziej myli wtedy treść z poleceniem. Pomaga to również w obronie przed wstrzykiwaniem poleceń, chociaż samo w sobie nie wystarczy, o czym będzie rozdział ósmy.

### Kolejność

Długie dokumenty umieszcza się na początku, a pytanie na końcu. Przy bardzo długich materiałach pomaga dodatkowy krok: poproś model, żeby najpierw wypisał cytaty istotne dla pytania, a dopiero potem odpowiedział na ich podstawie.

### Przykłady

Zero shot to same instrukcje, bez przykładów. Single shot to jeden przykład, a few shot to kilka przykładów. Przykłady bardzo mocno kształtują format, ton i obsługę nietypowych przypadków.

Dobre przykłady są poprawne, różnorodne i zgodne z instrukcjami. Jeśli instrukcja wymaga oceny ryzyka, a wszystkie przykłady ją pomijają, model najczęściej pójdzie za przykładami. Naprawiasz wtedy przykłady, a nie dopisujesz kolejnego wykrzyknika.

Kilka przykładów, które różnią się od siebie, działa lepiej niż dziesięć prawie takich samych.

### Prompt systemowy i tura użytkownika

Prompt systemowy zawiera to, co stałe: rolę, zasady, ton, kontekst firmy. Tura użytkownika zawiera to, co zmienne: konkretne zadanie i dane. Taki podział porządkuje zachowanie i pomaga buforowaniu, bo stała część jest na początku.

Rola w prompcie systemowym, na przykład specjalizacja w analizie ubezpieczeń, ustawia słownictwo i perspektywę. Nie zastępuje jednak instrukcji ani wiedzy.

Prompt systemowy nie jest miejscem na sekrety. Trzeba zakładać, że użytkownik może poznać jego treść.

### Prompt jak kod

Prompt się wersjonuje, przegląda i testuje. Każdą zmianę sprawdzasz na zestawie testowym, bo poprawka jednego przypadku potrafi zepsuć trzy inne. Zmieniasz jedną rzecz na raz, żeby wiedzieć, co zadziałało.

Zbyt długi prompt z setkami reguł też jest problemem. Reguły zaczynają się wykluczać, a model gubi to, co ważne. Lepiej działa kilka zasad i kilka dobrych przykładów.

### Łańcuch promptów

Gdy zadanie ma wyraźne etapy, można je rozbić na osobne wywołania. Nazywa się to prompt chaining. Pierwszy prompt wyciąga fakty, drugi pisze szkic, trzeci sprawdza. Między krokami kod może zweryfikować wynik. Dane przekazujesz w ustrukturyzowanej formie, żeby kolejny krok wiedział, co dostał.

### Inżynieria kontekstu

Context engineering, czyli inżynieria kontekstu, to pytanie szersze niż brzmienie promptu. Chodzi o wszystkie tokeny, które model widzi: instrukcje, narzędzia, dokumenty, historię i wyniki narzędzi. Cel to najmniejszy zestaw istotnych tokenów, który daje największą szansę na dobry wynik.

Jest kilka technik i każda rozwiązuje inny problem.

Pobieranie na żądanie, po angielsku just in time retrieval. Zamiast ładować wszystko z góry, dajesz agentowi narzędzia do wyszukiwania i czytania. Agent trzyma w kontekście lekkie odnośniki, na przykład ścieżki plików, a treść pobiera wtedy, gdy jej potrzebuje.

Context editing, czyli edycja kontekstu. Usuwa stare, już niepotrzebne wyniki narzędzi. Pasuje, gdy historię zapychają wielkie zrzuty danych.

Compaction, czyli kompakcja. Streszcza starszą część rozmowy, gdy zbliża się limit. Pasuje, gdy trzeba zachować sens długiej rozmowy. Jest tu znana pułapka. Kompakcja po stronie serwera zwraca w odpowiedzi specjalny blok. Trzeba odesłać całą treść odpowiedzi, razem z tym blokiem, a nie sam tekst. Inaczej streszczenie przepada i kontekst znów rośnie.

Pamięć zewnętrzna. Fakty, które mają przetrwać do kolejnej sesji, zapisujesz w pliku albo bazie i czytasz, gdy są potrzebne. Zapisujesz decyzje i ustalenia, a nie surowy zapis rozmowy.

Subagenci. Osobny agent z czystym kontekstem przeszukuje setki plików i zwraca krótkie podsumowanie. Szum zostaje u niego.

### Dryf i rozrost

Długie sesje z czasem zaczynają dryfować. Model trzyma się wczesnego, już nieaktualnego założenia albo powtarza odrzucony pomysł. Higiena sesji jest prosta. Nowe zadanie zaczynasz w nowej sesji. Notatki o postępie trzymasz w pliku, żeby dało się wznowić pracę po wyczyszczeniu kontekstu. A gdy sesja obrosła błędnymi tropami, lepiej zacząć od nowa z krótkim opisem stanu niż dopisywać kolejne sprostowania.

## Część druga. Pułapki

Pierwsza pułapka: więcej wielkich liter i wykrzykników jako sposób na nieposłuszny model.

Druga pułapka: coraz dłuższa lista zakazów zamiast wyjaśnienia powodu.

Trzecia pułapka: przykłady niezgodne z instrukcjami.

Czwarta pułapka: pytanie zagrzebane przed stustronicowym dokumentem.

Piąta pułapka: ładowanie wszystkiego do kontekstu na wszelki wypadek.

Szósta pułapka: pomylenie trzech technik. Stare wyniki narzędzi czyści edycja kontekstu. Długą rozmowę streszcza kompakcja. Wiedzę między sesjami przenosi pamięć zewnętrzna.

Siódma pułapka: odsyłanie samego tekstu po kompakcji.

Ósma pułapka: zmiana promptu na produkcji po sprawdzeniu dwóch przykładów na oko.

## Część trzecia. Scenariusze

### Scenariusz pierwszy. Asystent głosowy i symbole

Asystent głosowy ma w prompcie zasadę, żeby nigdy nie używać wielokropków. Wielokropki zniknęły, ale syntezator potyka się teraz o myślniki, emotikony i punktory. Zespół chce zmiany, która obejmie również symbole, o których jeszcze nikt nie pomyślał.

Najlepsza zmiana to wyjaśnienie powodu. Odpowiedzi czyta na głos syntezator, który nie wymawia symboli, więc pisz zwykłe zdania, takie jak w mowie. Lista zakazanych znaków nigdy nie będzie pełna, a powód obejmuje od razu wszystkie.

### Scenariusz drugi. Wyszukiwanie po dzień dobry

Prompt bota wsparcia powstał dla starszego modelu i krzyczy wielkimi literami, że zawsze trzeba użyć wyszukiwarki przed odpowiedzią. Po przejściu na nowy model bot szuka nawet po słowach cześć i dziękuję. Dodaje to dwie sekundy i koszt do trzydziestu procent tur.

Właściwa naprawa: spokojna instrukcja, która mówi, że wyszukiwanie pomaga przy pytaniach o fakty dotyczące produktów, a przy powitaniach jest zbędne. Powrót do starego modelu albo usunięcie narzędzia zabrałyby coś potrzebnego.

### Scenariusz trzeci. Brakująca ocena ryzyka

Instrukcja mówi, żeby zawsze podać ocenę ryzyka. Trzy przykłady w prompcie jej nie mają. Wyniki zwykle też jej nie mają.

Poprawka: dodać ocenę ryzyka do wszystkich przykładów. Przykład jest dla modelu silniejszym sygnałem niż jedno zdanie instrukcji. Jeżeli zaś ocena ma być w każdym wyniku bez wyjątku, można ją dodatkowo zrobić polem wymaganym w schemacie odpowiedzi.

### Scenariusz czwarty. Trzy problemy jednego agenta

Długa sesja agenta ma trzy kłopoty. Zalegają w niej wielkie, niepotrzebne już wyniki narzędzi. Rozmowa zbliża się do limitu, ale jej sens musi zostać. A niektóre fakty będą potrzebne za tydzień.

Dopasowanie jest następujące. Stare wyniki usuwa edycja kontekstu. Sens długiej rozmowy zachowuje kompakcja. Fakty na przyszły tydzień trafiają do pamięci zewnętrznej. Warto znać tę trójkę na pamięć.

### Scenariusz piąty. Kompakcja, która jakby nie działała

Aplikacja czatowa włączyła kompakcję po stronie serwera, ale po każdej turze dopisuje do historii tylko tekst odpowiedzi. Po pewnym czasie wracają błędy przekroczenia kontekstu.

Przyczyna: aplikacja wyrzuca blok kompakcji. Trzeba dopisywać całą treść odpowiedzi ze wszystkimi blokami. Ta sama zasada, odsyłaj odpowiedź bez zmian, dotyczy bloków myślenia w pętli narzędzi.

## Część czwarta. Powtórka

Piszesz jak do nowej osoby w zespole: zadanie, odbiorca, kryterium, format. I podajesz powód.

Spokojny ton i instrukcje pozytywne działają lepiej niż krzyk i zakazy.

Znaczniki XML oddzielają dane od instrukcji. Długie dokumenty na początku, pytanie na końcu.

Przykłady mają być poprawne, różnorodne i zgodne z instrukcją, bo w razie sprzeczności zwykle z nią wygrywają.

Stałe rzeczy do promptu systemowego, zmienne do tury użytkownika.

Kontekst to najmniejszy zestaw istotnych tokenów. Edycja kontekstu czyści, kompakcja streszcza, pamięć przechowuje, subagent izoluje.

Prompt wersjonujesz i testujesz jak kod.
