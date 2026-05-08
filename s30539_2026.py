# Numer albumu: s30539
# Data: 08.05.2026
# Opis: Generator losowych sekwencji DNA zapisywanych w formacie FASTA.

import random


def generate_sequence(length: int) -> str:
    """Zwraca losową sekwencję DNA o zadanej długości."""
    nucleotides = "ACGT"
    return "".join(random.choice(nucleotides) for _ in range(length))


def calculate_stats(sequence: str) -> dict:
    """Zwraca słownik ze statystykami sekwencji.
    Klucze: "A", "C", "G", "T" (wartości float, %),
           "GC" (wartość float, %).
    """
    length = len(sequence)
    stats = {}

    # Procentowy udział każdego nukleotydu
    for nucleotide in "ACGT":
        stats[nucleotide] = sequence.count(nucleotide) / length * 100

    # GC-content: łączny udział guaniny i cytozyny
    stats["GC"] = (sequence.count("G") + sequence.count("C")) / length * 100
    return stats


def insert_name(sequence: str, name: str) -> str:
    """Wstawia imię w losową pozycję sekwencji.
    Imię zapisane małymi literami.
    """
    # Losowa pozycja wstawienia (od 0 do len włącznie, czyli też na końcu)
    position = random.randint(0, len(sequence))
    return sequence[:position] + name.lower() + sequence[position:]


def find_motifs(sequence: str, motif: str) -> list:
    """Zwraca listę pozycji wystąpień motywu.
    Pozycje są liczone od 1, zgodnie z konwencją biologiczną.
    """
    positions = []
    start = 0
    motif_upper = motif.upper()

    # Przeszukiwanie sekwencji metodą przesuwnego startu
    while True:
        index = sequence.find(motif_upper, start)

        if index == -1:
            break

        # Indeksowanie biologiczne zaczyna się od 1
        positions.append(index + 1)
        start = index + 1

    return positions


def get_complementary(sequence: str) -> str:
    """Zwraca nić komplementarną DNA."""
    # Reguły parowania zasad: A<->T, C<->G
    pairs = str.maketrans("ACGT", "TGCA")
    return sequence.translate(pairs)


def get_reverse_complementary(sequence: str) -> str:
    """Zwraca nić odwrotnie komplementarną DNA."""
    return get_complementary(sequence)[::-1]


def transcribe_dna_to_rna(sequence: str) -> str:
    """Zamienia sekwencję DNA na mRNA przez podstawienie T na U."""
    return sequence.replace("T", "U")


def calculate_sliding_window_gc(sequence: str, window_size: int) -> list:
    """Oblicza GC-content dla kolejnych okien przesuwnych.
    Zwraca listę par: pozycja startu oraz GC-content w procentach.
    """
    results = []

    # Przesuwanie okna po sekwencji z krokiem 1
    for start in range(0, len(sequence) - window_size + 1):
        window = sequence[start : start + window_size]
        gc_content = (window.count("G") + window.count("C")) / window_size * 100
        # Pozycja startu od 1 (konwencja biologiczna)
        results.append((start + 1, gc_content))

    return results


def save_gc_results_to_csv(file_name: str, gc_results: list) -> None:
    """Zapisuje wyniki analizy okien przesuwnych do pliku CSV."""
    with open(file_name, "w", encoding="utf-8") as file:
        file.write("pozycja_startu,gc_content\n")

        for position, gc_content in gc_results:
            file.write(f"{position},{gc_content:.2f}\n")


def format_fasta(
    seq_id: str, description: str, sequence: str, line_width: int = 80
) -> str:
    """Zwraca sformatowany rekord FASTA jako string."""
    if description:
        header = f">{seq_id} {description}"
    else:
        header = f">{seq_id}"

    lines = [header]

    # Sekwencja w pliku FASTA jest dzielona na linie o szerokości 80 znaków.
    for i in range(0, len(sequence), line_width):
        lines.append(sequence[i : i + line_width])

    return "\n".join(lines) + "\n"


def validate_positive_int(
    prompt: str, min_val: int = 1, max_val: int = 100_000
) -> int:
    """Pobiera od użytkownika liczbę całkowitą z zakresu.
    W przypadku błędu powtarza pytanie.
    """
    while True:
        value = input(prompt)

        try:
            number = int(value)
        except ValueError:
            print(
                f"Błąd: wartość musi być liczbą całkowitą z zakresu "
                f"[{min_val}, {max_val}]."
            )
            continue

        if min_val <= number <= max_val:
            return number

        print(
            f"Błąd: wartość musi być liczbą całkowitą z zakresu "
            f"[{min_val}, {max_val}]."
        )


