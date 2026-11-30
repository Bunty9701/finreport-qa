import argparse
import re
from pathlib import Path

DEMO = (
    "Example Retail Ltd. — fictional annual report\n\n"
    "Revenue: FY2025 revenue was £124 million, up from £110 million in FY2024.\n\n"
    "Operating margin: FY2025 operating margin was 12.4%, compared with "
    "11.1% in FY2024.\n\n"
    "Capital expenditure: FY2025 capital expenditure was £8 million."
)
STOP = set(
    "a an the what was were is are how much did in of for to and company report".split()
)


def keywords(text):
    return set(re.findall(r"[a-z0-9]+", text.lower())) - STOP


def answer(question, documents):
    query = keywords(question)
    ranked = []

    for source, text in documents.items():
        for number, paragraph in enumerate(re.split(r"\n\s*\n", text), 1):
            passage = " ".join(paragraph.split())
            if not passage:
                continue
            terms = keywords(passage)
            shared = query & terms
            # A year match alone isn't evidence that a passage answers the question.
            if shared and any(not re.fullmatch(r"(?:fy)?\d+", t) for t in shared):
                required = query - {t for t in query if re.fullmatch(r"(?:fy)?\d+", t)}
                if required <= terms and (query - required) <= terms:
                    ranked.append((len(shared), source, number, passage))

    if not ranked:
        return "I couldn't find enough evidence in the supplied reports."

    ranked.sort(key=lambda item: (-item[0], item[1], item[2]))
    return "\n".join(
        f"{passage} [{source}, paragraph {number}]"
        for _, source, number, passage in ranked[:2]
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("question", nargs="?")
    parser.add_argument("--reports", type=Path, default=Path("reports"))
    parser.add_argument("--demo", action="store_true")
    args = parser.parse_args()

    if args.demo:
        documents = {"fictional-example.txt": DEMO}
        for question in (
            "What was FY2025 revenue?",
            "What was the FY2025 operating margin?",
            "What was FY2025 carbon intensity?",
        ):
            print(f"\nQ: {question}\n{answer(question, documents)}")
        return

    if not args.question:
        parser.error('Provide a question or use --demo.')
    documents = {
        path.name: path.read_text(encoding="utf-8")
        for path in sorted(args.reports.glob("*.txt"))
    }
    if not documents:
        parser.error(f"No .txt reports found in {args.reports}. Try --demo.")
    print(answer(args.question, documents))


if __name__ == "__main__":
    main()
