import os
from agents.pattern_librarian import PatternLibrarian
from agents.the_miner import TheMiner
from agents.the_scientist import TheScientist
from agents.librarian import Librarian as BaseLibrarian # Re-use download logic

FOLDER_ID = "1ILcBgIOo_dcvDQUiFw1RbHMbd01ipjvA"

def main():
    print("==============================================")
    print("   OPERATION PATTERN HUNTER - COMMAND CENTER")
    print("==============================================")

    # 0. Ensure Data Presence (Optional re-download to be sure)
    # logic: if FSD_PRO_DATA is empty, run base librarian. 
    # For now, we assume data exists from Phase 1, but we can trigger a refresh if needed.
    # base_lib = BaseLibrarian()
    # base_lib.download_folder(FOLDER_ID) 

    # 1. THE SCOUT
    print("\n[PHASE 1] Deploying @Librarian (The Scout)...")
    librarian = PatternLibrarian()
    files_map = librarian.index_files()
    
    # IMMEDIATE COMMAND: Report first 5
    librarian.report_sample(5)

    if not files_map:
        print("[!] No files found to process.")
        return

    # 2. THE MINER
    print("\n[PHASE 2] Deploying @The_Miner...")
    miner = TheMiner()
    
    # Process all files
    for file_entry in files_map:
        miner.scan_file(file_entry)

    # 3. THE SCIENTIST
    print("\n[PHASE 3] Deploying @The_Scientist...")
    scientist = TheScientist()
    findings = miner.export_findings()
    scientist.analyze_and_publish(findings)

    print("\n[MISSION COMPLETE] Pattern Hunter has stood down.")

if __name__ == "__main__":
    main()
