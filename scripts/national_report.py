"""Record actual national rollout counts in the repository handoff documents."""
import json,os,sys
from pathlib import Path
from national_rollout import GROUPS,ROOT
r=json.loads(Path(sys.argv[1]).read_text())
s=r['quality']; n=s['records']; visible=n-1
# Existing editorial exclusion is retained; never assume a newly added removal.
reviews=sum(len(json.loads(p.read_text())['reviews']) for p in (ROOT/'data/reviews').glob('[0-9][0-9].json'))
assert reviews==1
run=os.environ.get('GITHUB_RUN_ID','local')
rows=['| Bölge | Yeni kaynak adayı | İlçe uyarısı | Mükerrer çift |','|---|---:|---:|---:|']
for region,(name,_) in GROUPS.items():
    t=r['regions'][region];rows.append(f"| {name} | {t['records']} | {t['district_review']} | {t['duplicate_pairs']} |")
rows='\n'.join(rows)
message=f'\n\n### 81 il — toplu kontrollü aktarım\n\nKullanıcının toplu kapsam/yayın onayıyla 81 il adayları doğrulandı. {n} ham, {visible} görünür kaynak adayı; {s["duplicate_pairs"]} mükerrer çift, {s["district_review"]} ilçe uyarısı, {s["review_required"]} sert engel. Mevcut 11 ilin kaynak baytları korunur. Kaynaklar ODbL, saha doğrulanmadı; askerî konaklama kapsam dışı, polisevi çalışması askıda. [Toplu koşu](https://github.com/cisey/konaklama/actions/runs/{run}). Staged commit gerçek pilot ref onayı ve Pages sonucuna kadar yayında değildir.\n\n{rows}\n\nBirleşik kalite raporu SHA-256: `{r["combined_sha256"]}`.\n'
for file in ('docs/STATUS.md','docs/PROJECT_GUIDE.md','docs/AUTOMATION.md'):
    p=ROOT/file;p.write_text(p.read_text()+message)
p=ROOT/'docs/ROADMAP.md';p.write_text(p.read_text()+f'\n- [x] 81 il aday veri toplama, kalite kapısı ve hash bağlı staged aktarım ({n} ham kayıt); yayın öncesi CI.\n- [ ] Pilot ref ve Pages yayın doğrulaması, gerçek cihaz ve saha teyidi.\n')
p=ROOT/'README.md';t=p.read_text();first=t.index("Türkiye'nin");end=t.index('\n\n',first);p.write_text(t[:first]+f"Türkiye'nin konaklama tesislerini ücretsiz ve rezervasyonsuz keşfetme rehberi. **81 il** kapsamı, {n:,} OSM kaynak adayı ve {visible:,} görünür kayıt. [Deneme yayını](https://cisey.github.io/konaklama/index.html) (ana dal ile birleştirilmemiştir). İşletme durumu ve konumlar fiziksel olarak doğrulanmadı. Örnek kayıtlar ayrı modda ve gerçek tesis değildir.".replace(',','.')+t[end:])
p=ROOT/'AGENTS.md';t=p.read_text();t=t.replace('Yalnız onaylı 11 Marmara ili (10/11/16/17/22/34/39/41/54/59/77) ile çalış; yeni il grubunu ayrı kullanıcı onayı olmadan çekme veya yayımlama.','81 il OSM kapsamı kullanıcı onaylıdır; yeni kaynak veya veri yenileme çalışması aynı kalite ve kaynak kapılarına tabi, yeni kapsam ayrı onay gerektirir.');p.write_text(t)
