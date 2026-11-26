import argparse
import re
from pathlib import Path
from urllib.parse import urlparse
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

LINK_PATTERN = re.compile(r'\[([^\]]+)\]\(([^)]+)\)')


def extract_links(file_path):
    content = file_path.read_text(encoding="utf-8", errors="ignore")
    return LINK_PATTERN.findall(content)


def check_external_url(url):
    try:
        request = Request(
            url,
            method="HEAD",
            headers={"User-Agent": "MarkdownLinkChecker/1.0"}
        )

        with urlopen(request, timeout=5) as response:
            return response.status < 400

    except HTTPError as error:
        return error.code < 400

    except (URLError, TimeoutError):
        return False


def check_local_link(link, markdown_file):
    clean_link = link.split("#")[0].split("?")[0]

    if not clean_link:
        return True

    target = (markdown_file.parent / clean_link).resolve()
    return target.exists()


def scan_markdown(folder, check_web):
    folder = Path(folder)
    markdown_files = list(folder.rglob("*.md"))

    results = []

    for file_path in markdown_files:
        links = extract_links(file_path)

        for text, link in links:
            link = link.strip()

            if link.startswith("#"):
                status = "SKIPPED"
                reason = "Anchor link"

            elif link.startswith(("http://", "https://")):
                if check_web:
                    valid = check_external_url(link)
                    status = "VALID" if valid else "BROKEN"
                    reason = "External URL"
                else:
                    status = "SKIPPED"
                    reason = "External checking disabled"

            else:
                valid = check_local_link(link, file_path)
                status = "VALID" if valid else "BROKEN"
                reason = "Local file"

            results.append({
                "file": str(file_path),
                "text": text,
                "link": link,
                "status": status,
                "reason": reason
            })

    return results


def display_results(results):
    print("\n" + "=" * 60)
    print("       SMART MARKDOWN LINK CHECKER")
    print("=" * 60)

    for result in results:
        print(f"\n[{result['status']}] {result['link']}")
        print(f"  File: {result['file']}")
        print(f"  Text: {result['text']}")

    valid = sum(r["status"] == "VALID" for r in results)
    broken = sum(r["status"] == "BROKEN" for r in results)
    skipped = sum(r["status"] == "SKIPPED" for r in results)

    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print(f"Total links : {len(results)}")
    print(f"Valid       : {valid}")
    print(f"Broken     : {broken}")
    print(f"Skipped    : {skipped}")


def save_report(results, filename):
    with open(filename, "w", encoding="utf-8") as file:
        file.write("SMART MARKDOWN LINK CHECKER REPORT\n")
        file.write("=" * 40 + "\n\n")

        for result in results:
            file.write(f"[{result['status']}] {result['link']}\n")
            file.write(f"File: {result['file']}\n")
            file.write(f"Text: {result['text']}\n\n")

    print(f"\nReport saved to: {filename}")


def main():
    parser = argparse.ArgumentParser(
        description="Check links in Markdown files."
    )

    parser.add_argument(
        "folder",
        help="Folder containing Markdown files"
    )

    parser.add_argument(
        "--web",
        action="store_true",
        help="Check external URLs too"
    )

    parser.add_argument(
        "--report",
        default="link_report.txt",
        help="Report output filename"
    )

    args = parser.parse_args()

    folder = Path(args.folder)

    if not folder.exists():
        print("Error: Folder does not exist.")
        return

    results = scan_markdown(folder, args.web)

    display_results(results)
    save_report(results, args.report)


if __name__ == "__main__":
    main()