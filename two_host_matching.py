"""RPAS research source excerpt from realexp/mac-linux/R411/run.py."""

def select(ready, jobs, manifests, received, method):
    offered, heads = {}, {}
    for (index, stage), remaining in ready.items():
        if remaining <= 0:
            continue
        job = jobs[index]
        sender = ("gateway", 0) if stage == "relay" else ("device", job["device"])
        key = (len(manifests[job["group"]] - received) == 1, -job["start"])
        heads.setdefault(sender, (key, index, stage))
        if sender not in offered or (method == "both" and key[0] and key > offered[sender][0]):
            offered[sender] = (key, index, stage)
    best, head_best = {}, {}
    for key, index, stage in offered.values():
        if stage not in best or key > best[stage][0]:
            best[stage] = (key, index)
    for key, index, stage in heads.values():
        if stage not in head_best or key > head_best[stage][0]:
            head_best[stage] = (key, index)
    return {stage: index for stage, (_, index) in best.items()}, \
           {stage: index for stage, (_, index) in head_best.items()}
