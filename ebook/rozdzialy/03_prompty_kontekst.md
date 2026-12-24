# Rozdział trzeci. Prompty i kontekst

Umiesz już wysłać żądanie. Teraz zajmiemy się jego treścią. Najpierw nauczymy się pisać instrukcje, które model dobrze rozumie. Potem zdecydujemy, co jeszcze powinien widzieć, a czego lepiej mu nie pokazywać.

## Pisz jak do nowej osoby w zespole

Najlepsza rada o promptach jest prosta. Wyobraź sobie, że wprowadzasz w zadanie bystrą osobę, która nic nie wie o twoim projekcie. Powiedz, co ma zrobić, dla kogo, po czym poznasz dobry wynik i w jakiej formie go chcesz. Jeśli człowiek po przeczytaniu promptu miałby pytania, model też je ma. Tylko że zwykle ich nie zada, lecz zgadnie.

### Przypadek. Streszcz to

Dział prawny zbudował narzędzie, którego cały prompt brzmi: streszcz to. Po nim następuje umowa. Wyniki mają raz dwie linijki, a raz dwie strony, i często mówią o formułkach zamiast o ryzyku. Zespół próbował większego modelu i wyższego limitu długości, bez skutku. Streszczenia czyta zarząd na telefonach i potrzebuje pięciu największych ryzyk. Od czego zacząć poprawki?

### Rozwiązanie

Od porządnego opisu zadania. Prompt powinien mówić, kto czyta streszczenie, po co, jak długie ma być i że chodzi o pięć najważniejszych ryzyk. Mocniejszy model tego nie odgadnie. Nie wystarczy też dopisać: pisz zwięźle i skup się na tym, co ważne. Model nadal nie wie, co jest ważne dla zarządu.

## Powiedz, dlaczego

Dobry prompt mówi nie tylko, co zrobić, ale też po co. Model lepiej stosuje zasadę, gdy zna jej powód. Potrafi wtedy użyć jej także w sytuacji, której nikt nie przewidział.

### Przypadek. Asystent głosowy i symbole

Asystent głosowy ma w prompcie zakaz używania wielokropków. Wielokropki zniknęły, ale syntezator mowy potyka się teraz o gwiazdki, emotikony i strzałki. Zespół chce jednej zmiany, która obejmie także symbole, o których jeszcze nikt nie pomyślał. Co wpisać do promptu?

### Rozwiązanie

Powód. Na przykład tak: twoje odpowiedzi czyta na głos syntezator, który nie umie wymówić symboli, więc pisz zwykłe zdania. Lista zakazanych znaków nigdy nie będzie pełna, a powód obejmuje od razu wszystkie.

## Spokojny ton

Zdarza się, że zamiast powodu prompt zawiera krzyk. Starsze prompty bywają pełne wielkich liter i słów takich jak krytyczne, musisz, zawsze. Pisano je dla słabszych modeli. Nowe modele traktują instrukcje dosłownie, więc taki ton prowadzi do przesady. Lepiej spokojnie opisać, kiedy coś robić, a kiedy nie.

Mów też, co robić, a nie tylko czego unikać. Prośba o zwykłe akapity działa lepiej niż zakaz używania list. Nie ratuj promptu kolejnymi regułami. Gdy są ich setki, zaczynają się wykluczać, a model gubi to, co ważne.

### Przypadek. Wyszukiwanie po dzień dobry

Prompt bota wsparcia powstał dla starszego modelu. Wielkimi literami nakazuje użyć wyszukiwarki przed każdą odpowiedzią. Nowy model szuka więc nawet wtedy, gdy klient pisze cześć albo dziękuję. Dodaje to dwie sekundy i koszt do trzydziestu procent odpowiedzi. Jak to naprawić?

### Rozwiązanie

Krzyk trzeba zamienić na spokojne wyjaśnienie. Wyszukiwanie pomaga przy pytaniach o fakty dotyczące produktów, a przy powitaniach jest zbędne. Powrót do starego modelu albo usunięcie wyszukiwarki zabrałyby coś potrzebnego.

## Przykłady

Czasem trudno opisać słowami, czego chcesz. Łatwiej to pokazać. Prompt bez przykładów nazywa się po angielsku zero shot, z jednym przykładem single shot, a z kilkoma few shot.

Przykłady bardzo mocno wpływają na format, ton i długość odpowiedzi. Jeśli wszystkie są krótkie, krótkie będą też odpowiedzi, nawet na trudne pytania. Dlatego dobre przykłady są poprawne i różnią się od siebie. Kilka różnych działa lepiej niż dziesięć prawie takich samych.

### Przypadek. Brakująca ocena ryzyka

Instrukcja mówi, żeby zawsze podać ocenę ryzyka. W prompcie są trzy przykłady i w żadnym tej oceny nie ma. W wynikach też zwykle jej brakuje. Co poprawić?

### Rozwiązanie

