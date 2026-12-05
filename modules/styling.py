from itertools import product
def score_combo(items, aesthetic, occasion, temp):
    colors=[x["color"] for x in items]
    score=10
    if len(set(colors))<=3: score+=3
    if aesthetic.lower().startswith("clueless") and any(x["pattern"]=="plaid" for x in items): score+=5
    if temp<=0 and any(x["category"]=="outerwear" for x in items): score+=5
    if temp>=22 and any(x["season"]=="summer" for x in items): score+=2
    if occasion in ("work","university") and any(x["category"]=="shoes" for x in items): score+=2
    return score
def generate(items,aesthetic,occasion,temp,limit=6):
    tops=[x for x in items if x["category"]=="tops"]
    bottoms=[x for x in items if x["category"]=="bottoms"]
    dresses=[x for x in items if x["category"]=="dresses"]
    outer=[x for x in items if x["category"]=="outerwear"]
    shoes=[x for x in items if x["category"]=="shoes"]
    looks=[]
    bases=[]
    for t in tops:
        for b in bottoms: bases.append([t,b])
    bases += [[d] for d in dresses]
    for base in bases:
        choices=[base]
        if outer: choices=[base+[o] for o in outer[:4]]
        for combo in choices:
            if shoes:
                for shoe in shoes[:5]:
                    full=combo+[shoe]
                    looks.append((score_combo(full,aesthetic,occasion,temp),full))
            else: looks.append((score_combo(combo,aesthetic,occasion,temp),combo))
    unique={}
    for score,combo in looks:
        key=tuple(x["id"] for x in combo)
        unique[key]=(score,combo)
    ranked=sorted(unique.values(),key=lambda x:x[0],reverse=True)
    results=[]
    for score,combo in ranked[:limit]:
        categories={x["category"] for x in combo}
        addons=[]
        if "bags" not in categories: addons.append("A coordinating bag")
        if "accessories" not in categories: addons.append("Simple jewelry or a watch")
        if temp<5 and "outerwear" not in categories: addons.append("A warm coat or jacket")
        results.append({"score":score,"items":combo,"addons":addons})
    return results
