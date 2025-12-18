import os
import re
from pypdf import PdfReader
import json

class ValueHunter:
    def __init__(self):
        self.mission_name = "Operation Deep Extract - Value Hunter"
        self.targets = [
            {
                "name": "NTC Chart",
                "patterns": [
                    r"(?i)(ntc|temperature).{0,20}(resistance|ohm|k\u03a9)",
                    r"(?i)table.{0,20}(temp|res)",
                ]
            },
            {
                "name": "Component Load",
                "patterns": [
                    r"(?i)(heater|pump|valve).{0,30}(\d+).{0,5}(\u03a9|ohm)",
                    r"(?i)winding resistance",
                ]
            }
        ]
        self.findings = []

    def scan_file(self, file_path):
        print(f"[@Value_Hunter] Scanning: {os.path.basename(file_path)}...")
        
        content = ""
        if file_path.lower().endswith('.pdf'):
            content = self._extract_pdf_text(file_path)
        else:
            return # Skip non-pdf for now or add text support if needed

        self._analyze_content(file_path, content)

    def _extract_pdf_text(self, file_path):
        text = ""
        try:
            reader = PdfReader(file_path)
            for page in reader.pages:
                text += page.extract_text() + "\n"
        except Exception:
            pass # items usually logged by other agents if corrupt
        return text

    def _analyze_content(self, file_path, content):
        lines = content.split('\n')
        for i, line in enumerate(lines):
            for target in self.targets:
                for pattern in target['patterns']:
                    if re.search(pattern, line):
                        self.findings.append({
                            "Agent": "Value_Hunter",
                            "Source File": os.path.basename(file_path),
                            "Category": target['name'],
                            "Value Context": line.strip()
                        })

    def generate_report(self, output_dir):
        output_path = os.path.join(output_dir, "component_values_master.json")
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(self.findings, f, indent=2)
        print(f"[@Value_Hunter] Data Secured. Report: {output_path}")
