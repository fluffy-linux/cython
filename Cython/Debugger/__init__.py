# Parts of this package may be in other directories of sys.path.  (The tests
# import this file as a module too, which has no __path__.)
if '__path__' in globals():
    __path__ = __import__('pkgutil').extend_path(__path__, __name__)
