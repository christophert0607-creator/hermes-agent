import sys
sys.path.insert(0, ".")
from hermes_cli.auth import get_auth_status
print(get_auth_status("antigravity"))
