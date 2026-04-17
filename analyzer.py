import os
import re
from colorama import init, Fore, Style

init(autoreset=True)

class LogAnalyzer:
    def __init__(self, log_file="log.txt", report_file="report.txt"):
        self.log_file = log_file
        self.report_file = report_file
        self.results = {
            "ERROR": [],
            "WARNING": [],
            "INFO": [],
            "CRITICAL": [],
            "PERFORMANCE": []
        }
        self.stats = {
            "total_lines": 0,
            "errors": 0,
            "warnings": 0,
            "critical": 0,
            "performance": 0
        }

    def analyze(self):
        if not os.path.exists(self.log_file):
            print(Fore.RED + f"Error: {self.log_file} not found.")
            return False
            
        with open(self.log_file, "r", encoding="utf-8", errors="replace") as f:
            lines = f.readlines()
            
        self.stats["total_lines"] = len(lines)
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
                
            line_lower = line.lower()
            
            if any(kw in line_lower for kw in ["panic", "bug", "segmentation fault", "general protection fault", "core dumped"]):
                self.results["CRITICAL"].append(line)
                self.stats["critical"] += 1
                self.results["ERROR"].append(line) # also counts as error
                self.stats["errors"] += 1
            
            elif any(kw in line_lower for kw in ["error", "fail", "killed process", "out of memory"]):
                self.results["ERROR"].append(line)
                self.stats["errors"] += 1
                
            elif any(kw in line_lower for kw in ["cpu frequency", "performance degraded", "dropping rate", "blocked for more than"]):
                self.results["PERFORMANCE"].append(line)
                self.stats["performance"] += 1
                self.results["WARNING"].append(line) # counts as warning
                self.stats["warnings"] += 1
                
            elif any(kw in line_lower for kw in ["warn", "deprecated", "critically low"]):
                self.results["WARNING"].append(line)
                self.stats["warnings"] += 1
                
            else:
                self.results["INFO"].append(line)

        return True

    def print_terminal_output(self):
        print(Style.BRIGHT + Fore.CYAN + "\n" + "="*50)
        print(Style.BRIGHT + Fore.CYAN + "      OS Crash Analyzer - Analysis Results")
        print(Style.BRIGHT + Fore.CYAN + "="*50 + "\n")

        if self.stats["critical"] > 0:
            print(Style.BRIGHT + Fore.RED + f"--- CRITICAL ISSUES / CRASHES DETECTED ({self.stats['critical']}) ---")
            for log in self.results["CRITICAL"]:
                print(Fore.RED + f"[CRITICAL] {log}")
            print()

        if self.stats["errors"] > 0:
            print(Style.BRIGHT + Fore.LIGHTRED_EX + f"--- ERRORS DETECTED ({self.stats['errors']}) ---")
            for log in self.results["ERROR"]:
                if log not in self.results["CRITICAL"]: # Don't print twice if already printed in critical
                    print(Fore.LIGHTRED_EX + f"[ERROR] {log}")
            print()

        if self.stats["performance"] > 0:
            print(Style.BRIGHT + Fore.YELLOW + f"--- PERFORMANCE ISSUES ({self.stats['performance']}) ---")
            for log in self.results["PERFORMANCE"]:
                print(Fore.YELLOW + f"[PERF] {log}")
            print()

        if self.stats["warnings"] > 0:
            print(Style.BRIGHT + Fore.LIGHTYELLOW_EX + f"--- WARNINGS DETECTED ({self.stats['warnings']}) ---")
            for log in self.results["WARNING"]:
                if log not in self.results["PERFORMANCE"]: # Don't print twice
                    print(Fore.LIGHTYELLOW_EX + f"[WARN] {log}")
            print()

        print(Style.BRIGHT + Fore.GREEN + "--- SUMMARY ---")
        print(f"Total Lines Processed : {self.stats['total_lines']}")
        print(f"Total Errors          : {self.stats['errors']}")
        print(f"Total Warnings        : {self.stats['warnings']}")
        print(f"Critical/Crashes      : {self.stats['critical']}")
        print(f"Performance Issues    : {self.stats['performance']}")
        print(Style.BRIGHT + Fore.CYAN + "\n" + "="*50 + "\n")

    def generate_report(self):
        with open(self.report_file, "w", encoding="utf-8") as f:
            f.write("="*50 + "\n")
            f.write("      OS Crash Analyzer - Summary Report\n")
            f.write("="*50 + "\n\n")

            f.write("--- SUMMARY ---\n")
            f.write(f"Total Lines Processed : {self.stats['total_lines']}\n")
            f.write(f"Total Errors          : {self.stats['errors']}\n")
            f.write(f"Total Warnings        : {self.stats['warnings']}\n")
            f.write(f"Critical/Crashes      : {self.stats['critical']}\n")
            f.write(f"Performance Issues    : {self.stats['performance']}\n\n")
            
            f.write("--- CRITICAL ISSUES / CRASHES ---\n")
            for log in self.results["CRITICAL"]:
                f.write(f"[CRITICAL] {log}\n")
            f.write("\n")
            
            f.write("--- ERRORS ---\n")
            for log in self.results["ERROR"]:
                f.write(f"[ERROR] {log}\n")
            f.write("\n")

            f.write("--- PERFORMANCE ISSUES ---\n")
            for log in self.results["PERFORMANCE"]:
                f.write(f"[PERF] {log}\n")
            f.write("\n")

            f.write("--- WARNINGS ---\n")
            for log in self.results["WARNING"]:
                f.write(f"[WARN] {log}\n")
            f.write("\n")
            
        print(Fore.GREEN + f"[*] Full summary saved to {self.report_file}\n")


if __name__ == "__main__":
    analyzer = LogAnalyzer()
    print(Style.BRIGHT + "[*] Starting OS Crash Analyzer...")
    success = analyzer.analyze()
    if success:
        analyzer.print_terminal_output()
        analyzer.generate_report()
