# Numer albumu: s30539
# Data: 2026-05-05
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

    for nucleotide in "ACGT":
        stats[nucleotide] = sequence.count(nucleotide) / length * 100

    stats["GC"] = (sequence.count("G") + sequence.count("C")) / length * 100
    return stats


def insert_name(sequence: str, name: str) -> str:
    """Wstawia imię w losową pozycję sekwencji.
    Imię zapisane małymi literami.
    """
    position = random.randint(0, len(sequence))
    return sequence[:position] + name.lower() + sequence[position:]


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


def print_stats(stats: dict, length: int) -> None:
    """Wypisuje statystyki sekwencji DNA."""
    print()
    print(f"Statystyki sekwencji (n={length}):")
    print(f"  A: {stats['A']:.2f}%")
    print(f"  C: {stats['C']:.2f}%")
    print(f"  G: {stats['G']:.2f}%")
    print(f"  T: {stats['T']:.2f}%")
    print(f"  GC-content: {stats['GC']:.2f}%")


def main():
    """Wiadomo."""
    length = validate_positive_int("Podaj długość sekwencji: ")
    seq_id = validate_sequence_id("Podaj ID sekwencji: ")
    description = input("Podaj opis sekwencji: ")
    name = input("Podaj imię: ")

    sequence = generate_sequence(length)
    stats = calculate_stats(sequence)
    sequence_with_name = insert_name(sequence, name)
    fasta_content = format_fasta(seq_id, description, sequence_with_name)

    file_name = f"{seq_id}.fasta"
    with open(file_name, "w", encoding="utf-8") as file:
        file.write(fasta_content)

    print()
    print(f"Sekwencja zapisana do pliku: {file_name}")
    print_stats(stats, length)


if __name__ == "__main__":
    main()
