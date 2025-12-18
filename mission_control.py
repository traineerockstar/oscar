import os
from agents.librarian import Librarian
from agents.code_breaker import CodeBreaker
from agents.schematic_scanner import SchematicScanner
from agents.value_hunter import ValueHunter
from agents.safety_officer import SafetyOfficer

FOLDER_ID = "1ILcBgIOo_dcvDQUiFw1RbHMbd01ipjvA"
OSCAR_BRAIN_DIR = os.path.join("FSD_PRO_DATA", "OSCAR_BRAIN")
DATA_DIR = "FSD_PRO_DATA"

def main():
    print("==========================================")
    print("   OPERATION DEEP EXTRACT - MISSION CONTROL")
    print("==========================================")
    
    if not os.path.exists(OSCAR_BRAIN_DIR):
        os.makedirs(OSCAR_BRAIN_DIR)

    # 1. INDEX / ACQUIRE DATA
    print("\n[PHASE 1] Deploying @Librarian...")
    librarian = Librarian(base_dir=DATA_DIR)
    # Using the same folder ID, retry download since protections might be lifted
    files = librarian.download_folder(FOLDER_ID)
    
    # Filter out empty or temp files
    files = [f for f in files if os.path.isfile(f) and not os.path.basename(f).startswith('.')]

    if not files:
        print("[!] No files found. Aborting mission.")
        return

    print(f"[@Librarian] Index complete. {len(files)} files ready for processing.")

    # 2. SCAN - DEPLOY ALL AGENTS
    print("\n[PHASE 2] Mobilizing Extraction Team...")
    
    agents = [
        CodeBreaker(),
        SchematicScanner(),
        ValueHunter(),
        SafetyOfficer()
    ]
    
    for agent in agents:
        print(f"\n>>> Activating {agent.mission_name}...")
        for file_path in files:
            agent.scan_file(file_path)
        agent.generate_report(OSCAR_BRAIN_DIR)
    
    print("\n[MISSION STATUS] ALL OBJECTIVES COMPLETE.")
    print(f"Artifacts secured in: {OSCAR_BRAIN_DIR}")

if __name__ == "__main__":
    main()
