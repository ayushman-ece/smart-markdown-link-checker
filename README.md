# 🔗 Smart Markdown Link Checker

## 📌 Project Overview
A Python command-line tool that scans Markdown files and identifies broken local links and optionally checks external URLs.

## 🎯 Objectives
- Find broken links in Markdown documentation.
- Validate local file references.
- Optionally check external URLs.
- Generate a report for detected links.

## ✨ Features
- Recursive Markdown file scanning
- Local link validation
- External URL checking
- Anchor link skipping
- Link status reporting
- Report generation
- Command-line interface

## ⚙️ Workflow
1. Provide a folder containing Markdown files.
2. Extract links from each Markdown file.
3. Identify local, external, and anchor links.
4. Validate links.
5. Display results.
6. Save the report.

## 🛠️ Technologies Used
- Python
- pathlib
- Regular Expressions
- urllib
- argparse

## 📂 Project Structure

```text
smart-markdown-link-checker/
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 🚀 Installation

```bash
git clone https://github.com/ayushman-ece/smart-markdown-link-checker.git
cd smart-markdown-link-checker
```

No external packages are required.

## ▶️ Usage

Check local links:

```bash
python main.py docs
```

Check external URLs too:

```bash
python main.py docs --web
```

Generate a custom report:

```bash
python main.py docs --web --report report.txt
```

## 🧠 Key Concepts Learned
- Regular expressions
- File and directory traversal
- Path handling
- HTTP requests
- Error handling
- Command-line arguments
- Report generation

## ⚠️ Limitations
- Markdown parsing uses regular expressions.
- Some websites may block automated requests.
- External URL checking can take time.
- Advanced Markdown syntax may not be fully supported.

## 🔮 Future Improvements
- Add concurrent URL checking.
- Add JSON reports.
- Add colored terminal output.
- Support more Markdown link formats.
- Add retry logic for failed external requests.

## 👨‍💻 Author
**Ayushman Tiwari**

GitHub: [ayushman-ece](https://github.com/ayushman-ece)