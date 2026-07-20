# TCP Port Scanner

A multithreaded TCP Port Scanner built with Python. This project scans a target host for open and closed TCP ports using socket programming and multithreading for faster performance. Scan results are displayed in the terminal and saved to a log file.

## Features

- Scan a target IP address or domain
- Scan a custom port range
- Detect open and closed TCP ports
- Multithreaded scanning for improved speed
- Save scan results to `results.txt`
- Error handling for invalid hosts and connection issues
- Beginner-friendly Python project

## Technologies Used

- Python 3
- Socket Programming
- Threading / ThreadPoolExecutor
- File Handling

## Project Structure

```
PortScanner/
│── scanner.py
│── threadscanner.py
│── results.txt
└── README.md
```

## How to Run

1. Clone the repository

```bash
git clone https://github.com/your-username/PortScanner.git
```

2. Open the project folder

```bash
cd PortScanner
```

3. Run the scanner

```bash
python scanner.py
```

or

```bash
python threadscanner.py
```

## Example

```
Enter Host: scanme.nmap.org
Enter Start Port: 20
Enter End Port: 100
```

Example Output

```
[OPEN] Port 22
[CLOSED] Port 23
[OPEN] Port 80
```

Results are automatically saved to `results.txt`.

## Disclaimer

This project is intended for educational purposes and should only be used on systems and networks that you own or have permission to test.

## Author

**Sohail Hassan**
- SOC Analyst Learner
- Python Developer
- Cybersecurity Enthusiast
