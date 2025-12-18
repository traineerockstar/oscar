import os
from agents.pattern_librarian import PatternLibrarian
from agents.the_miner import TheMiner
from agents.the_structurer import TheStructurer

def main():
    print("==============================================")
    print("      OSCAR KNOWLEDGE BUILDER")
    print("==============================================")
    
    # 1. INDEX
    print("\n[PHASE 1] Indexing...")
    librarian = PatternLibrarian()
    files_map = librarian.index_files()
    print(f"Index complete: {len(files_map)} files found.")
    
    # 2. MINE
    print("\n[PHASE 2] Mining Structured Data...")
    miner = TheMiner()
    
    all_parts = []
    all_errors = []
    all_procedures = []
    
    for file_entry in files_map:
        print(f"Processing: {file_entry['filename']}...")
        text = miner.extract_text(file_entry['path'])
        
        if not text:
            continue
            
        # Mine Parts
        parts = miner.mine_parts_data(text, file_entry['filename'])
        if parts:
            all_parts.extend(parts)
            print(f"  > Found {len(parts)} potential parts.")
            
        # Mine Errors
        errors = miner.mine_error_codes(text, file_entry['filename'])
        if errors:
            all_errors.extend(errors)
            print(f"  > Found {len(errors)} error instances.")
            
        # Mine Procedures
        procs = miner.mine_procedures(text, file_entry['filename'])
        if procs:
            all_procedures.extend(procs)
            print(f"  > Found {len(procs)} procedures.")

    # 3. STRUCTURE
    print("\n[PHASE 3] Structuring Knowledge Base...")
    structurer = TheStructurer()
    structurer.build_knowledge_base(all_parts, all_errors, all_procedures)
    
    print("\n[MISSION COMPLETE] Knowledge Base Built.")

if __name__ == "__main__":
    main()