def validate_sequence_id(prompt: str) -> str:
    """Pobiera ID sekwencji bez białych znaków."""
    while True:
        seq_id = input(prompt)

        if seq_id and not any(character.isspace() for character in seq_id):
            return seq_id

        print("Błąd: ID sekwencji nie może być puste ani zawierać białych znaków.")


def validate_motif(prompt: str) -> str:
    """Pobiera motyw DNA złożony wyłącznie ze znaków A, C, G, T."""
    allowed_nucleotides = set("ACGT")

    while True:
        motif = input(prompt).upper()

        if motif and all(nucleotide in allowed_nucleotides for nucleotide in motif):
            return motif

        print("Błąd: motyw musi zawierać wyłącznie znaki A, C, G, T.")


def print_stats(stats: dict, length: int) -> None:
    """Wypisuje statystyki sekwencji DNA."""
    print()
    print(f"Statystyki sekwencji (n={length}):")
    print(f"  A: {stats['A']:.2f}%")
    print(f"  C: {stats['C']:.2f}%")
    print(f"  G: {stats['G']:.2f}%")
    print(f"  T: {stats['T']:.2f}%")
    print(f"  GC-content: {stats['GC']:.2f}%")


def print_motif_positions(motif: str, positions: list) -> None:
    """Wypisuje pozycje znalezionych motywów."""
    print()

    if positions:
        positions_text = ", ".join(str(position) for position in positions)
        print(f"Motyw {motif} znaleziono na pozycjach: {positions_text}")
    else:
        print(f"Motyw {motif} nie występuje w sekwencji.")


def main():
    """Główna funkcja programu - zbiera dane, generuje sekwencję i uruchamia analizy."""

    # Pobieranie danych od użytkownika
    length = validate_positive_int("Podaj długość sekwencji: ")
    seq_id = validate_sequence_id("Podaj ID sekwencji: ")
    description = input("Podaj opis sekwencji: ")
    name = input("Podaj imię: ")
    motif = validate_motif("Podaj motyw do wyszukania: ")
    window_size = validate_positive_int(
        "Podaj szerokość okna do analizy GC-content: ", 1, length
    )

    # Generowanie sekwencji i obliczenia
    sequence = generate_sequence(length)
    # Statystyki liczone na czystej sekwencji (bez imienia)
    stats = calculate_stats(sequence)
    sequence_with_name = insert_name(sequence, name)

    # Funkcjonalności dodatkowe: motyw, nici, mRNA, sliding window
    motif_positions = find_motifs(sequence, motif)
    complementary = get_complementary(sequence)
    reverse_complementary = get_reverse_complementary(sequence)
    mrna = transcribe_dna_to_rna(sequence)
    gc_results = calculate_sliding_window_gc(sequence, window_size)

    # Budowanie pliku FASTA (multi-FASTA z dodatkowymi rekordami)
    fasta_content = format_fasta(seq_id, description, sequence_with_name)
    fasta_content += format_fasta(
        f"{seq_id}_complementary", "Sekwencja komplementarna", complementary
    )
    fasta_content += format_fasta(
        f"{seq_id}_reverse_complementary",
        "Sekwencja odwrotnie komplementarna",
        reverse_complementary,
    )
    fasta_content += format_fasta(f"{seq_id}_mRNA", "Transkrypcja in silico", mrna)

    # Zapis wyników do plików
    file_name = f"{seq_id}.fasta"
    csv_file_name = f"{seq_id}_gc_windows.csv"

    with open(file_name, "w", encoding="utf-8") as file:
        file.write(fasta_content)

    save_gc_results_to_csv(csv_file_name, gc_results)

    # Wypisanie podsumowania
    print()
    print(f"Sekwencja zapisana do pliku: {file_name}")
    print(f"Wyniki analizy okien przesuwnych zapisano do pliku: {csv_file_name}")
    print_stats(stats, length)
    print_motif_positions(motif, motif_positions)
    print("Nić komplementarna:")
    print(complementary)
    print("Nić odwrotnie komplementarna:")
    print(reverse_complementary)


if __name__ == "__main__":
    main()
