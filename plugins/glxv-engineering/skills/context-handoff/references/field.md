# Checkpoint format and recovery


A useful record includes the goal and criterion, state (branch, HEAD, relevant changes), decision and rationale, dependencies and permissions, test with result and evidence, unresolved failure, next operation, and stopping condition. The following example creates a manifest alongside an existing note.

```powershell
python <skill>/scripts/checkpoint.py save . andamento.json andamento.md src/main.java
python <skill>/scripts/checkpoint.py check . andamento.json
```

Exit code 2 indicates a mismatch or input error. The manifest contains only hashes and relative paths. It cannot recover lost content or prove that a test still passes under another JVM. When transferring work between machines, also specify the runtime version. In a shared repository, use a permitted private directory or leave the note in the conversation.
