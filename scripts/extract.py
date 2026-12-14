import yaml,glob,json,re,os,sys
src=sys.argv[1]
GF="Inter|Inter Tight|DM Sans|Open Sans|Mona Sans|Hubot Sans|Sora|Geist|Geist Mono|IBM Plex Sans|IBM Plex Mono|IBM Plex Serif|Roboto|Roboto Mono|Roboto Flex|Manrope|Poppins|Montserrat|Lato|Work Sans|Space Grotesk|Space Mono|JetBrains Mono|Source Sans 3|Source Serif 4|Source Code Pro|Fira Sans|Fira Code|Nunito|Nunito Sans|Rubik|Karla|Outfit|Plus Jakarta Sans|Figtree|Onest|Instrument Sans|Instrument Serif|Playfair Display|Lora|Merriweather|EB Garamond|Cormorant Garamond|Libre Baskerville|DM Serif Display|DM Mono|Archivo|Barlow|Raleway|Oswald|Bebas Neue|Anton|Libre Franklin|Public Sans|Albert Sans|Urbanist|Lexend|Red Hat Display|Red Hat Text|Schibsted Grotesk|Hanken Grotesk|Familjen Grotesk|Newsreader|Fraunces|Crimson Pro|Noto Sans|Noto Serif|Titillium Web|Exo 2|Saira|Chivo|Heebo|Mulish|Josefin Sans|Quicksand|Unbounded|Syne|Epilogue|Be Vietnam Pro|Spectral|Bodoni Moda|Tenor Sans|Jost|Kanit|Prompt|Sarabun|Overpass|Assistant|Cabin|PT Sans|PT Serif|Ubuntu|Ubuntu Mono|Inconsolata|Atkinson Hyperlegible|Gelasio|Old Standard TT|Cinzel|Teko|Orbitron|Rajdhani|Big Shoulders Display|Archivo Black|Arimo|Tinos|Commissioner|Encode Sans|Sen|Questrial|Varela Round|Bitter|Zilla Slab|Roboto Slab|Roboto Condensed|Barlow Condensed|Archivo Narrow|Oxanium|Silkscreen|VT323|Press Start 2P|Literata|Young Serif|Gloock|Libre Caslon Text|Sometype Mono|Martian Mono|Red Hat Mono|Azeret Mono".split("|")
GFL={g.lower():g for g in GF}
def gfont(cands):
  for c in cands:
    c=c.strip().strip("'\"").strip()
    if c.lower() in GFL: return GFL[c.lower()]
    c2=re.sub(r'\s+(Variable|VF|Pro)$','',c,flags=re.I)
    if c2.lower() in GFL: return GFL[c2.lower()]
  return None
def section(body,h):
  m=re.search(r'^#{2,4} '+h+r'\s*$(.*?)(?=^#{1,4} )',body,re.M|re.S)
  return m.group(1).strip() if m else ''
