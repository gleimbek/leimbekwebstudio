import re
SRC='/home/claude/src/site/src/css/site.css'
WL={'wrap','btn','btn-gold','btn-ghost','btn-sm','top','brand','nav','lang','menu-btn','hero','promise','lede','ctas','hl','showcase','sc-back','sc-front','sc-phone','browser','browser-bar','phone','trust'}
css=re.sub(r'/\*.*?\*/','',open(SRC).read(),flags=re.S)
def blocks(s):
    i=0;out=[]
    while i<len(s):
        j=s.find('{',i)
        if j<0:break
        sel=s[i:j].strip();d=1;k=j+1
        while d:
            c=s[k]; d+= (c=='{')-(c=='}'); k+=1
        out.append((sel,s[j+1:k-1]));i=k
    return out
def ren(t):
    t=re.sub(r'\.([a-zA-Z][\w-]*)',lambda m:'.o-'+m[1] if m[1] in WL else m[0],t)
    return t
def ok(sel):
    cls=set(re.findall(r'\.([a-zA-Z][\w-]*)',sel))
    return bool(cls) and cls<=WL and not sel.startswith('@')
out=[]
for sel,body in blocks(css):
    if sel==':root':
        out.append(':root{'+re.sub(r'--([\w-]+)',r'--o-\1',body)+'}');continue
    if sel.startswith('@media'):
        inner=[f'{ren(s)}{{{re.sub(chr(45)*2+r"([\w-]+)",chr(45)*2+"o-"+chr(92)+"1",b)}}}' for s,b in blocks(body) if ok(s)]
        if inner: out.append(sel+'{'+''.join(inner)+'}')
        continue
    if ok(sel):
        out.append(ren(sel)+'{'+body+'}')
