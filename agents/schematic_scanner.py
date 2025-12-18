import os
import re
from pypdf import PdfReader

class SchematicScanner:
    def __init__(self):
        self.mission_name = "Operation Deep Extract - Schematic Scanner"
        self.targets = [
            "PCB Pinout", "CN1", "J3", "Connection Point",
            "Exploded View", "Chassis Layout", "Wiring Diagram"
        ]
        self.findings = []

    def scan_file(self, file_path):
        """Scans a file for visual technical data references."""
        print(f"[@Schematic_Scanner] Scanning: {os.path.basename(file_path)}...")
        
        if not file_path.lower().endswith('.pdf'):
            return

        try:
            reader = PdfReader(file_path)
            for page_num, page in enumerate(reader.pages):
                text = page.extract_text()
                if not text:
                    continue
                
                # Check for keywords on the page
                for target in self.targets:
                    if target.lower() in text.lower():
                        # In a real scenario, we might check for images using page.images
                        # Here we log the page reference
                        self.findings.append({
                            "Agent": "Schematic_Scanner",
                            "Source File": os.path.basename(file_path),
                            "Category": "Visual Artifact",
                            "Type": target,
                            "Location": f"Page {page_num + 1}"
                        })
                        print(f"[@Schematic_Scanner] Found {target} on Page {page_num + 1}")

        except Exception as e:
            print(f"Error scanning PDF: {e}")

    def generate_report(self, output_dir):
        """Compiles findings into the visual index."""
        import json
        output_path = os.path.join(output_dir, "visual_index.json")
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(self.findings, f, indent=2)
        print(f"[@Schematic_Scanner] Index compiled. Saved to: {output_path}")
