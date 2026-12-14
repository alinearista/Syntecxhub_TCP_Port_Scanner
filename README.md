
# TCP Port Scanner

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Tests](https://img.shields.io/badge/Tests-7%2F7%20Passed-brightgreen)
![Dependencies](https://img.shields.io/badge/Dependencies-Standard%20Library-blue)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)

## Project Overview

A multithreaded TCP port scanner developed in Python as part of the Syntecxhub Cybersecurity Internship - Week 1.

The application identifies accessible TCP ports on a target host by attempting socket connections across a configurable port range. It provides concurrent scanning, exception handling, persistent logging, execution statistics, and automated unit testing.

## Objectives

- Understand TCP/IP networking fundamentals.
- Implement Python socket programming.
- Improve scanning efficiency through multithreading.
- Handle network exceptions and connection failures.
- Implement persistent application logging.
- Validate application behavior through automated testing.
- Apply version control and software development practices.

## Features

- TCP connect scanning.
- IPv4 address and hostname support.
- Configurable port ranges.
- Configurable worker threads.
- Configurable connection timeout.
- Concurrent port scanning.
- Network exception handling.
- Command-line interface.
- Input validation.
- Persistent scan logging.
- Scan summary statistics.
- Execution time measurement.
- Automated unit testing.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| socket | TCP network connections |
| argparse | Command-line interface |
| concurrent.futures | Multithreading |
| logging | Persistent application logs |
| errno | Network error classification |
| collections | Scan statistics |
| time | Execution time measurement |
| math | Timeout validation |
| unittest | Automated testing |
| unittest.mock | Network condition simulation |
| Git and GitHub | Version control |
| Visual Studio Code | Development environment |

No third-party Python packages are required.

## Application Architecture

```mermaid
flowchart TD
    A[Command-Line Input] --> B[Input Validation]
    B --> C[Thread Pool Executor]
    C --> D[TCP Socket Connection]
    D --> E[Connection Status Classification]
    E --> F[Console Output]
    E --> G[Persistent Logging]
    E --> H[Results Collection]
    H --> I[Scan Statistics]
    I --> J[Final Scan Summary]
```

## Project Structure

```text
Syntecxhub_TCP_Port_Scanner/
├── scanner.py
├── test_scanner.py
├── README.md
├── LICENSE
└── .gitignore
```

The application generates `scan_results.log` during execution.

## Installation

### Prerequisites

- Python 3
- Git
- Terminal or PowerShell

### Clone the repository

```bash
git clone https://github.com/alinearista/Syntecxhub_TCP_Port_Scanner.git
cd Syntecxhub_TCP_Port_Scanner
```

### Create a virtual environment

```bash
python -m venv .venv
```

### Activate the virtual environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source .venv/bin/activate
```

## Usage

### Basic scan

```bash
python scanner.py 127.0.0.1
```

### Custom port range

```bash
python scanner.py 127.0.0.1 -s 7998 -e 8002
```

### Configure threads and timeout

```bash
python scanner.py 127.0.0.1 -s 7998 -e 8002 -t 5 --timeout 5
```

### Display available arguments

```bash
python scanner.py --help
```

## Command-Line Arguments

| Argument | Description | Default |
|---|---|---|
| host | Target IPv4 address or hostname | Required |
| -s, --start | Starting port | 1 |
| -e, --end | Ending port | 1024 |
| -t, --threads | Concurrent worker threads | 20 |
| --timeout | Connection timeout in seconds | 2.0 |
| -h, --help | Display help information | N/A |

## Port Status Classification

| Status | Description |
|---|---|
| OPEN | TCP connection established successfully |
| CLOSED | Connection explicitly refused |
| TIMEOUT | Connection did not complete within the configured timeout |
| UNREACHABLE | Host or network unreachable |
| ERROR | DNS resolution or unexpected socket error |

## Example Scan Output

The following output was obtained during localhost integration testing with a temporary HTTP server running on port 8000.

```text
SCAN SUMMARY
========================================
Target host: 127.0.0.1
Total ports scanned: 5
Open ports: 1
Closed ports: 4
Timeouts: 0
Unreachable: 0
Errors: 0
Open port percentage: 20.00%
Open port list: [8000]
Execution time: 2.041 seconds
========================================
```

## Persistent Logging

The application automatically generates a file named:

```text
scan_results.log
```

The log records:

- Scan start information.
- Target host.
- Port range.
- Worker thread configuration.
- Connection timeout.
- Individual port results.
- Network errors.
- Scan summary statistics.
- Execution duration.
- Scan completion.

## Automated Unit Testing

The project includes seven automated unit tests implemented using Python's unittest and unittest.mock libraries.

Run the test suite:

```bash
python -m unittest test_scanner -v
```

### Test Results

| Test Case | Result |
|---|---|
| Open port detection | PASS |
| Closed port detection | PASS |
| Connection timeout | PASS |
| Unreachable host | PASS |
| Invalid hostname | PASS |
| Unexpected socket error | PASS |
| Concurrent port range scanning | PASS |

```text
Ran 7 tests in 0.008s

OK
```

All seven unit tests passed during local validation.

Mocking allows the application to simulate network conditions without establishing actual network connections.

## Integration Testing

Real TCP connections were tested using a temporary local HTTP server.

Start the server:

```bash
python -m http.server 8000 --bind 127.0.0.1
```

Run the scanner from a separate terminal:

```bash
python scanner.py 127.0.0.1 -s 7998 -e 8002 -t 5 --timeout 5
```

### Integration Test Results

| Metric | Server Running | Server Stopped |
|---|---:|---:|
| Ports scanned | 5 | 5 |
| Open ports | 1 | 0 |
| Closed ports | 4 | 5 |
| Timeouts | 0 | 0 |
| Errors | 0 | 0 |
| Open percentage | 20% | 0% |
| Execution time | 2.041s | 2.047s |

The scanner successfully detected port 8000 transitioning from OPEN to CLOSED after the HTTP server was stopped.

An additional test using a one-second timeout returned four TIMEOUT results. Increasing the timeout to five seconds allowed the operating system to return explicit connection refusals.

## Limitations

- Supports TCP scanning only.
- Uses IPv4 sockets.
- Does not perform UDP scanning.
- Does not identify service versions.
- Does not perform vulnerability assessment.
- Results may be affected by firewalls, network latency, operating system behavior, and timeout configuration.
- A timeout does not necessarily indicate that a port is closed.
- Concurrent scan results may appear in a different order between executions.

## Future Improvements

- CSV and JSON result export.
- Service identification.
- IPv6 support.
- Improved scan progress reporting.
- Continuous integration with GitHub Actions.
- Expanded automated test coverage.
- Structured logging.

## Ethical Usage

This project was developed for educational purposes and authorized cybersecurity testing.

Only scan systems that you own or have explicit permission to test.

The author is not responsible for unauthorized or inappropriate use of this application.

## Skills Demonstrated

- Python programming
- TCP/IP networking
- Socket programming
- Cybersecurity fundamentals
- Concurrent programming
- Exception handling
- Command-line application development
- Software testing
- Quality assurance
- Application logging
- Technical documentation
- Git version control

## Author

**Aline Arista**

Software Development Engineering Student

Syntecxhub Cybersecurity Internship - Week 1

[GitHub Profile](https://github.com/alinearista)

## License

See the LICENSE file for licensing information.
