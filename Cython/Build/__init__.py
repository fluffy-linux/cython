# Parts of this package may be in other directories of sys.path.  (The tests
# import this file as a module too, which has no __path__.)
if '__path__' in globals():
    __path__ = __import__('pkgutil').extend_path(__path__, __name__)

from .Dependencies import cythonize

__all__ = ["cythonize"]


def __getattr__(name):
    if name == 'build_ext':
        # Lazy import, fails if distutils is not available (in Python 3.12+).
        from .Distutils import build_ext
        return build_ext
    raise AttributeError("module '%s' has no attribute '%s'" % (__name__, name))
