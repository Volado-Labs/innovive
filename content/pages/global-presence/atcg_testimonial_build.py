import json,copy,secrets
d=json.load(open('el.json'))
idx={};parent={}
def walk(e,p=None):
    idx[e['id']]=e;parent[e['id']]=p
    for c in e.get('elements',[]): walk(c,e)
for e in d: walk(e)
used=set(idx)
def nid():
    while True:
        i=secrets.token_hex(4)[:7]
        if i not in used: used.add(i);return i
def reid(e):
    e=copy.deepcopy(e)
    def r(x):
        x['id']=nid()
        for c in x.get('elements',[]): r(c)
    r(e);return e
def font(size,weight='400',lh=1.65,color='#56607A',lhu='em'):
    return {"text_color":color,"typography_typography":"custom","typography_font_family":"Inter",
            "typography_font_size":{"unit":"px","size":size,"sizes":[]},"typography_font_weight":weight,
            "typography_line_height":{"unit":lhu,"size":lh,"sizes":[]}}

# 1) Asia-Pacific intro
s=idx['d94fe90']['settings']
assert 'Japan and South Korea' in s['editor']
s['editor']=s['editor'].replace('in Japan and South Korea','in Japan, South Korea, and Hong Kong and Macau')

# 2) ATCG partner card + button after the Oriental Giken button
col=idx['953d567']; kids=col['elements']
pos=[k['id'] for k in kids].index('eaa7421')
card=reid(idx['45e41dd']); btnbox=reid(idx['eaa7421'])
card['settings']['margin']={"unit":"px","top":"28","right":"0","bottom":"0","left":"0","isLinked":False}
img,txt=card['elements']
img['settings']['image']={"url":"https://innovive.com/wp-content/uploads/2026/12/atcg-logo-uniform.png","id":4401,"size":"","alt":"ATCG Limited logo","source":"library"}
txt['settings']['editor']='<p><span style="font-size:12px;color:#56607A">Hong Kong and Macau</span><br><strong>ATCG Limited</strong></p>'
b=btnbox['elements'][0]['settings']
b['text']='Visit ATCG'; b['link']={"url":"https://atcg.com.hk/","is_external":"on","nofollow":""}
kids[pos+1:pos+1]=[card,btnbox]

# 3) Testimonial section before Contact CTA
quote=("We’re incredibly proud of our partnership with Innovive. From the outset, it has felt like a true partnership, "
"with both businesses working closely together and sharing the same commitment to quality, innovation and exceptional customer service. "
"What we particularly value is the collaborative approach between our teams and the shared ambition to continually improve the experience "
"and solutions we provide to customers. Combining Innovive’s innovative product portfolio and expertise with Datesand’s knowledge of "
"the UK and Ireland market, established customer relationships and focus on service creates a really strong proposition. For us, this is "
"much more than a traditional supplier and distributor relationship. We see Innovive as a genuine strategic partner and are excited about "
"continuing to grow the partnership, developing new opportunities for the UK &amp; Ireland market and build on what we’ve already achieved together.")
eyebrow=copy.deepcopy(idx['a34a8bc']); eyebrow['id']=nid()
eyebrow['settings']['title']='<span style="color:#005287">&#9679;</span>&nbsp;&nbsp;PARTNER PERSPECTIVE'
h2=copy.deepcopy(idx['e275dc7']); h2['id']=nid(); h2['settings']['title']='What our partners say'
head={"id":nid(),"elType":"container","isInner":True,"settings":copy.deepcopy(idx['783f793']['settings']),"elements":[eyebrow,h2]}
qw={"id":nid(),"elType":"widget","widgetType":"text-editor","isInner":False,"elements":[],
    "settings":{"editor":f"<p>“{quote[0:]}”</p>".replace('“We’re','“We’re',1),
                **font(19,'400',1.7,'#0E1733'),"typography_font_size_mobile":{"unit":"px","size":17,"sizes":[]}}}
logo=reid(idx['88df915'])
logo['settings']['image']['alt']='Datesand logo'
attr={"id":nid(),"elType":"widget","widgetType":"text-editor","isInner":False,"elements":[],
      "settings":{"editor":'<p><strong>Ryan Hill</strong><br><span style="color:#56607A">UK &amp; Ireland Sales Director, Datesand Ltd</span></p>',**font(15,'400',1.5,'#0E1733')}}
who={"id":nid(),"elType":"container","isInner":True,"elements":[logo,attr],"settings":{
     "content_width":"full","flex_direction":"row","flex_align_items":"center","flex_gap":{"unit":"px","size":18,"column":"18","row":"18","isLinked":True},
     "padding":{"unit":"px","top":"28","right":"0","bottom":"0","left":"0","isLinked":False},
     "margin":{"unit":"px","top":"32","right":"0","bottom":"0","left":"0","isLinked":False},
     "border_border":"solid","border_width":{"unit":"px","top":"1","right":"0","bottom":"0","left":"0","isLinked":False},"border_color":"#DCE3F0"}}
card2={"id":nid(),"elType":"container","isInner":True,"elements":[qw,who],"settings":{
     "content_width":"full","flex_direction":"column",
     "padding":{"unit":"px","top":"56","right":"64","bottom":"48","left":"64","isLinked":False},
     "padding_mobile":{"unit":"px","top":"32","right":"24","bottom":"32","left":"24","isLinked":False},
     "border_radius":{"unit":"px","top":"20","right":"20","bottom":"20","left":"20","isLinked":True},
     "background_background":"classic","background_color":"#FFFFFF","border_border":"solid","border_width":{"unit":"px","top":"1","right":"1","bottom":"1","left":"1","isLinked":True},"border_color":"#E1E7F2"}}
sec={"id":nid(),"elType":"container","isInner":False,"elements":[head,card2],"settings":{
     "content_width":"boxed","boxed_width":{"unit":"px","size":1280,"sizes":[]},"flex_direction":"column",
     "padding":{"unit":"px","top":"128","right":"40","bottom":"96","left":"40","isLinked":False},
     "padding_tablet":{"unit":"px","top":"96","right":"30","bottom":"72","left":"30","isLinked":False},
     "padding_mobile":{"unit":"px","top":"72","right":"20","bottom":"56","left":"20","isLinked":False},
     "flex_gap":{"unit":"px","size":0,"column":"0","row":"0","isLinked":True},
     "background_background":"classic","background_color":"#FFFFFF","_element_id":"testimonials","_title":"Testimonials"}}
top=[e['id'] for e in d].index('86f8c04'); d.insert(top,sec)
out=json.dumps(d,separators=(',',':'),ensure_ascii=True)
json.dump({"meta":{"_elementor_data":out,"_elementor_edit_mode":"builder"}},open('payload.json','w'))
print('ok',len(out),'section',sec['id'],'card',card['id'])
