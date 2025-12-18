import re
import json
import os
from pypdf import PdfReader

class CodeBreaker:
    def __init__(self):
        self.mission_name = "Operation Deep Extract - Code Breaker"
        self.targets = [
            {
                "name": "Service Mode Sequence",
                "patterns": [
                    r"(?i)(key sequence|press and hold|service mode|autotest|configuration code)",
                    r"(?i)(entry|start).{0,20}(button|key)",
                ]
            },
            {
                "name": "Firmware Code",
                "patterns": [
                    r"(?i)(firmware|hex) code",
                    r"[0-9A-F]{4,8}"
                ]
            }
        ]
        self.findings = []

    def scan_file(self, file_path):
        """Scans a single file for key patterns."""
        print(f"[@Code_Breaker] Scanning: {os.path.basename(file_path)}...")
        content = ""
        
        if file_path.lower().endswith('.pdf'):
            content = self._extract_pdf_text(file_path)
        elif file_path.lower().endswith('.txt'):
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
            except Exception as e:
                print(f"Error reading text file: {e}")
        else:
            print(f"[@Code_Breaker] Unsupported file type: {file_path}")
            return

        self._analyze_content(file_path, content)

    def _extract_pdf_text(self, file_path):
        text = ""
        try:
            reader = PdfReader(file_path)
            for page in reader.pages:
                text += page.extract_text() + "\n"
        except Exception as e:
            print(f"Error reading PDF: {e}")
        return text

    def _analyze_content(self, file_path, content):
        filename = os.path.basename(file_path)
        
        # Split content into context windows/lines for better matching
        lines = content.split('\n')
        
        for i, line in enumerate(lines):
            for target in self.targets:
                for pattern in target['patterns']:
                    if re.search(pattern, line):
                        # Capture context (previous line + current + next line)
                        context = "\n".join(lines[max(0, i-1):min(len(lines), i+2)]).strip()
                        
                        match_data = {
                            "Agent": "Code_Breaker",
                            "Source File": filename,
                            "Category": target['name'],
                            "Trigger": pattern,
                            "Content": line.strip(),
                            "Context": context
                        }
                        
                        # Avoid duplicates
                        if match_data not in self.findings:
                            self.findings.append(match_data)
                            print(f"[@Code_Breaker] Match found in {filename}: {target['name']}")

    def generate_report(self, output_dir):
        """Compiles findings into the final JSON artifact."""
        output_path = os.path.join(output_dir, "service_modes_cheat_sheet.json")
        
        # Transform findings into the requested format:
        # { "Model": "Candy GrandO", "Entry": "Hold Start + Select Prog 2", "Test": "Autotest 1" }
        # Note: Since regex extraction is raw, we structure it as best as possible for now.
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(self.findings, f, indent=2)
        
        print(f"[@Code_Breaker] Mission Accomplished. Report saved to: {output_path}")

if __name__ == "__main__":
    # Test stub
    agent = CodeBreaker()
    # Mock usage
    # agent.scan_file("test_manual.pdf")
    # agent.generate_report("./")
