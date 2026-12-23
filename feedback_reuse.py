"""RPAS research source excerpt from simexp/R384/run.py."""

def make_collector(async_run, source):
    scope = dict(async_run['collect'].__globals__)
    adapted = source.replace('directory, rolling):','directory, rolling, reuse, main_ends):')
    adapted = adapted.replace('if step not in points:', 'actual = teacher(features) if features else None\n        if step not in points:')
    adapted = adapted.replace('return None','return actual')
    adapted = adapted.replace('            if len(pending) == 4:', """            if reuse and action == actual:
                results[step, action] = (main_ends, 0., [])
                continue
            if len(pending) == 4:""")
    exec(adapted,scope)
    return scope['collect']
