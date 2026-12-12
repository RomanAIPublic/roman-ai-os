#!/usr/bin/env python3
"""Claude Code PreToolUse: ask user for potentially modifying tools.
Read-only hook. No disk writes. Conservative: asks for ALL shell / MCP calls.
Not a sandbox, anti-malware solution, or guard for user-executed commands.
"""
import json, sys, re

DANGEROUS = [
    r'\brm\s+-(?:\w*[rf]\w*|\w*[fr]\w*)\b',
    r'\bgit\s+reset\s+--hard\b',
    r'\bgit\s+clean\s+-\S*f\S*',
    r'\bgit\s+push\b[^\n]*\s--force(?:-with-lease)?\b',
    r'\bgit\s+branch\s+-D\b',
    r'\bdrop\s+(?:database|schema|table)\b',
    r'\btruncate\s+table\b',
]

def main():
    try:
        info = json.load(sys.stdin)
    except (ValueError, TypeError):
        # Never give explicit allow on unparseable input.
        print(json.dumps({'hookSpecificOutput': {
            'hookEventName':'PreToolUse','permissionDecision':'ask',
            'permissionDecisionReason':'Input-ul hookului nu a putut fi verificat.'}}))
        return
    name = info.get('tool_name','')
    inp = info.get('tool_input') or {}
    cmd = inp.get('command','') if isinstance(inp,dict) else ''
    if name in ('Bash','PowerShell') and isinstance(cmd,str):
        if any(re.search(pattern,cmd,re.IGNORECASE) for pattern in DANGEROUS):
            print(json.dumps({'hookSpecificOutput': {
                'hookEventName':'PreToolUse','permissionDecision':'deny',
                'permissionDecisionReason':'Comandă cu potențial distructiv: solicită un plan reversibil și execută manual dacă este absolut necesar.'}},ensure_ascii=False))
            return
    if name in ('Edit','Write','MultiEdit','NotebookEdit','Bash','PowerShell') or name.startswith('mcp__'):
        print(json.dumps({'hookSpecificOutput': {
            'hookEventName':'PreToolUse','permissionDecision':'ask',
            'permissionDecisionReason':'Politica proiectului: confirmă explicit fiecare operațiune cu potențial de modificare.'}},ensure_ascii=False))

if __name__ == '__main__':
    main()
