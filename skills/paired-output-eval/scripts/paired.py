"""Paired comparison of frozen labels or verified per-item grades. Standard library only."""
import json
import sys
from collections import Counter, defaultdict


def check(ok, msg):
    if not ok:
        raise ValueError(msg)


def unique(pairs):
    out = {}
    for k, v in pairs:
        check(k not in out, "duplicate JSON key: " + k)
        out[k] = v
    return out


def string(x):
    return isinstance(x, str) and bool(x.strip()) and x == x.strip()


def labels(x):
    return isinstance(x, list) and all(string(y) for y in x) and len(set(x)) == len(x)


def evaluate(data):
    mode = data['mode']
    check(mode in ('labels', 'grades'), 'invalid mode')
    versions = data['versions']
    check(isinstance(versions, list) and len(versions) == 2 and
          all(map(string, versions)) and versions[0] != versions[1], 'two distinct versions required')
    keys = ['manifest', 'before', 'after']
    groups = []
    for k in keys:
        check(isinstance(data[k], list), k+' must be a list')
        g = defaultdict(list)
        for row in data[k]:
            check(isinstance(row, dict) and string(row.get('id')), k+' needs stable string IDs')
            g[row['id']].append(row)
        groups.append(g)
    manifest, old, new = groups
    check(manifest, "empty manifest")
    excluded = {}
    outcomes = {k: [] for k in ['both_pass', 'gain', 'loss', 'both_fail']}
    details = []
    totals = [Counter(), Counter()]
    failures = [Counter(), Counter()]
    for i in sorted(set(manifest) | set(old) | set(new)):
        bad = []
        if i not in manifest:
            bad.append('outside_manifest')
        for key, g in zip(keys, groups):
            if len(g.get(i, [])) > 1:
                bad.append('duplicate_'+key)
        if bad:
            excluded[i] = bad
            continue
        ref = manifest[i][0]
        if not all(string(ref.get(k)) for k in ('input','rubric')):
            bad.append('missing_reference')
        if ref.get('confirmed') is not True or (mode == 'labels' and not labels(ref.get('truth'))):
            bad.append('unconfirmed_truth_or_rubric')
        rows = [old.get(i,[None])[0], new.get(i,[None])[0]]
        for side, r, v in zip(keys[1:],rows,versions):
            if r is None:
                continue
            if r.get('status') not in ('ok','timeout','empty','error','missing'):
                bad.append(side+'_unknown_status')
            if mode == 'grades' and r.get('status') == 'ok' and type(r.get('pass')) is not bool:
                bad.append(side+'_ungraded')
            for k, val in [('input',ref.get('input')), ('rubric',ref.get('rubric')), ('version',v)]:
                if r.get(k) != val:
                    bad.append(side+'_'+k+'_mismatch')
            if 'truth' in r and (mode != 'labels' or not labels(r['truth']) or
                    not labels(ref.get('truth')) or set(r['truth']) != set(ref['truth'])):
                bad.append(side+'_truth_mismatch')
        if bad:
            excluded[i] = bad
            continue
        result = []
        for j, r in enumerate(rows):
            state = r.get('status') if r is not None else 'missing'
            if state not in ('ok','timeout','empty','error','missing'):
                state = 'invalid'
            if state == 'ok':
                valid = labels(r.get('pred')) if mode == 'labels' else type(r.get('pass')) is bool
                if not valid:
                    state = 'invalid'
            row_result = {}
            if mode == 'labels':
                actual = set(r['pred']) if state == 'ok' else set()
                expected = set(ref['truth'])
                correct = state == 'ok' and actual == expected
                counts = dict(tp=len(actual & expected),fp=len(actual-expected),fn=len(expected-actual))
                totals[j].update(counts)
                row_result.update(counts)
            else:
                correct = state == 'ok' and r['pass']
            if state != 'ok':
                failures[j][state] += 1
            totals[j]['passed'] += int(correct)
            row_result.update({'status':state, 'pass':correct})
            result.append(row_result)
        a,b = [r['pass'] for r in result]
        outcome = ('both_pass' if b else 'loss') if a else ('gain' if b else 'both_fail')
        outcomes[outcome].append(i)
        details.append(dict(id=i,before=result[0],after=result[1],outcome=outcome))
    n = len(details)
    def div(a,b):
        return a/b if b else None
    metrics = []
    for j,t in enumerate(totals):
        m = dict(version=versions[j],passed=t['passed'],rate=div(t['passed'],n),failures=dict(failures[j]))
        if mode == 'labels':
            m.update(tp=t['tp'],fp=t['fp'],fn=t['fn'],
                     precision=div(t['tp'],t['tp']+t['fp']),recall=div(t['tp'],t['tp']+t['fn']))
        metrics.append(m)
    return dict(mode=mode,manifest_ids=len(manifest),comparable=n,
                excluded=excluded,metrics=metrics,outcomes=outcomes,
                delta_pp=div(100*(totals[1]['passed']-totals[0]['passed']),n),details=details)


if __name__ == '__main__':
    if len(sys.argv)!=2:
        sys.exit('usage: python3 paired.py input.json')
    try:
        with open(sys.argv[1],encoding='utf-8-sig') as f:
            data=json.load(f,object_pairs_hook=unique)
        print(json.dumps(evaluate(data),ensure_ascii=False,indent=2,allow_nan=False))
    except (KeyError, ValueError, TypeError, OSError) as err:
        sys.exit('Invalid paired data: '+str(err))
