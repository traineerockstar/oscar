# OPERATION: OSCAR KNOWLEDGE BUILDER

## SYSTEM INSTRUCTION
Build the core knowledge base for "Oscar," an AI assistant for Field Service Engineers.

## ACTION PLAN

### 1. INGEST & INDEX (@Librarian)
*   **Source:** `FSD_PRO_DATA`
*   **Classification Strategy:**
    *   *Service Manuals:* Contains "Service Manual", "Troubleshooting", "Guide".
    *   *Parts Lists:* Contains "Parts", "Exploded", "Spare", "BOM".
    *   *Fault Codes:* Contains "Error", "Fault", "Code".

### 2. EXTRACT STRUCTURED DATA (@The_Miner)
*   **Error Code Library:**
    *   Target: Tables with `Error Code` | `Description` | `Solution`.
    *   Output: `error_codes.json` mapping Code -> Context.
*   **Parts Database:**
    *   Target: Tabular rows with `Ref` | `Part Code (8-10 digits)` | `Description`.
    *   Output: `parts_database.json`.
*   **Diagnostic Procedures:**
    *   Target: Headers like "Troubleshooting", "Test Procedure".
    *   Output: `diagnostic_workflows.md`.

### 3. IDENTIFY PATTERNS (@The_Analyst)
*   **Symptom Mapping:**
    *   Map "Not draining" -> "E2" or "Drain Pump".
    *   Output: `symptom_map.json`.

### 4. OUTPUT FORMAT
*   Strict citation requirements: Every extracted fact must link to `{Source Document}`.

## GOAL
A queryable technical web (JSON/Markdown) answering: "What does F7 mean? What part do I need?"
