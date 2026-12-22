"""Curly quotes for visible text. Attributes, scripts, styles and form values are left exactly as they are."""
import re
_TOKEN=re.compile(r'(<script\b.*?</script>|<style\b.*?</style>|<textarea\b.*?</textarea>|<svg\b.*?</svg>|<code\b.*?</code>|<[^>]+>)',re.S)
_INLINE=re.compile(r'</?(?:a|em|strong|i|b|span|small|cite|abbr|mark|time|sup|sub)\b')
_ELIDED=re.compile(r"(?:\d0s|\d\d\b|em\b|til\b|oman\b|ravels\b|nat['’]ral|tis\b|twas\b|cause\b|n['’])",re.I)
def curl(text,prev=' '):
 """Curl the quotes in one run of text; prev is the character just before it."""
 text=text.replace('&quot;','"').replace('&#x27;',"'").replace('&#39;',"'")
 if '"' not in text and "'" not in text: return text,(text[-1:] or prev)
 out=[]
 for i,c in enumerate(text):
  if c in '"\'':
   opens=prev.isspace() or prev in '([{—–-/“‘\u00a0'
   if c=='"': c='“' if opens else '”'
   else: c='’' if not opens or _ELIDED.match(text,i+1) else '‘'
  out.append(c); prev=c
 return ''.join(out),prev
def curl_html(html):
 head,sep,body=html.partition('<body')
 if not sep: return html
 out=[];prev=' '
 for part in _TOKEN.split(sep+body):
  if part.startswith('<'):
   if not _INLINE.match(part): prev=' '
   out.append(part)
  elif part:
   part,prev=curl(part,prev); out.append(part)
 return head+''.join(out)
