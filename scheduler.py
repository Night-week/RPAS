"""RPAS research source excerpt from simexp/R331/run.py."""

def upload(adapter,jobs,ready,rates,now,received,manifests,scope,delay):
    cutoff=now-delay
    urgency={}
    def key(flow):
        index,_=flow
        group=jobs[index]["group"]
        if group not in urgency:
            urgency[group]=sum(received.get(i,float("inf"))>cutoff for i in manifests[group])==1
        return urgency[group],-jobs[index]["group_start"]

    offered={}
    for flow in ready:
        index,stage=flow
        sender=("gateway",0) if stage==2 else ("device",jobs[index]["device"])
        previous=offered.setdefault(sender,flow)
        if scope in ("both","both_1ms",sender[0]) and key(flow)[0] and key(flow)>key(previous):
            offered[sender]=flow
    best={}
    for flow in offered.values():
        index,stage=flow
        channel=adapter.channel(jobs[index],stage)
        candidate=key(flow)
        if channel not in best or candidate>best[channel][0]:
            best[channel]=candidate,flow
    return [(flow,rates[channel]) for channel,(_,flow) in best.items()]
