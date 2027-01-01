# Parts of this package may be in other directories of sys.path.  (The tests
# import this file as a module too, which has no __path__.)
if '__path__' in globals():
    __path__ = __import__('pkgutil').extend_path(__path__, __name__)

from .Shadow import __version__

# Void cython.* directives (for case insensitive operating systems).
from .Shadow import *


def load_ipython_extension(ip):
    """Load the extension in IPython."""
    from .Build.IpythonMagic import CythonMagics  # pylint: disable=cyclic-import
    ip.register_magics(CythonMagics)
