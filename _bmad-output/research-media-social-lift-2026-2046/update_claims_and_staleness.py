import json, subprocess
from pathlib import Path
root=Path(r"C:\Users\USER\Documents\DEV\BMAD-MNNZ")
ws=root/"_bmad-output"/"research-media-social-lift-2026-2046"
p=ws/"claims.json"
claims=json.loads(p.read_text(encoding="utf-8"))
new=[
 {"claim":"VCIOM volunteering: 27% help older/disabled/homeless people; 27% help homeless animals", "class":"public-salience","pub_date":"2025-12"},
 {"claim":"HSE donation monitoring: older people 24% vs animals 19% among donors", "class":"public-salience","pub_date":"2025-03"},
 {"claim":"VCIOM pet survey: 70% pet ownership; 95% believe pets help older people avoid loneliness", "class":"public-salience","pub_date":"2025-11"},
 {"claim":"Russian 2023 federal health-status sample: 53.4% aged 60+ self-report moderate/severe subjective anxiety/depressive symptoms", "class":"eldercare-symptoms","pub_date":"2025-02"},
 {"claim":"Gazprom-Media PRO media-support mechanisms for NPOs and older generations", "class":"csr-media","pub_date":"2025-12"},
 {"claim":"Gazprom-Media practical guidance for NPO-media relationships", "class":"csr-media","pub_date":"2023-03"},
 {"claim":"SIBUR Formula of Good Deeds 2026 geography, eligibility and results", "class":"csr-program","pub_date":"2026-08"},
 {"claim":"Gazprom-Media PRO historical media inventory for selected NPO partners", "class":"csr-media","pub_date":"2023-01"},
 {"claim":"UNECE Ageing Policies Database: Russia 65+ population 18.4% in 2026 and 23.8% by 2050", "class":"demography","pub_date":"2026-12"}
]
seen={x.get("claim") for x in claims}
claims.extend(x for x in new if x["claim"] not in seen)
p.write_text(json.dumps(claims,ensure_ascii=False,indent=2),encoding="utf-8")
windows={"demography":36,"social-connection":24,"public-health-guidance":24,"media-behavior":24,"creator-trust":24,"digital-market":12,"platform-reach":6,"regulatory":1,"intervention-evidence":36,"philanthropy":36,"legal":1,"trust-transfer":12,"csr-trust":60,"intergenerational-evidence":60,"social-prescribing":12,"local-partners":12,"public-salience":24,"eldercare-symptoms":36,"csr-media":60,"csr-program":12}
cmd=[r"C:\Python315\python.exe",str(Path(r"C:\Users\USER\.agents\skills\bmad-deep-recon\scripts\recon_kit.py")),"staleness",str(p),"--windows",json.dumps(windows),"--today","2026-12-14"]
subprocess.run(cmd,check=False)