Przykłady. Gdy przeczą instrukcji, model zwykle idzie za nimi. Trzeba dodać ocenę ryzyka do wszystkich trzech. Mocniej sformułowana instrukcja nie usunie sprzeczności. Jeśli ocena ma być w każdym wyniku bez wyjątku, można ją też wpisać do schematu odpowiedzi jako pole wymagane.

## Budowa promptu

Prompt ma już instrukcje i przykłady, a często dochodzi do tego długi dokument. Te części trzeba od siebie oddzielić. Służą do tego znaczniki w stylu XML, czyli podpisane ramki wokół fragmentów tekstu. Dokument trafia do znacznika dokument, a przykład do znacznika przykład. Dzięki temu model rzadziej myli treść z poleceniem.

Ważna jest też kolejność. Długi dokument umieszczasz na początku, a pytanie na końcu. Pytanie schowane przed stustronicową umową łatwo się gubi. Przy bardzo długim tekście pomaga dodatkowy krok. Poproś model, żeby najpierw wypisał fragmenty ważne dla pytania, a dopiero potem na ich podstawie odpowiedział.

Zostaje podział między prompt systemowy a wiadomość użytkownika. W prompcie systemowym umieszczasz to, co stałe: rolę, zasady i ton. W wiadomości użytkownika umieszczasz to, co zmienne: zadanie i dane. Taki układ pomaga też buforowaniu. Rola, na przykład ekspert od ubezpieczeń, ustawia słownictwo i punkt widzenia. Nie zastąpi jednak instrukcji ani wiedzy.

## Inżynieria kontekstu

Prompt to tylko część tego, co model widzi. Resztę tworzą narzędzia, dokumenty, historia rozmowy i wyniki narzędzi. Decydowanie o tej całości nazywa się inżynierią kontekstu, po angielsku context engineering. Szukasz najmniejszego zestawu ważnych tokenów, który wystarczy do dobrego wyniku.

Najczęściej pomaga pobieranie na żądanie, po angielsku just in time retrieval. Zamiast ładować wszystko z góry, dajesz modelowi narzędzia do szukania i czytania. W kontekście trzyma on tylko krótkie wskazówki, na przykład ścieżki plików. Treść pobiera wtedy, gdy jej potrzebuje.

## Gdy rozmowa robi się za długa

Nawet dobrze dobrany kontekst z czasem rośnie. Masz na to trzy techniki i każda rozwiązuje inny problem. Pierwsza technika to edycja kontekstu, po angielsku context editing. Usuwa stare wyniki narzędzi, które nie są już potrzebne. Druga technika to kompakcja, po angielsku compaction. Streszcza starszą część rozmowy, gdy zbliża się limit. Trzecia technika to pamięć zewnętrzna. Fakty, które mają przetrwać do następnej sesji, zapisujesz w pliku albo w bazie. Zapisujesz decyzje i ustalenia, a nie całą rozmowę.

Długa sesja ma jeszcze jeden kłopot. Model trzyma się czasem wczesnego założenia, które dawno jest nieaktualne. Dlatego nowe zadanie zaczynaj w nowej sesji. Gdy obecna obrosła błędnymi tropami, zacznij od nowa z krótkim opisem stanu, zamiast dopisywać kolejne sprostowania.

### Przypadek. Trzy problemy jednego agenta

Agent, czyli model, który samodzielnie wykonuje wiele kroków, pracuje od kilku godzin. Ma trzy kłopoty. Zalegają mu wielkie wyniki narzędzi, których już nie potrzebuje. Rozmowa zbliża się do limitu, ale jej sens musi zostać. Niektóre ustalenia będą potrzebne za tydzień. Która technika pasuje do którego kłopotu?

### Rozwiązanie

Stare wyniki narzędzi usuwa edycja kontekstu. Sens długiej rozmowy zachowuje kompakcja. Ustalenia na przyszły tydzień trafiają do pamięci zewnętrznej. Egzamin lubi zamieniać te trzy techniki miejscami.

### Przypadek. Kompakcja, która jakby nie działała

Aplikacja czatowa włączyła kompakcję po stronie serwera. Po każdej turze dopisuje do historii tekst odpowiedzi. Mimo to po pewnym czasie wracają błędy przepełnionego kontekstu. Co gubi aplikacja?

### Rozwiązanie

Gubi streszczenie. Serwer zwraca je w odpowiedzi jako osobny blok, a aplikacja zapisuje sam tekst. Trzeba dopisywać całą treść odpowiedzi, ze wszystkimi blokami, bez żadnych zmian.

## Na koniec rozdziału

Gdy model robi coś innego, niż chcesz, nie podnoś głosu. Sprawdź, czy zna powód, czy przykłady zgadzają się z instrukcją i czy ważna informacja nie ginie w tłumie. W następnym rozdziale damy modelowi narzędzia, żeby mógł nie tylko odpowiadać, ale i działać.
