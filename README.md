# Network Sniffer

## 1. Project Overview

Network Sniffer is a small Python utility for capturing and displaying network packets and relevant metadata. It is intended as a lightweight tool for learning and debugging network traffic on a local machine.

## 2. Objectives

- Provide a simple, reproducible way to capture network traffic
- Display parsed packet information in a readable format
- Allow saving output for later analysis

## 3. Technologies Used

- Python 3.8+ 
- Standard library modules
- Optional: third-party libraries listed in [requirements.txt.txt](requirements.txt.txt)

## 4. Installation

1. Clone the repository or download the source.
2. (Recommended) Create and activate a virtual environment.

Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt.txt
```

Windows (cmd.exe):

```cmd
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt.txt
```

If you do not have a `requirements.txt.txt` in this repo, you can still run the script with the standard library.

## 5. Execution Steps

Run the sniffer with Python from the repository root:

```powershell
python sniffer.py
```

Optional arguments (if supported by the script):

- `--interface <name>` : specify network interface
- `--output <path>` : save captured output to a file

Check `sniffer.py` for current CLI options and usage.

## 6. Features

- Live packet capture and console output
- Basic parsing of packet headers (IP, TCP/UDP)
- Optional output saving for later inspection

## 7. Output Screenshots

Add screenshots of the program output under an `images/` folder and reference them here. Example image file path:

- images/sniffer_output.png

Markdown example to include in this section after adding a screenshot:

```markdown
![Sniffer Output](images/sniffer_output.png)
```

## 8. Future Improvements

- Add a GUI for easier visualization
- Support for pcap file saving and loading
- More detailed protocol parsing and decoding
- Add filtering rules and live statistics

---

If you'd like, I can also:

- add an example `images/` directory and placeholder screenshot
- update `requirements.txt.txt` with known dependencies
- add a short usage example with expected output
