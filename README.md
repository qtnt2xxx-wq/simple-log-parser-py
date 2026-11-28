# Simple Log Parser

A lightweight Python library to parse log files and extract date-stamped messages.

## Installation
Clone this repository and use the `parser.py` module in your project.

## Usage
```python
from parser import LogParser

parser = LogParser('path/to/your/file.log')
results = parser.parse()

for entry in results:
    print(f"Date: {entry['date']}, Message: {entry['message']}")
```

## Testing
Run the tests using:
```bash
python3 test_parser.py
```
