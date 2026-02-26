import importlib, traceback
try:
    m = importlib.import_module('tax_calculator')
    names = sorted([n for n in dir(m) if not n.startswith('_')])
    print('MODULE_OK', names)
    for n in names:
        print(n, '->', type(getattr(m,n)))
except Exception as e:
    print('EXCEPTION', type(e), e)
    traceback.print_exc()

# Show file content for debugging
try:
    print('\n--- file content ---')
    with open('tax_calculator.py','r',encoding='utf-8') as f:
        print(f.read())
except Exception as e:
    print('Could not read file:', e)
