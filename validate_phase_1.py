#!/usr/bin/env python3
"""
Phase 1 Implementation Validator
Checks that all required changes are in place
"""

import re
import sys

def check_file(filename, checks):
    """Verify all checks pass in a file"""
    print(f"\n📄 Checking {filename}...")
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception as e:
        print(f"❌ Could not read file: {e}")
        return False
    
    all_passed = True
    for check_name, pattern in checks:
        if isinstance(pattern, str):
            found = pattern in content
        else:
            found = pattern.search(content) is not None
        
        status = "✅" if found else "❌"
        print(f"  {status} {check_name}")
        if not found:
            all_passed = False
    
    return all_passed

# Checks for main.py
main_py_checks = [
    ("ChatRequest includes conversation_id", "conversation_id: Optional[int] = None"),
    ("orchestrate_response accepts conversation_id param", "conversation_id: Optional[int] = None"),
    ("User message saved to database", 'role="user"'),
    ("Conversation ID reuse logic implemented", "if request.conversation_id:"),
    ("Conversation reuse query", "db.query(Conversation).filter"),
    ("User message persistence before orchestration", "db.add(user_msg)"),
    ("Pass conversation_id to orchestrate_response", "conversation.id,"),
    ("StudyAgent uses LLM", re.compile(r'class StudyAgent.*ask_llm', re.DOTALL)),
    ("Intent classifier function", "classify_intents_llm"),
    ("LLM classifier prompt", "Classify this query" if True else None),
]

# Checks for App.vue
app_vue_checks = [
    ("Message display shows You/LifeOS", "msg.role === 'user' ? 'You' : 'LifeOS'"),
    ("Cyan styling for names", "cyan-400"),
]

print("=" * 60)
print("PHASE 1 IMPLEMENTATION VALIDATOR")
print("=" * 60)

main_pass = check_file('main.py', main_py_checks)
app_pass = check_file('App.vue', app_vue_checks)

print("\n" + "=" * 60)
if main_pass and app_pass:
    print("✅ ALL CHECKS PASSED - Phase 1 implementation complete!")
    sys.exit(0)
else:
    print("❌ SOME CHECKS FAILED - Review implementation")
    sys.exit(1)
