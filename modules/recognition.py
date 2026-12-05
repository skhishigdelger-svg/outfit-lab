import os, json, re
from PIL import Image
from collections import Counter
COLOR_NAMES={"black":"black","white":"white","cream":"cream","beige":"beige","brown":"brown","gray":"gray","blue":"blue","navy":"navy","red":"red","pink":"pink","yellow":"yellow","green":"green","purple":"purple"}
def local_detect(image, filename=""):
    # Lightweight fallback: estimate dominant color and infer category from filename.
    img=image.convert("RGB").resize((80,80))
    colors=Counter()
    for r,g,b in img.getdata():
        if max(r,g,b)-min(r,g,b)<18:
            name="white" if (r+g+b)/3>205 else ("gray" if (r+g+b)/3>90 else "black")
        elif r>g*1.18 and r>b*1.12: name="red" if r>150 else "brown"
        elif r>g*1.08 and g>b*1.1: name="yellow" if r>160 else "brown"
        elif b>r*1.12 and b>g*1.03: name="blue"
        elif r>b*1.15 and g>b*1.1: name="pink" if r>170 else "brown"
        elif g>r*1.1 and g>b*1.05: name="green"
        else: name="beige"
        colors[name]+=1
    color=colors.most_common(1)[0][0]
    fn=filename.lower()
    category="tops"
    for word,cat in [("jean","bottoms"),("pant","bottoms"),("trouser","bottoms"),("skirt","bottoms"),("short","bottoms"),("dress","dresses"),("coat","outerwear"),("jacket","outerwear"),("hoodie","tops"),("shirt","tops"),("top","tops"),("shoe","shoes"),("boot","shoes"),("sneaker","shoes"),("bag","bags"),("watch","accessories")]:
        if word in fn: category=cat; break
    return {"name":os.path.splitext(os.path.basename(filename))[0].replace("_"," ").title() or "New item",
            "category":category,"color":color,"pattern":"plain","season":"all_season","gender":"all","brand":"","notes":""}
def vision_detect(image_bytes, filename=""):
    key=os.getenv("OPENAI_API_KEY")
    if not key: return None
    try:
        from openai import OpenAI
        import base64
        client=OpenAI(api_key=key)
        b64=base64.b64encode(image_bytes).decode()
        response=client.chat.completions.create(model=os.getenv("OPENAI_VISION_MODEL","gpt-4o-mini"),response_format={"type":"json_object"},
            messages=[{"role":"system","content":"Identify the single clothing/fashion item in the image. Return JSON with name, category (tops,bottoms,dresses,outerwear,shoes,bags,accessories,other), color (black,white,cream,beige,brown,gray,blue,navy,red,pink,yellow,green,purple,multicolor), pattern (plain,striped,plaid,floral,graphic,other_pattern), season (spring,summer,autumn,winter,all_season), gender (women,men,all), brand, notes. Do not guess brand if unclear."},
            {"role":"user","content":[{"type":"text","text":"Analyze this clothing item."},{"type":"image_url","image_url":{"url":f"data:image/jpeg;base64,{b64}"}}]}],temperature=0.1)
        data=json.loads(response.choices[0].message.content)
        return data
    except Exception:
        return None
