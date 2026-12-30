"""What the tests add to gcc's flags on macOS, whose compiler refuses the source's ELF section names
and, with -Werror, the names of gcc's own warnings. Empty elsewhere."""
import sys

HOST_FLAGS = ['-Dsection(x)=unused', '-Wno-unknown-warning-option'] if sys.platform == 'darwin' else []
