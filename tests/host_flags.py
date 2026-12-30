"""What the tests add to gcc's flags on macOS, whose compiler refuses the source's ELF section names. Empty elsewhere."""
import sys

HOST_FLAGS = ['-Dsection(x)=unused'] if sys.platform == 'darwin' else []
