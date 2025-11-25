import sys
import os

# Add current directory to path
sys.path.append(os.getcwd())

try:
    from techniques import TechniqueRegistry
    print(f"Registry loaded. Techniques: {len(TechniqueRegistry.get_all())}")
    for t_id, t in TechniqueRegistry.get_all().items():
        print(f"- {t.name} ({t.category})")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