css2='\n'.join(out)
css2=re.sub(r'var\(--([\w-]+)',r'var(--o-\1',css2).replace('--o-o-','--o-')
css2=re.sub(r'(?<!var\()--(?!o-)([\w-]+)\s*:',r'--o-\1:',css2)
extra='''
.o-hero h1{font-family:"Cormorant",Garamond,"Times New Roman",serif;font-weight:600;line-height:1.06;letter-spacing:-.005em;margin:0;text-wrap:balance}
.o-hero p{margin:0}.o-hero img,.o-top img{display:block}
.o-hero .o-promise{justify-content:center;text-align:center;margin-inline:auto}
.o-hero .o-lede,.o-hero .o-promise{font-family:"Source Sans",system-ui,sans-serif}
.o-top,.o-top *,.o-hero *,.o-trust *{box-sizing:border-box}
.o-top{font-family:"Source Sans",system-ui,sans-serif;line-height:1.5}
.o-mp{display:none}.o-mp:not([hidden]){display:flex;flex-direction:column;position:absolute;top:100%;left:0;right:0;background:var(--o-ink);padding:8px 20px 20px;border-bottom:1px solid var(--o-ink-line)}
.o-mp a{color:#d8deef;text-decoration:none;font-weight:600;font-size:18px;padding:14px 0;border-bottom:1px solid var(--o-ink-line)}
.o-mp a[aria-current="page"]{color:var(--o-gold)}
.o-trust{font-family:"Source Sans",system-ui,sans-serif}
.o-gsec{padding:72px 0 56px;background:#fff;font:400 18px/1.6 "Source Sans",system-ui,sans-serif;color:#0f1f3d}
.o-gsec *{box-sizing:border-box}
.o-sec-head{max-width:740px;margin:0 auto 48px;text-align:center}
.o-sec-head h2{font-family:"Cormorant",Garamond,"Times New Roman",serif;font-weight:600;font-size:clamp(36px,4.4vw,56px);line-height:1.06;letter-spacing:-.005em;margin:0;text-wrap:balance}
.o-sec-head p{font-size:20px;color:#586178;margin:16px 0 0;text-wrap:balance}
.o-gains{display:grid;grid-template-columns:repeat(2,1fr);gap:20px}
.o-gain{display:flex;gap:18px;align-items:flex-start;background:#fff;border-radius:14px;padding:24px;border:1px solid #dfe3ee}
.o-gain .i{flex:none;width:56px;height:56px;border-radius:16px;background:#0A1630;color:#E8B54A;display:flex;align-items:center;justify-content:center}
.o-gain h3{font:700 21px/1.25 "Source Sans",system-ui,sans-serif;margin:0 0 6px;color:#0f1f3d;text-wrap:wrap}
.o-gain p{margin:0;color:#586178}
@media(max-width:1020px){.o-gains{grid-template-columns:1fr}}
.o-gsec+.sec{padding-top:56px}
.pc .price{display:block;margin-top:auto}
.pc .price small{display:block;min-height:40px;margin-top:8px;font-size:14px;font-weight:400;line-height:1.35;color:#4A5468}
.pc>.bd>p.muted{flex:1}
.o-svcs{display:flex;flex-wrap:wrap;justify-content:center;gap:24px;max-width:1160px;margin:0 auto}
.o-svc{flex:0 1 calc((100% - 48px)/3);min-width:300px;background:#fff;border:1px solid #dfe3ee;border-radius:14px;padding:28px;display:flex;flex-direction:column;gap:12px;color:#0f1f3d;box-sizing:border-box}
.o-svc .i{width:56px;height:56px;border-radius:16px;background:#0A1630;color:#E8B54A;display:flex;align-items:center;justify-content:center}
.o-svc h3{font:600 28px/1.1 "Cormorant",Garamond,Georgia,serif;margin:6px 0 0;text-wrap:wrap}
.o-svc .d{margin:0;color:#586178;font-size:17px}
.o-svc ul{margin:4px 0 0}
.o-steps{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(4,1fr);gap:20px;max-width:1160px;margin-inline:auto}
.o-steps li{background:#fff;border:1px solid #dfe3ee;border-radius:14px;padding:26px 22px;color:#0f1f3d;font:400 16px/1.6 "Source Sans",system-ui,sans-serif}
.o-n{display:grid;place-items:center;width:44px;height:44px;border-radius:50%;background:#0f1f3d;color:#E8B54A;font:600 24px/1 "Cormorant",Garamond,Georgia,serif;margin-bottom:16px}
.o-steps h3{font:700 20px/1.25 "Source Sans",system-ui,sans-serif;margin:0 0 8px;color:#0f1f3d}
.o-steps p{margin:0;color:#586178;font-size:16px}
@media(max-width:1020px){.o-steps{grid-template-columns:1fr 1fr}}
@media(max-width:560px){.o-steps{grid-template-columns:1fr}}
.o-pj{flex:0 1 calc((100% - 48px)/3);min-width:300px;background:#fff;border:1px solid #dfe3ee;border-radius:14px;overflow:hidden;display:flex;flex-direction:column;color:#0f1f3d;box-sizing:border-box}
.o-pj img{display:block;width:100%;aspect-ratio:16/10;object-fit:cover;object-position:left top}
.o-pj .b{padding:22px 24px 26px;display:flex;flex-direction:column;gap:8px;flex:1}
.o-pj .k{margin:0;font:600 14px/1.3 "Source Sans",system-ui,sans-serif;color:#8A5F0B}
.o-pj h3{font:600 28px/1.1 "Cormorant",Garamond,Georgia,serif;margin:0;text-wrap:wrap}
.o-pj .d{margin:0 0 6px;color:#586178;font:400 17px/1.55 "Source Sans",system-ui,sans-serif}
.o-who{background:#fff;font:400 18px/1.6 "Source Sans",system-ui,sans-serif;color:#0f1f3d}
.o-who *{box-sizing:border-box}
.o-team{display:grid;grid-template-columns:1fr 1fr;gap:24px;max-width:1160px;margin:0 auto}
.o-person{display:grid;grid-template-columns:210px 1fr;gap:24px;align-items:start;background:#fff;border:1px solid #dfe3ee;border-radius:14px;padding:20px}
.o-person .t{padding-top:8px}
.o-person.rev{grid-template-columns:1fr 210px}
.o-person.rev img{order:2}
.o-person img{width:100%;aspect-ratio:4/5;object-fit:cover;object-position:center 20%;border-radius:10px;display:block}
.o-person h3{font:600 32px/1.1 "Cormorant",Garamond,Georgia,serif;margin:0}
.o-person .r{margin:4px 0 12px;color:#8A5F0B;font-weight:600;font-size:16px}
.o-person .t p:last-child{margin:0;color:#586178;font-size:16px;line-height:1.6}
@media(max-width:1020px){.o-team{grid-template-columns:1fr}}
@media(max-width:560px){.o-person,.o-person.rev{grid-template-columns:1fr}.o-person.rev img{order:0}.o-person img{max-width:260px}}
.o-teamcol{display:flex;flex-direction:column;gap:24px;max-width:1000px;margin:0 auto}
.o-person.big{grid-template-columns:300px 1fr;gap:32px;padding:24px;align-items:center}
.o-person.big.rev{grid-template-columns:1fr 300px}
.o-person.big .t{padding-top:0}
.o-person.big .t p:nth-of-type(2){font-size:18px;margin:0 0 14px;color:#586178}
.o-chips{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:8px}
.o-chips li{background:#F4F5F8;border:1px solid #dfe3ee;border-radius:999px;padding:6px 14px;font-size:15px;color:#0f1f3d}
@media(max-width:760px){.o-person.big,.o-person.big.rev{grid-template-columns:1fr}.o-person.big.rev img{order:0}.o-person.big img{max-width:300px}}
.shr{gap:12px}
a.o-sh,button.o-sh{width:46px;height:46px;padding:0;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;background:#0f1f3d;color:#fff;border:0;cursor:pointer;transition:background .15s,color .15s}
a.o-sh:hover,button.o-sh:hover{background:#e8b54a;color:#0f1f3d}
a.o-sh:focus-visible,button.o-sh:focus-visible{outline:2px solid #e8b54a;outline-offset:3px}
.foot.o-foot{background:#0f1f3d;color:#aeb8d0}
@media(min-width:641px){.foot.o-foot{padding-bottom:88px}}
.o-hero :is(a,button,summary):focus-visible,.night :is(a,button,summary,input,textarea,select):focus-visible,.o-top :is(a,button):focus-visible,.foot.o-foot :is(a,button):focus-visible{outline-color:#fff}
.foot.o-foot a{color:#aeb8d0}
.foot.o-foot a:hover{color:#e8b54a}
.foot.o-foot strong{color:#fff}
.foot.o-foot div[style*="border-top"]{border-top-color:#2a4068!important}
.foot.o-foot .o-brand{color:#fff}
.foot.o-foot .o-brand:hover{color:#fff;text-decoration:none}
.foot.o-foot .o-brand b{font-size:21px}
.foot.o-foot .o-fbrand{align-items:center;text-align:center}
.foot.o-foot .o-ftag{font-style:italic;color:#e8b54a;text-align:center;margin:0}
.foot.o-foot strong{color:#e8b54a}
a.o-sh,button.o-sh{color:#e8b54a!important}
a.o-sh:hover,button.o-sh:hover{background:#e8b54a!important;color:#0f1f3d!important}
.o-waf{position:fixed;right:18px;bottom:18px;z-index:40;width:48px;height:48px;border-radius:50%;background:#25d366;color:#fff;display:grid;place-items:center;transition:transform .15s;box-shadow:0 10px 30px rgba(0,0,0,.3)}
.o-waf:hover{transform:scale(1.07)}
.o-waf:focus-visible{outline:3px solid #fff;outline-offset:3px}
.o-waf svg{width:26px;height:26px}

.o-nq{background:#0f1f3d;color:#fff;padding:72px 0 64px;font:400 18px/1.6 "Source Sans",system-ui,sans-serif}
.o-nq *{box-sizing:border-box}
.o-nq-head{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:24px 48px;margin-bottom:36px}
.o-nq-head>div:first-child{max-width:680px}
.o-nq h2{font:600 clamp(36px,4.4vw,52px)/1.1 "Cormorant",Garamond,Georgia,serif;margin:0 0 8px;color:#fff}
.o-nq .s{font:600 22px/1.3 "Source Sans",system-ui,sans-serif;color:#e8b54a;margin:0 0 10px}
.o-nq .d{margin:0;color:#aeb8d0}
.o-nq-cta{display:flex;flex-direction:column;align-items:flex-start;gap:8px}
.o-nq-cta .o-btn{padding:16px 28px;font-size:19px}
.o-nq-cta span{color:#aeb8d0;font-size:15px}
.o-nq-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}
.o-nqc{display:flex;flex-direction:column;background:#fff;color:#0f1f3d;border-radius:14px;overflow:hidden;text-decoration:none;transition:transform .15s}
.o-nqc:hover{transform:translateY(-3px)}
.o-nqc img{width:100%;aspect-ratio:4/3;object-fit:cover;display:block;background:#f4f6fb}
.o-nqc .b{padding:16px 18px 20px;display:flex;flex-direction:column;gap:4px;flex:1}
.o-nqc .k{margin:0;color:#8A5F0B;font-weight:600;font-size:14px}
.o-nqc h3{font:600 22px/1.2 "Cormorant",Garamond,Georgia,serif;margin:0}
.o-nqc .d{color:#586178;font-size:16px;margin:0;flex:1}
.o-nqc .pr{margin:8px 0 0;font-weight:700;font-size:20px;color:#0f1f3d}
.o-nq-more{text-align:center;margin:28px 0 0}
.o-nq-more a{color:#e8b54a;font-weight:600;text-decoration:none}
.o-nq-more a:hover{text-decoration:underline}
@media(max-width:1020px){.o-nq-grid{grid-template-columns:1fr 1fr}}
@media(max-width:560px){.o-nq{padding:52px 0 48px}.o-nq-grid{grid-template-columns:1fr}}
.pc .price{font-size:23px!important;line-height:1.15;white-space:nowrap}
.o-hero .o-ctas .o-btn-gold{padding:16px 28px;font-size:19px;box-shadow:0 8px 24px rgba(232,181,74,.35)}
.pc .o-cardact{margin-top:auto;padding-top:6px}
.pc .shoplink{display:block;min-height:44px;line-height:44px;text-align:center;font-weight:600;font-size:16px;color:#0f1f3d;text-decoration:none;margin-top:-4px}
a.shoplink:hover{text-decoration:underline}
.o-nqc .go{margin:8px 0 0;font-weight:600;font-size:16px;color:#8A5F0B}
.o-stepnote{text-align:center;color:#586178;margin:28px auto 0;max-width:640px}
.o-svh{padding:56px 0 64px}
.o-svh h1{font-size:clamp(44px,5.4vw,68px)}
.o-svh .o-lede{margin-top:16px}
.o-svh .o-ctas{margin-top:26px}
.o-svidx{list-style:none;margin:0;padding:0;border-top:1px solid rgba(255,255,255,.18)}
.o-svidx a{display:grid;grid-template-columns:1fr auto;gap:4px 16px;align-items:center;padding:17px 6px;border-bottom:1px solid rgba(255,255,255,.18);color:#fff;text-decoration:none}
.o-svidx b{font:600 27px/1.1 "Cormorant",Garamond,serif;transition:color .15s}
.o-svidx span{grid-column:1;color:#B6C0D8;font-size:16px;line-height:1.4}
.o-svidx i{grid-column:2;grid-row:1/3;font-style:normal;font-size:30px;line-height:1;color:#E8B54A;transition:transform .15s}
.o-svidx a:hover b{color:#E8B54A}.o-svidx a:hover i{transform:translateX(5px)}
.o-sv{padding:clamp(36px,4.2vw,52px) 0;scroll-margin-top:84px}
.o-sv.mist{background:#F4F5F8}
.o-sv-in{max-width:1200px;margin:0 auto;padding:0 5vw;display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);gap:22px clamp(28px,4vw,56px)}
.o-sv.flip .o-sv-in{grid-template-columns:minmax(0,6fr) minmax(0,5fr)}
.o-sv-vis{grid-column:1;grid-row:1;align-self:center}
.o-sv-tx{grid-column:2;grid-row:1;align-self:center}
.o-sv.flip .o-sv-vis{grid-column:2}.o-sv.flip .o-sv-tx{grid-column:1}
.o-sv-tx h2{margin:0 0 10px;font:600 clamp(32px,3.6vw,46px)/1.05 "Cormorant",Garamond,serif;color:#0E1B33}
.o-sv-tx .lede{margin:0 0 10px;font-size:19px;line-height:1.45}
.o-sv-for{margin:0}
.o-sv-cta{margin-top:20px}
.o-sv-cols{grid-column:1/-1;grid-row:2;display:grid;grid-template-columns:1fr 1fr;gap:12px clamp(24px,4vw,56px);background:#F4F5F8;border:1px solid #E1E5EE;border-radius:18px;padding:20px 28px}
.o-sv.mist .o-sv-cols{background:#fff}
.o-sv-cols .k{margin:0 0 10px;font:600 15px/1.2 "Source Sans",system-ui,sans-serif;color:#586178;letter-spacing:0;text-transform:none}
.o-sv-cols .ul{margin:0}
@media(max-width:900px){.o-sv-in,.o-sv.flip .o-sv-in{grid-template-columns:1fr}.o-sv-vis,.o-sv.flip .o-sv-vis{grid-column:1;grid-row:1}.o-sv-tx,.o-sv.flip .o-sv-tx{grid-column:1;grid-row:2}.o-sv-cols{grid-row:3;grid-template-columns:1fr;padding:20px}.o-svh{padding:40px 0 48px}}
.o-tile{flex:none;align-self:flex-start;width:56px;height:56px;border-radius:16px;background:#0A1630;color:#E8B54A;display:flex;align-items:center;justify-content:center}
.o-clogo{display:block;width:140px;height:auto;border-radius:10px;margin:0 0 14px}
.o-logovid{display:block;width:100%;max-width:520px;height:auto;aspect-ratio:848/440;margin:0 auto;border-radius:24px;background:#1b2a4d;object-fit:contain}
/* ---- pulido: accesibilidad, estilo ---- */
.o-who.mist{background:#F4F5F8}
.o-gsec{background:#F4F5F8}
html{scroll-padding-top:96px;scroll-padding-bottom:80px}
.sr-only{position:absolute!important;width:1px;height:1px;margin:-1px;padding:0;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;border:0}
.skip{position:absolute;left:12px;top:-60px;z-index:100;background:#E8B54A;color:#0f1f3d;padding:12px 18px;border-radius:8px;font-weight:600;text-decoration:none}
.skip:focus{top:12px;outline:3px solid #2F6FEB;outline-offset:3px}
main:focus{outline:none}
a:focus-visible,button:focus-visible,summary:focus-visible,input:focus-visible,select:focus-visible,textarea:focus-visible{outline:3px solid #2F6FEB;outline-offset:3px}
.o-waf{background:#0F7B3F}
.o-waf:focus-visible,a.o-sh:focus-visible,button.o-sh:focus-visible{outline:3px solid #2F6FEB;outline-offset:3px;box-shadow:0 0 0 6px #fff}
.o-sh,button.o-sh{width:56px;height:56px}
.o-nav a[aria-current],.o-mp a[aria-current]{text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:8px}
.o-lang{min-height:44px;min-width:44px;display:inline-flex;align-items:center;justify-content:center}
.chips li,.o-chips li{border-radius:6px}
.req{color:#B3261E;font-weight:700}
.cf-err{margin:0;color:#B3261E;font-weight:600;font-size:16px}
.cf-err[hidden]{display:none}
.fld input[aria-invalid=true],.fld textarea[aria-invalid=true]{border-color:#B3261E;outline-color:#B3261E}
.o-trust b{color:#8A5F0B}
.o-svc,.o-pj{min-width:min(300px,100%)}
.o-svidx a{grid-template-columns:auto 1fr auto}
.o-svidx .tx{display:flex;flex-direction:column;gap:4px;min-width:0}
.o-svidx span.tx{grid-column:2}
.o-svidx i{grid-column:3}
.o-svidx .o-tile-s{grid-column:1;grid-row:1;width:48px;height:48px;border-radius:14px;align-self:center;color:#E8B54A;background:#0A1630;border:1px solid rgba(232,181,74,.35)}
.o-sv-tx>.o-tile{margin-bottom:6px}
.o-btn-ghost.o-on-light{color:#0f1f3d}
@media(max-width:380px){.o-top .o-wrap{gap:8px}.o-brand small{display:none}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation-duration:.01ms!important;animation-iteration-count:1!important;transition-duration:.01ms!important;scroll-behavior:auto!important}}
@media (forced-colors:active){.o-brand b,.o-brand small{forced-color-adjust:auto}.o-btn-gold{border-color:ButtonText}.o-tile{border:1px solid CanvasText}}
.o-cardact{display:flex;flex-direction:column;align-items:center;gap:14px;padding-top:18px;text-align:center}
.o-cardact .o-btn{color:#0f1f3d;justify-content:center}
.o-cardact .o-btn-ghost{border-color:#0f1f3d}
.o-cardact .o-btn svg{width:20px;height:20px}
@media(max-width:860px){.o-gsec{padding:48px 0 40px}}
.sec.night+.sec.night{border-top:1px solid rgba(255,255,255,.14)}
.foot.o-foot .col{gap:2px}
.foot.o-foot .o-fbrand{display:flex;flex-direction:column;align-items:center;gap:10px!important}
.foot.o-foot .o-fbrand .o-brand{flex-direction:column;align-items:center;gap:8px;text-align:center}
.foot.o-foot .o-fbrand .o-brand span{display:flex;flex-direction:column;align-items:center}
.foot.o-foot .o-fbrand .o-brand img{height:64px;width:auto}
.foot.o-foot .o-ftag{max-width:22em;font-size:16px;line-height:1.4}
.o-nqc img{height:auto;aspect-ratio:16/10}
.o-hero h1{font-size:clamp(36px,4.1vw,58px)}
.o-hero .o-wrap{grid-template-columns:1.05fr 1fr}
@media(max-width:1020px){.o-hero .o-wrap{grid-template-columns:1fr}}
.o-showcase{aspect-ratio:1/.74;max-width:560px;margin-inline:auto;width:100%}
.o-showcase .o-sc-back{width:74%;opacity:1}
.o-showcase .o-sc-front{top:22%;width:76%}
.o-showcase .o-sc-phone{right:0;bottom:0;width:21%}
.tl-n{font-variant-numeric:lining-nums}
.o-hero .o-promise{justify-content:flex-start;text-align:left;margin-inline:0}
@media(max-width:1020px){.o-hero .o-promise{justify-content:center;text-align:center;margin-inline:auto}}
.o-svc{overflow:hidden}
.o-svc>img{display:block;width:calc(100% + 56px);max-width:none;height:auto;aspect-ratio:16/10;object-fit:cover;object-position:top;margin:-28px -28px 6px}
.o-press{background:#fff;border-bottom:1px solid #dfe3ee;font-family:"Source Sans",system-ui,sans-serif}
.o-press .o-wrap{display:block}
.o-press p{margin:0;padding:14px 0;text-align:center;color:#586178;font-size:17px}
.o-press b{color:#0f1f3d;font-weight:600;margin-right:10px}
.o-press a{color:#0f1f3d;text-decoration:underline;text-underline-offset:3px;display:inline-flex;align-items:center;min-height:32px}
.o-press a:hover{color:#8A5F0B}
.o-brand small{font-size:12px!important}
.shr button.o-sh,.shr a.o-sh,button.o-sh[data-copy]{width:46px!important;height:46px!important;min-width:46px;padding:0!important;flex:none;border-radius:50%}
.o-press a>span[aria-hidden]{white-space:nowrap}
.timeline::before{bottom:36px}
.timeline{list-style:none;margin:0 auto;padding:0;max-width:940px;position:relative;display:grid;gap:28px}
.timeline::before{content:"";position:absolute;left:31px;top:20px;bottom:20px;width:2px;background:#0f1f3d}
.timeline li{display:grid;grid-template-columns:64px 1fr;gap:28px;position:relative}
.tl-ic{width:64px;height:64px;border-radius:50%;background:#0f1f3d;color:#e8b54a;display:grid;place-items:center;border:3px solid #F4F5F8;box-shadow:0 0 0 2px #e8b54a;position:relative;z-index:1}
.tl-ic svg{width:28px;height:28px}
.tl-card{background:#fff;border:1px solid #dfe3ee;border-radius:18px;padding:30px 34px;box-shadow:0 14px 40px rgba(15,31,61,.06)}
.tl-n{font:600 18px/1 "Cormorant",Garamond,Georgia,serif;color:#8A5F0B;letter-spacing:.1em;margin:0 0 8px}
.tl-card h2{font:600 clamp(30px,3.2vw,40px)/1.1 "Cormorant",Garamond,Georgia,serif;margin:0 0 10px;color:#0f1f3d}
.tl-card p{color:#586178;font-size:18px;margin:0 0 12px}
.tl-card .get{display:flex;gap:10px;align-items:flex-start;background:#fdf4e0;color:#0f1f3d;border-radius:10px;padding:12px 16px;margin:6px 0 0;font-size:16px}
.tl-card .get svg{width:20px;height:20px;color:#8A5F0B;flex:none;margin-top:2px}
@media(max-width:640px){.timeline::before{left:23px}.timeline li{grid-template-columns:48px 1fr;gap:14px}.tl-ic{width:48px;height:48px}.tl-ic svg{width:22px;height:22px}.tl-card{padding:22px}}

.o-nq p>a,.shoplink,.o-contact a[href^="mailto"]{display:inline-flex;align-items:center;min-height:44px}
.sec{padding-top:clamp(56px,6.5vw,88px);padding-bottom:clamp(56px,6.5vw,88px)}

.o-pj img,.o-person img,.br img,.ph img,.card .im{height:auto}
.o-person img{object-position:center 15%}
.o-trust b,.o-steps li>span,.o-steps li::before{font-variant-numeric:lining-nums}
.tl{display:inline-flex;align-items:center;gap:.35em;min-height:44px}.night .tl{min-height:44px}
.foot.o-foot a:not(.o-brand){display:inline-flex;align-items:center;min-height:30px}
.o-mp:not([hidden]){max-height:calc(100dvh - 72px);overflow-y:auto;overscroll-behavior:contain}
@media(max-width:380px){.o-brand img{height:40px;width:auto}.o-brand b{font-size:18px}.o-top .o-wrap{gap:6px}}
@media(max-width:640px){.o-waf{display:none}.o-svc,.o-pj{flex:1 1 100%;min-width:0}}
@media(min-width:901px){.o-svcs:not(#wg){display:grid;grid-template-columns:repeat(6,1fr)}.o-svcs:not(#wg)>.o-svc{grid-column:span 2;min-width:0}.o-svcs:not(#wg)>.o-svc:nth-child(n+4){grid-column:span 3}}

main .feat .tx .t1{font-size:clamp(40px,5vw,68px)}
.o-sv-tx h2{font-size:clamp(30px,3.4vw,44px)}

#wg.o-svcs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr))}#wg.o-svcs>.o-pj{min-width:0}
@media(max-width:1000px){#wg.o-svcs{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:640px){#wg.o-svcs{grid-template-columns:1fr}}
.o-pausebtn{display:block;margin:12px auto 0;background:transparent;border:1px solid #6B7390;color:inherit;border-radius:6px;min-height:44px;padding:0 16px;font:inherit;cursor:pointer}
.o-pausebtn[hidden]{display:none}
/* columna unica de contenido: 1160px max, 20px de margen lateral (= .o-wrap) */
.w,.o-sv-in{box-sizing:border-box;width:min(var(--o-wrap),100% - 40px);max-width:var(--o-wrap);margin-inline:auto;padding-inline:0}
.foot.o-foot{padding-inline:0}
.foot.o-foot>div{box-sizing:border-box;width:min(var(--o-wrap),100% - 40px);max-width:var(--o-wrap)!important}

/* paquete 1: rejilla de servicios en tablet, ultimo bloque a ancho completo, objetivos tactiles, logo Guille */
@media(min-width:641px) and (max-width:900px){.o-svcs:not(#wg){display:grid;grid-template-columns:repeat(2,minmax(0,1fr))}.o-svcs:not(#wg)>.o-svc{min-width:0;flex:none}.o-svcs:not(#wg)>.o-svc:last-child{grid-column:1/-1}}
@media(min-width:641px) and (max-width:1000px){#wg.o-svcs>.o-pj:last-child:nth-child(odd){grid-column:1/-1}#wg.o-svcs>.o-pj:last-child:nth-child(odd) img{aspect-ratio:21/9}}
.o-svc-ph{display:grid;place-items:center;aspect-ratio:900/562;background:linear-gradient(135deg,#0f1f3d,#1d3560);border-radius:10px}
.o-clogo{width:210px;max-width:100%;height:auto;aspect-ratio:420/216;border-radius:12px}
.o-press a{min-height:44px}
.jump a{min-height:44px;display:inline-flex;align-items:center}
.o-btn-sm{min-height:44px}
summary{min-height:44px}
::placeholder{color:#586178;opacity:1}
@media(max-width:1024px){.sec .tx li,.sec .tx p{padding-right:0}.sec .tx{padding-right:64px}}
@media(max-width:640px){.sec .tx{padding-right:0}}

/* auditoria final */
.night p a,.o-final p a{text-decoration:underline;text-underline-offset:3px}
.o-nav a{padding:10px 4px}
.o-logovid{max-width:100%}
.o-btn{min-height:52px}
@media(min-width:641px) and (max-width:1100px){.cards{grid-template-columns:repeat(2,minmax(0,1fr))!important}}
@media(max-width:640px){
.foot.o-foot>div>div:first-child{grid-template-columns:1fr 1fr!important}
.foot.o-foot .o-fbrand{grid-column:1/-1}
.foot.o-foot a:not(.o-brand){min-height:44px}
}

.o-mvis{display:none}
@media(max-width:900px){
.o-mvis{display:block;margin:20px 0 6px}
.sec .feat:has(>.tx>h1.t1){display:flex;flex-direction:column;align-items:stretch;gap:0}
.sec .feat:has(>.tx>h1.t1)>.tx{display:contents}
.sec .feat:has(>.tx>h1.t1) h1.t1{order:0;margin-bottom:0}
.sec .feat:has(>.tx>h1.t1)>div:not(.tx){order:1;margin:22px 0 22px}
.sec .feat:has(>.tx>h1.t1) .lede{order:2;margin:0}
.sec .feat:has(>.tx>h1.t1) h1.t1,.sec .feat:has(>.tx>h1.t1) .lede{text-align:left}
.o-svh .o-mvis{margin:18px 0 18px}
}

@media(max-width:1020px){
.o-hero:not(.o-svh) .o-wrap>div:first-child{display:contents}
.o-hero:not(.o-svh) .o-wrap{display:flex;flex-direction:column;align-items:stretch}
.o-hero:not(.o-svh) h1{order:1}
.o-hero:not(.o-svh) .o-showcase{order:2;margin:22px 0 22px!important}
.o-hero:not(.o-svh) .o-lede{order:3}
.o-hero:not(.o-svh) .o-ctas{order:4}
.o-hero:not(.o-svh) .o-promise{order:5}
}

/* projects en celular: imagen, titulo, resto; botones chicos */
@media(max-width:900px){
main:has(.o-clogo) .feat:has(>.tx>h2.t2){display:flex;flex-direction:column;align-items:stretch;gap:0}
main:has(.o-clogo) .feat:has(>.tx>h2.t2).flip>:first-child,main:has(.o-clogo) .feat:has(>.tx>h2.t2)>:first-child{order:0}
main:has(.o-clogo) .feat:has(>.tx>h2.t2)>.tx{order:1;display:flex;flex-direction:column;margin-top:22px}
main:has(.o-clogo) .feat>.tx>h2.t2{order:0;margin:0 0 6px}
main:has(.o-clogo) .feat>.tx>p.sm{order:1;margin:0 0 10px}
main:has(.o-clogo) .feat>.tx>.lede{order:2}
main:has(.o-clogo) .feat>.tx>h3.k{order:3}
main:has(.o-clogo) .feat>.tx>ul{order:4}
main:has(.o-clogo) .feat>.tx>.row{order:5}
}
@media(max-width:640px){
main:has(.o-clogo) .feat .tx .row{gap:8px!important;flex-wrap:wrap}
.o-btn,.o-btn.o-btn-gold,.o-btn.o-btn-ghost{box-sizing:border-box!important;min-height:48px!important;padding:10px 20px!important;font-size:16px!important;line-height:1.25!important;gap:8px!important;width:auto}
.o-btn svg{width:20px!important;height:20px!important}
}
'''
open('orig.css','w').write(css2+extra)
print(len(css2), css2.count('{'))
