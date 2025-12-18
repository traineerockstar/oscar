import os
import json

class TheStructurer:
    def __init__(self, output_dir="FSD_PRO_DATA/OSCAR_KNOWLEDGE_BASE"):
        self.output_dir = output_dir
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

    def build_knowledge_base(self, part_data, error_data, procedure_data):
        print(f"[@The_Structurer] Building Knowledge Base in {self.output_dir}...")

        # 1. Parts Database (JSON)
        parts_file = os.path.join(self.output_dir, "parts_database.json")
        with open(parts_file, 'w', encoding='utf-8') as f:
            json.dump(part_data, f, indent=2)
            
        # 1b. Parts Database (Markdown View)
        parts_md = os.path.join(self.output_dir, "parts_inventory.md")
        with open(parts_md, 'w', encoding='utf-8') as f:
            f.write("# OSCAR PARTS INVENTORY\n\n")
            f.write("| Part Code | Description | Source |\n")
            f.write("|-----------|-------------|--------|\n")
            # De-duplicate by code for the limited view
            seen = set()
            for p in part_data:
                if p['Part Code'] not in seen:
                    desc_short = p['Description'][:50].replace('\n', ' ')
                    f.write(f"| {p['Part Code']} | {desc_short} | {p['Source']} |\n")
                    seen.add(p['Part Code'])

        # 2. Error Library (JSON)
        error_file = os.path.join(self.output_dir, "error_library.json")
        with open(error_file, 'w', encoding='utf-8') as f:
            json.dump(error_data, f, indent=2)

        # 2b. Error Library (Markdown View)
        error_md = os.path.join(self.output_dir, "error_compendium.md")
        with open(error_md, 'w', encoding='utf-8') as f:
            f.write("# OSCAR ERROR COMPENDIUM\n\n")
            # Group by Code
            from collections import defaultdict
            grouped = defaultdict(list)
            for e in error_data:
                grouped[e['Code']].append(e)
                
            for code in sorted(grouped.keys()):
                f.write(f"## {code}\n")
                for entry in grouped[code]:
                    f.write(f"- **Source:** {entry['Source']}\n")
                    f.write(f"- **Context:**\n> {entry['Definition'].replace(chr(10), ' ')}\n\n")

        # 3. Procedures (Markdown)
        proc_md = os.path.join(self.output_dir, "diagnostic_workflows.md")
        with open(proc_md, 'w', encoding='utf-8') as f:
            f.write("# OSCAR DIAGNOSTIC WORKFLOWS\n\n")
            for proc in procedure_data:
                f.write(f"## {proc['Type']} (Source: {proc['Source']})\n")
                # Truncate potentially huge blocks
                content = proc['Content'][:2000] + "..." if len(proc['Content']) > 2000 else proc['Content']
                f.write(f"```text\n{content}\n```\n\n")

        print("[@The_Structurer] Build Complete.")
