import sys, traceback

def try_import(name):
    try:
        mod = __import__(name)
        ver = getattr(mod, '__version__', getattr(mod, 'version', 'unknown'))
        print(f'{name} ok {ver}')
    except Exception as e:
        print(f'{name} import failed: {e}')
        traceback.print_exc()

print('starting import checks')
try_import('numpy')
try_import('cv2')
try:
    from PIL import Image
    print('PIL ok', getattr(Image, '__version__', 'unknown'))
except Exception as e:
    print('PIL import failed:', e)
    traceback.print_exc()

print('sys.version:', sys.version)
print('done')
