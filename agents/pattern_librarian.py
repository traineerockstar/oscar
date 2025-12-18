import os

class PatternLibrarian:
    def __init__(self, data_dir="FSD_PRO_DATA"):
        self.data_dir = data_dir
        self.files_map = []

    def classify_file(self, filename):
        tags = []
        name_lower = filename.lower()
        
        # Category Logic
        if "h20" in name_lower or "dishwasher" in name_lower:
            tags.append("Category: Dishwasher")
        elif "fridge" in name_lower or "freezer" in name_lower:
            tags.append("Category: Cooling")
        elif "dryer" in name_lower:
            tags.append("Category: Dryer")
        elif "washer" in name_lower or "washing" in name_lower:
            tags.append("Category: Washing Machine")
            
        # Brand Logic
        if "candy" in name_lower:
            tags.append("Brand: Candy")
        elif "hoover" in name_lower:
            tags.append("Brand: Hoover")
        elif "haier" in name_lower:
            tags.append("Brand: Haier")
            
        # Type Logic
        if "error" in name_lower or "fault" in name_lower:
            tags.append("Type: Error Codes")
        elif "service" in name_lower or "manual" in name_lower:
            tags.append("Type: Service Manual")
            
        return tags

    def index_files(self):
        """Walks the directory and tags files."""
        # Note: We assume the previous Librarian agent has already downloaded files.
        # This agent focuses on Indexing and Classification as requested.
        print(f"[@Librarian] Scanning local database: {self.data_dir}...")
        
        for root, dirs, files in os.walk(self.data_dir):
            for file in files:
                if file.startswith('.') or not file.lower().endswith('.pdf'):
                    continue
                    
                full_path = os.path.join(root, file)
                tags = self.classify_file(file)
                
                self.files_map.append({
                    "filename": file,
                    "path": full_path,
                    "tags": tags
                })
        
        return self.files_map

    def report_sample(self, count=5):
        print(f"\n[@Librarian] CLASSIFICATION REPORT (First {count} Files):")
        print("--------------------------------------------------")
        for i, item in enumerate(self.files_map[:count]):
            tag_str = ", ".join(item['tags']) if item['tags'] else "Generic / Unclassified"
            print(f"{i+1}. {item['filename']}")
            print(f"   [TAGS]: {tag_str}")
        print("--------------------------------------------------")

if __name__ == "__main__":
    lib = PatternLibrarian()
    lib.index_files()
    lib.report_sample()
