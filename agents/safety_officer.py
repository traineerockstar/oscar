import os
import re
from pypdf import PdfReader

class SafetyOfficer:
    def __init__(self):
        self.mission_name = "Operation Deep Extract - Safety Officer"
        self.targets = [
            r"(?i)emergency door",
            r"(?i)manual drain",
            r"(?i)pull cord",
            r"(?i)service bulletin",
            r"(?i)safety precaution"
        ]
        self.findings = []

    def scan_file(self, file_path):
        print(f"[@Safety_Officer] Scanning: {os.path.basename(file_path)}...")
        content = ""
        if file_path.lower().endswith('.pdf'):
            content = self._extract_pdf_text(file_path)
        else:
            return

        self._analyze_content(file_path, content)

    def _extract_pdf_text(self, file_path):
        text = ""
        try:
            reader = PdfReader(file_path)
            for page in reader.pages:
                text += page.extract_text() + "\n"
        except Exception:
            pass
        return text

    def _analyze_content(self, file_path, content):
        lines = content.split('\n')
        for i, line in enumerate(lines):
            for pattern in self.targets:
                if re.search(pattern, line):
                    # Capture a larger context block for safety procedures
                    context_start = max(0, i - 2)
                    context_end = min(len(lines), i + 5)
                    context = "\n".join(lines[context_start:context_end])
                    
                    self.findings.append(f"Source: {os.path.basename(file_path)}\nTopic: {line.strip()}\nContext:\n{context}\n{'-'*40}\n")
                    # Break to match only first pattern per line to avoid dupes
                    break

    def generate_report(self, output_dir):
        output_path = os.path.join(output_dir, "emergency_procedures.txt")
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write("OSCAR EMERGENCY PROCEDURES & SAFETY PROTOCOLS\n")
            f.write("=============================================\n\n")
            for finding in self.findings:
                f.write(finding)
        print(f"[@Safety_Officer] Safety Compendium compiled: {output_path}")
