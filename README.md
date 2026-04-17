# OS Crash Analyzer

A script to parse and analyze Linux kernel logs (`dmesg`). It filters and categorizes logs into errors, warnings, crashes, and performance issues to help with system debugging. 

Includes a basic CLI and a Flask web interface.

## Setup

Requires Python 3.

```bash
pip install -r requirements.txt
```

## Usage

**CLI Mode:**
Save your log output as `log.txt` in the project directory, then run:

```bash
python analyzer.py
```
This prints the categorized logs to your terminal and saves a text summary locally.

**Web Dashboard:**
To run the web app:

```bash
python app.py
```
Open your browser and navigate to `http://127.0.0.1:5000` to upload and view your logs.

## Testing

You can use the provided `log.txt` to test the script. To use it on a real system, run `dmesg > log.txt` on a Linux machine and parse that file.