def bullets(t): return [re.sub(r'^[-*]\s+','',l).strip() for l in t.splitlines() if re.match(r'^[-*]\s+',l)]
out=[]
CATS={'AI':'anthropic character claude cohere deepseek elevenlabs gamma gemini huggingface langchain lovable midjourney minimax mistral.ai ollama openai opencode.ai perplexity replicate runwayml suno together.ai v0 voltagent x.ai composio jobright',
'Developer tools':'algolia bitbucket circleci cursor docker expo gitbook github gitlab hashicorp jenkins mintlify mongodb netlify nuxt planetscale posthog prisma replit resend retool sanity sentry storybook supabase svelte tailwindcss vercel vite warp clickhouse databricks mixpanel snowflake',
'Fintech & crypto':'binance chase coinbase kraken mastercard mercury nerdwallet paypal ramp revolut squareup stripe wise 1win',
'Productivity & SaaS':'airtable arc basecamp cal clay intercom linear.app loom miro monday notion raycast slack superhuman todoist zapier',
'Design & creative':'dribbble figma framer sketch webflow',
'Consumer & commerce':'airbnb apple meta pinterest threads uber shopify mydealz nike starbucks ysl spotify',
'Automotive & mobility':'bmw bmw-m bugatti ferrari lamborghini renault tesla spacex',
'Hardware & gaming':'dell-1996 dji hp nvidia oura playstation nintendo-2001',
'Media & publishing':'aljazeera ghost theverge wired',
'Enterprise & consulting':'deloitte ibm mckinsey oracle palantir sap vodafone'}
CAT={i:k for k,v in CATS.items() for i in v.split()}
for f in sorted(glob.glob(src+'/*/DESIGN.md')):
  slug=f.split('/')[-2]; t=open(f,encoding='utf-8').read()
  if not t.startswith('---'): continue
  _,fm,body=t.split('---',2)
  try: d=yaml.safe_load(fm)
  except Exception:
    fm2=re.sub(r'^([^\s:][^:]*): (?!["|>])(.*: .*)$',lambda m:m.group(1)+': '+json.dumps(m.group(2)),fm,flags=re.M)
    d=yaml.safe_load(fm2)
  title=re.search(r'^# (.*)$',body,re.M)
  name=d.get('name') or slug
  disp=slug.replace('.app','').replace('-',' ')
  typo={k:v for k,v in (d.get('typography') or {}).items() if isinstance(v,dict)}
  sub=section(body,'Note on Font Substitutes')
  emph=re.findall(r'\*\*\*?([A-Z][\w ]+?)\*?\*\*|\*([A-Z][\w ]+?)\*',sub)
  emph=[a or b for a,b in emph]
  fams=[]
  for v in typo.values():
    for p in str(v.get('fontFamily','')).split(','): fams.append(p)
  disp_f=None; body_f=None; mono_f=None
  for k,v in typo.items():
    fam=str(v.get('fontFamily',''))
    if 'mono' in k or 'code' in k:
      mono_f=mono_f or fam
    elif any(x in k for x in ('display','hero','headline','heading','h1')):
      disp_f=disp_f or fam
    elif k.startswith('body'):
      body_f=body_f or fam
  disp_f=disp_f or (list(typo.values())[0].get('fontFamily') if typo else 'Inter')
  body_f=body_f or disp_f
  def sub_for(fam,mono=False):
    g=gfont(str(fam).split(','))
    if g: return g
    pool=[e for e in emph if ('Mono' in e)==mono]
    return gfont(pool) or ('JetBrains Mono' if mono else 'Inter')
  ov=section(body,'Overview') or section(body,r'1\. Visual Theme & Atmosphere')
  paras=[p for p in ov.split('\n\n') if p.strip() and not p.startswith('**Key')]
  comps=d.get('components') or {}
  def res(v):
    m=re.fullmatch(r'\{(\w+)\.([\w-]+)\}',str(v or ''))
    if m: return str((d.get(m.group(1)) or {}).get(m.group(2),''))
    return str(v) if v is not None else ''
  def pick(pref):
    for k,v in comps.items():
      if isinstance(v,dict) and re.search(pref,k) and not re.search('hover|pressed|active|focus|disabled',k): return v
    return {}
  bp=pick(r'^button-primary|^button-filled|^cta-primary|^button$'); cd=pick(r'feature-card|^card|-card$')
  comp=dict(btnR=res(bp.get('rounded')),btnPad=res(bp.get('padding')),cardR=res(cd.get('rounded')),cardPad=res(cd.get('padding')),
    btnBg=res(bp.get('backgroundColor')),btnInk=res(bp.get('textColor')),cardBg=res(cd.get('backgroundColor')))
  el=section(body,r'Elevation(?: & Depth)?') or ''
  el_full=re.search(r'^## Elevation.*?(?=^## )',body,re.M|re.S)
  el_full=el_full.group(0) if el_full else ''
  shadow=''
  for m in re.findall(r'`([^`|\n]*rgba?\([^`|\n]*)`',el_full):
    v=re.sub(r'^box-shadow:\s*','',m.strip()).rstrip(';')
    if re.search(r'\d+px',v) and re.fullmatch(r'[\w\s.,()#%-]+',v) and 'inset' not in v and not v.startswith('1px'): shadow=v; break
  if not shadow:
    m=re.search(r'shadow:\s*"?([^"\n]*rgba?\([^"\n]*)',fm)
    if m: shadow=m.group(1).strip()
  deco=bullets(section(body,'Decorative Depth'))[:4]
  ws=section(body,'Whitespace Philosophy').split('\n\n')[0].strip()
  grid=section(body,'Grid & Container')
  mw=next((m for m in re.finditer(r'(\d{3,4})\s?px',grid) if 600<=int(m.group(1))<=2000),None)
  out.append(dict(id=slug,cat=CAT.get(slug,'Other'),shadow=shadow,deco=deco,ws=ws,maxw=int(mw.group(1)) if mw else None,comp=comp,label=disp,desc=d.get('description',''),
    colors={k:str(v) for k,v in (d.get('colors') or {}).items()},
    type=typo, rounded={k:str(v) for k,v in (d.get('rounded') or {}).items()},
    spacing={k:str(v) for k,v in (d.get('spacing') or {}).items()},
    fonts=dict(display=str(disp_f),body=str(body_f),mono=str(mono_f or ''),
      displaySub=sub_for(disp_f),bodySub=sub_for(body_f),monoSub=sub_for(mono_f or 'JetBrains Mono',True)),
    overview=paras[0] if paras else '',
    dos=bullets(section(body,'Do')),donts=bullets(section(body,"Don't")),
    url=f'https://github.com/VoltAgent/awesome-design-md/blob/main/design-md/{slug}/DESIGN.md'))
json.dump(out,open(sys.argv[2],'w'),separators=(',',':'),ensure_ascii=False)
print(len(out), os.path.getsize(sys.argv[2]))
import collections
print(collections.Counter(b['fonts']['displaySub'] for b in out).most_common(20))
