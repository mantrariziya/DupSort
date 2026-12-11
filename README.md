# MantOS DupSort

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Tkinter](https://img.shields.io/badge/Tkinter-GUI-2563EB?style=for-the-badge&logo=python&logoColor=white)](https://docs.python.org/3/library/tkinter.html)
[![Pillow](https://img.shields.io/badge/Pillow-Pixel_Hash-059669?style=for-the-badge&logo=python&logoColor=white)](https://python-pillow.org/)

A visual duplicate image sorter built with Python, Tkinter, Pillow, and MD5 pixel hashing that detects identical images across folders and moves duplicates cleanly into a separate review folder.

![MantOS DupSort Preview](screenshots/preview.png)

---

## Why This Project?

File-byte hashing misses identical images that were re-saved with different metadata, while permanent deletion leaves no room to double-check before cleanup.

* Computes normalized 8x8 grayscale MD5 perceptual hashes via Pillow to catch duplicate images regardless of filename.
* Moves detected duplicates safely into a target quarantine folder instead of deleting them immediately.

---

## Features

| Feature | Description | Status |
|---|---|---|
| Normalized Pixel Hashing | Converts images to 8x8 grayscale and computes `hashlib.md5` signatures to identify duplicates accurately. | Complete |
| Non-Destructive Move Mode | Quarantines duplicate images into a chosen destination directory with `shutil.move`. | Complete |
| Responsive Dark Slate UI | High-DPI window with source/target folder browsers, result summary, and Help window. | Complete |

---

## Tech Stack & Dependencies

| Layer | Technology | Purpose |
|---|---|---|
| Core GUI | Python `tkinter` (`filedialog`, `messagebox`) | Source/target directory controls, completion count, and Help window |
| Duplicate Detection | `Pillow` + `hashlib` + `shutil` | 8x8 grayscale MD5 pixel fingerprinting and safe duplicate relocation |

---

## Project Structure

```text
MantOS DupSort/
├── MantOS_DupSort.py                      # Application source & entry point
├── LICENSE                                # MIT License
├── README.md                             
├── .gitignore                            
├── assets/
│   └── icons/
│       └── my_icon.ico
├── docs/
│   ├── HOW_TO_USE.txt
│   └── LICENSE.txt
├── MantOS - DupSort Setup.exe         # Signed Windows installer
└── screenshots/
    └── preview.png
```

---

## Getting Started

1. Clone the repository:
   ```bash
   git clone https://github.com/mantrariziya/DupSort.git
   cd DupSort
   ```
2. Install required Python packages:
   ```bash
   pip install pillow
   ```
3. Run the application:
   ```bash
   python MantOS_DupSort.py
   ```
4. Optional (Windows): Install via `MantOS - DupSort Setup.exe` (also available in **Releases**).

---

## Author

Mantra Riziya

[![Portfolio](https://img.shields.io/badge/Portfolio-mantos.in-22D3EE?style=flat&logo=googlechrome&logoColor=white)](https://mantos.in)
[![GitHub](https://img.shields.io/badge/GitHub-mantrariziya-181717?style=flat&logo=github)](https://github.com/mantrariziya)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-mantra--riziya-0A66C2?style=flat&logo=linkedin)](https://linkedin.com/in/mantra-riziya-7aa1752b6)
[![Email](https://img.shields.io/badge/Email-riziyamantra@gmail.com-D14836?style=flat&logo=gmail)](mailto:riziyamantra@gmail.com)

---

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
