import os
import re
from pypdf import PdfReader

class TheMiner:
    def __init__(self):
        self.mission_name = "Oscar Knowledge Builder - The Miner"
        
        # Regex Patterns
        self.patterns = {
            "PartNumber": r"(?<!\d)(\d{8,10})(?!\d)", # 8-10 digit codes commonly used by Candy/Hoover/Haier
            "ErrorPattern": r"(?i)(E\d{1,2}|F\d{1,2}|Err\d{2})",
            "SymptomKeywords": [
                "not draining", "not filling", "not heating", "noisy", "leaking", 
                "vibration", "door locked", "stops mid cycle", "won't start"
            ]
        }
        
    def extract_text(self, path):
        try:
            reader = PdfReader(path)
            full_text = ""
            for i, page in enumerate(reader.pages):
                page_text = page.extract_text()
                if page_text:
                    full_text += f"\n[Page {i+1} | Source: {os.path.basename(path)}]\n{page_text}"
            return full_text
        except Exception as e:
            print(f"Error reading PDF {path}: {e}")
            return None

    def mine_parts_data(self, text, filename):
        """Extracts potential part rows."""
        parts = []
        lines = text.split('\n')
        for line in lines:
            # Look for lines containing an 8-10 digit number and some text
            match = re.search(self.patterns["PartNumber"], line)
            if match:
                part_code = match.group(1)
                # Cleaning the line to get description
                # Valid part lines usually have a Ref # (digits) + Code + Description
                description = line.replace(part_code, "").strip()
                
                # Filter out likely false positives (e.g., phone numbers, dates)
                if len(description) > 5 and not description.isdigit():
                     parts.append({
                         "Part Code": part_code,
                         "Description": description,
                         "Source": filename,
                         "Context": line.strip()
                     })
        return parts

    def mine_error_codes(self, text, filename):
        """Extracts error code blocks."""
        errors = []
        lines = text.split('\n')
        current_error = None
        buffer = []
        
        for i, line in enumerate(lines):
            match = re.search(self.patterns["ErrorPattern"], line)
            if match:
                # If we were tracking an error, save it
                if current_error:
                    errors.append({
                        "Code": current_error,
                        "Definition": "\n".join(buffer).strip(),
                        "Source": filename
                    })
                
                # Start new error
                current_error = match.group(1).upper()
                buffer = [line.replace(current_error, "").strip()]
            
            elif current_error:
                # Append to current error definition until we hit a blank line or new error
                if line.strip() == "":
                    # potential end of block?
                    pass 
                buffer.append(line.strip())
                
                # Safety valve: if buffer gets too long, assume we lost the thread
                if len(buffer) > 10:
                    errors.append({
                        "Code": current_error,
                        "Definition": "\n".join(buffer).strip(),
                        "Source": filename
                    })
                    current_error = None
                    buffer = []

        return errors

    def mine_procedures(self, text, filename):
        """Extracts text blocks under 'Troubleshooting' or procedure headers."""
        procedures = []
        lines = text.split('\n')
        capture = False
        buffer = []
        headers = ["troubleshooting", "test procedure", " disassembly", "service mode"]
        
        current_header = ""
        
        for line in lines:
            if any(h in line.lower() for h in headers) and len(line) < 50:
                if capture and buffer:
                     procedures.append({
                         "Type": current_header,
                         "Content": "\n".join(buffer),
                         "Source": filename
                     })
                     buffer = []
                
                capture = True
                current_header = line.strip()
                continue
                
            if capture:
                buffer.append(line)
                # heuristics to stop capturing
                if "page" in line.lower() and "[" in line:
                    pass # Keep page lines for context
        
        if capture and buffer:
             procedures.append({
                 "Type": current_header,
                 "Content": "\n".join(buffer),
                 "Source": filename
             })
             
        return procedures

