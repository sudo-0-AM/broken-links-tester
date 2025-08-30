# 🔎 Broken Link & Image Checker (Selenium + BeautifulSoup)

This Python script checks any given website for **broken links** and **broken images** using:
- **Selenium** (to render pages dynamically)
- **BeautifulSoup** (for parsing HTML)
- **Requests** (to verify URLs)

It logs the results (working, redirected, broken, restricted, blocked, or errors) in a timestamped file inside a `logs/` directory.

---

## 🚀 Features
- Detects **broken links (`<a>` tags)** and **broken images (`<img>` tags)**.
- Uses **headless Firefox (GeckoDriver)** for faster execution.
- Handles **redirects, restricted, and blocked requests**.
- Logs detailed results with timestamps into `logs/` folder.
- Skips duplicate URLs to avoid redundant checks.

---

## 📂 Project Structure
```
.
├── main.py # Script entry point
├── logs/ # Auto-created folder for logs
│ └── log-YYYY-MM-DD_HH-MM.txt
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation & Setup

### 1. Clone this repository
```bash
git clone https://github.com/your-username/broken-link-checker.git
cd broken-links-tester
``` 
### 2. Install Dependencies
```bash
pip install -r requirements.txt
```
### 3. Run the script
```bash
python main.py
```
## 📑 Example Log Output
```text
[10:23:01] | *---------------------------------LINKS---------------------------------*
[10:23:01] | Total Links found: 14
[10:23:05] | BROKEN (404) | https://example.com/missing-page
[10:23:07] | Redirected (301) | https://example.com/old-link
[10:23:10] | Restricted (403) | https://example.com/private
[10:23:15] | Total Suspected Links: 2

[10:23:16] | *---------------------------------IMAGES---------------------------------*
[10:23:16] | Total Images Found: 5
[10:23:19] | BROKEN (404) | https://example.com/images/missing.jpg
[10:23:22] | Total Suspected Images: 1

```
## 📌 Future Improvements

- Support for multi-threaded requests to speed up scans.

- Export results in CSV/JSON format.

- Add CLI arguments (e.g., --url, --output).

## 🤝 Contributing

Feel free to fork this repo, open issues, and submit pull requests to improve the script.
